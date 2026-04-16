from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)

    tickets = relationship("Ticket", back_populates="user")

class Concert(Base):
    __tablename__ = "concerts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    artist = Column(String)
    location = Column(String)
    price = Column(Integer)

    tickets = relationship("Ticket", back_populates="concert")

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    concert_id = Column(Integer, ForeignKey("concerts.id"))

    user = relationship("User", back_populates="tickets")
    concert = relationship("Concert", back_populates="tickets")