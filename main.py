from fastapi import FastAPI, HTTPException, Depends
from models import DVD, RentalRequest, Rental
from typing import List, Optional
from datetime import datetime, timedelta

app = FastAPI(title="Wypożyczalnia Płyt", version="1.0.0")

dvds_db = {
    1: DVD(id=1, title="Matrix", genre="Sci-Fi", year=1999, director="Wachowski Brothers"),
    2: DVD(id=2, title="Pulp Fiction", genre="Crime", year=1994, director="Quentin Tarantino"),
    3: DVD(id=3, title="Inception", genre="Sci-Fi", year=2010, director="Christopher Nolan"),
    4: DVD(id=4, title="The Godfather", genre="Crime", year=1972, director="Francis Ford Coppola"),
    5: DVD(id=5, title="Interstellar", genre="Sci-Fi", year=2014, director="Christopher Nolan"),
    6: DVD(id=6, title="The Shawshank Redemption", genre="Drama", year=1994, director="Frank Darabont"),
    7: DVD(id=7, title="Fight Club", genre="Drama", year=1999, director="David Fincher"),
    8: DVD(id=8, title="Goodfellas", genre="Crime", year=1990, director="Martin Scorsese"),
    9: DVD(id=9, title="Whiplash", genre="Drama", year=2014, director="Damien Chazelle"),
    10: DVD(id=10, title="Forrest Gump", genre="Drama", year=1994, director="Robert Zemeckis"),
    11: DVD(id=11, title="The Grand Budapest Hotel", genre="Comedy", year=2014, director="Wes Anderson"),
    12: DVD(id=12, title="Eternal Sunshine of the Spotless Mind", genre="Romance", year=2004, director="Michel Gondry"),
    13: DVD(id=13, title="The Lord of the Rings: The Fellowship", genre="Fantasy", year=2001, director="Peter Jackson"),
    14: DVD(id=14, title="Parasite", genre="Thriller", year=2019, director="Bong Joon-ho"),
    15: DVD(id=15, title="The Lion King", genre="Animation", year=1994, director="Roger Allers"),
}

rentals_db = []
next_rental_id = 1


@app.get("/")
def home():
    return {"message": "Witaj w wypożyczalni płyt!", "version": "1.0.0"}


@app.get("/dvds", response_model=List[DVD])
def get_all_dvds(genre: Optional[str] = None):
    dvd_list = list(dvds_db.values())
    if genre:
        dvd_list = [dvd for dvd in dvd_list if dvd.genre.lower() == genre.lower()]
    return dvd_list


@app.get("/dvds/{dvd_id}", response_model=DVD)
def get_dvd(dvd_id: int):
    if dvd_id not in dvds_db:
        raise HTTPException(status_code=404, detail="DVD nie znaleziono")
    return dvds_db[dvd_id]


@app.post("/dvds")
def add_dvd(dvd: DVD):
    if dvd.id in dvds_db:
        raise HTTPException(status_code=400, detail="DVD o tym ID już istnieje")
    dvds_db[dvd.id] = dvd
    return {"message": "DVD dodane pomyślnie", "dvd": dvd}


@app.post("/rentals", response_model=Rental)
def rent_dvd(rental_req: RentalRequest):
    global next_rental_id
    
    if rental_req.dvd_id not in dvds_db:
        raise HTTPException(status_code=404, detail="DVD nie znaleziono")
    
    dvd = dvds_db[rental_req.dvd_id]
    if not dvd.available:
        raise HTTPException(status_code=400, detail="DVD jest już wypożyczone")
    
    dvd.available = False
    
    rental = Rental(
        id=next_rental_id,
        customer_name=rental_req.customer_name,
        dvd_id=rental_req.dvd_id,
        dvd_title=dvd.title,
        rental_date=datetime.now(),
        return_date=datetime.now() + timedelta(days=rental_req.days)
    )
    
    next_rental_id += 1
    rentals_db.append(rental)
    
    return rental


@app.get("/rentals", response_model=List[Rental])
def get_rentals():
    return rentals_db


@app.post("/return/{rental_id}")
def return_dvd(rental_id: int):
    rental = next((r for r in rentals_db if r.id == rental_id), None)
    if not rental:
        raise HTTPException(status_code=404, detail="Wypożyczenie nie znalezione")
    
    dvd = dvds_db[rental.dvd_id]
    dvd.available = True
    
    rentals_db.remove(rental)
    
    return {"message": f"DVD '{rental.dvd_title}' zostało zwrócone"}


@app.get("/statistics")
def get_statistics():
    total_dvds = len(dvds_db)
    available_dvds = sum(1 for dvd in dvds_db.values() if dvd.available)
    rented_dvds = total_dvds - available_dvds
    active_rentals = len(rentals_db)
    
    return {
        "total_dvds": total_dvds,
        "available_dvds": available_dvds,
        "rented_dvds": rented_dvds,
        "active_rentals": active_rentals
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
