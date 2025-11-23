from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import SessionLocal
from schemas.venue import VenueCreate, VenueResponse
from models.venue import Venue

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/venues", response_model=VenueResponse)
def create_venue(payload: VenueCreate, db: Session = Depends(get_db)):
    venue = Venue(
        vendor_id=payload.vendor_id,
        name=payload.name,
        address=payload.address,
        city=payload.city,
        description=payload.description,
        images=[str(img) for img in payload.images] if payload.images else [],
        primary_sport=payload.primary_sport,
        amenities=payload.amenities,
        price_per_hour=payload.price_per_hour
    )
    db.add(venue)
    db.commit()
    db.refresh(venue)
    return venue


@router.get("/venues", response_model=list[VenueResponse])
def list_venues(db: Session = Depends(get_db)):
    return db.query(Venue).all()


@router.get("/venues/{venue_id}", response_model=VenueResponse)
def get_venue(venue_id: str, db: Session = Depends(get_db)):
    venue = db.query(Venue).filter_by(id=venue_id).first()
    if not venue:
        raise HTTPException(404, "Venue not found")
    return venue
