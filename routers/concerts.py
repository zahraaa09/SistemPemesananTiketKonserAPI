from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas

router = APIRouter(prefix="/concerts", tags=["Concerts"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.ConcertOut)
def create_concert(concert: schemas.ConcertCreate, db: Session = Depends(get_db)):
    new_concert = models.Concert(**concert.dict())
    db.add(new_concert)
    db.commit()
    db.refresh(new_concert)
    return new_concert

@router.get("/", response_model=list[schemas.ConcertOut])
def list_concerts(db: Session = Depends(get_db)):
    return db.query(models.Concert).all()

@router.get("/{concert_id}", response_model=schemas.ConcertOut)
def get_concert(concert_id: int, db: Session = Depends(get_db)):
    concert = db.query(models.Concert).filter(models.Concert.id == concert_id).first()
    if not concert:
        raise HTTPException(status_code=404, detail="Concert not found")
    return concert

@router.put("/{concert_id}", response_model=schemas.ConcertOut)
def update_concert(concert_id: int, concert: schemas.ConcertCreate, db: Session = Depends(get_db)):
    existing = db.query(models.Concert).filter(models.Concert.id == concert_id).first()
    if not existing:
        raise HTTPException(status_code=404, detail="Concert not found")
    for key, value in concert.dict().items():
        setattr(existing, key, value)
    db.commit()
    db.refresh(existing)
    return existing

@router.delete("/{concert_id}")
def delete_concert(concert_id: int, db: Session = Depends(get_db)):
    concert = db.query(models.Concert).filter(models.Concert.id == concert_id).first()
    if not concert:
        raise HTTPException(status_code=404, detail="Concert not found")
    db.delete(concert)
    db.commit()
    return {"message": "Concert deleted"}