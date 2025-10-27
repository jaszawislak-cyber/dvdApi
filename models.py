from pydantic import BaseModel
from datetime import datetime


class DVD(BaseModel):
    id: int
    title: str
    genre: str
    year: int
    director: str
    available: bool = True


class RentalRequest(BaseModel):
    customer_name: str
    dvd_id: int
    days: int = 7


class Rental(BaseModel):
    id: int
    customer_name: str
    dvd_id: int
    dvd_title: str
    rental_date: datetime
    return_date: datetime
