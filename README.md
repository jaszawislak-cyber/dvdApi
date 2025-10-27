# DVD Api - Wypożyczalnia Płyt

Prosta aplikacja FastAPI do zarządzania wypożyczalnią płyt CD/DVD.

## Instalacja i uruchomienie

### Docker (zalecane)

```bash
docker-compose up --build
```

Lub z Docker bez docker-compose:

```bash
docker build -t dvdapi .
docker run -p 8001:8000 dvdapi
```

### Lokalnie

```bash
pip install -r requirements.txt
python main.py
```

Lub bezpośrednio przez uvicorn:

```bash
uvicorn main:app --reload
```

Aplikacja będzie dostępna pod adresem: http://localhost:8001

## Dokumentacja API

Po uruchomieniu aplikacji, interaktywna dokumentacja jest dostępna pod adresem:

- Swagger UI: http://localhost:8001/docs
- ReDoc: http://localhost:8001/redoc

## Endpointy

### DVD

- `GET /dvds` - Pobierz wszystkie DVD (opcjonalnie filtruj po gatunku: `?genre=Sci-Fi`)
- `GET /dvds/{id}` - Pobierz szczegóły konkretnego DVD
- `POST /dvds` - Dodaj nowe DVD

### Wypożyczenia

- `POST /rentals` - Wypożycz DVD
- `GET /rentals` - Pobierz listę wszystkich wypożyczeń
- `POST /return/{rental_id}` - Oddaj DVD

### Statystyki

- `GET /statistics` - Pobierz statystyki wypożyczalni

## Przykłady użycia

### Wypożycz DVD

```json
POST /rentals
{
  "customer_name": "Jan Kowalski",
  "dvd_id": 1,
  "days": 7
}
```

### Dodaj nowe DVD

```json
POST /dvds
{
  "id": 6,
  "title": "The Shawshank Redemption",
  "genre": "Drama",
  "year": 1994,
  "director": "Frank Darabont",
  "available": true
}
```
