from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str

class ConcertCreate(BaseModel):
    title: str
    artist: str
    location: str
    price: int

class ConcertOut(BaseModel):
    id: int
    title: str
    artist: str
    location: str
    price: int

class TicketCreate(BaseModel):
    concert_id: int

class TicketOut(BaseModel):
    id: int
    user_id: int
    concert_id: int