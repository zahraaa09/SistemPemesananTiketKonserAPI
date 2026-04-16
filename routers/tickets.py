from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas, auth

router = APIRouter(prefix="/tickets", tags=["Tickets"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.TicketOut)
def book_ticket(
    ticket: schemas.TicketCreate,
    db: Session = Depends(get_db),
    current_user=Depends(auth.get_current_user)
):
    concert = db.query(models.Concert).filter(models.Concert.id == ticket.concert_id).first()
    if not concert:
        raise HTTPException(status_code=404, detail="Concert not found")

    new_ticket = models.Ticket(user_id=current_user.id, concert_id=ticket.concert_id)
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)
    return new_ticket

@router.get("/", response_model=list[schemas.TicketOut])
def my_tickets(
    db: Session = Depends(get_db),
    current_user=Depends(auth.get_current_user)
):
    return db.query(models.Ticket).filter(models.Ticket.user_id == current_user.id).all()