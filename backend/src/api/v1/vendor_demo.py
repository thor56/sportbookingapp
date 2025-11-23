from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import SessionLocal
from schemas.vendor_demo import VendorDemoCreate, VendorDemoResponse
from models.vendor_demo import VendorDemo
from utils.slugify import generate_slug

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/vendor-template", response_model=VendorDemoResponse)
def create_vendor_template(payload: VendorDemoCreate, db: Session = Depends(get_db)):
    slug = generate_slug(payload.name)

    vendor = VendorDemo(
        slug=slug,
        name=payload.name,
        logo_url=str(payload.logo_url) if payload.logo_url else None,
        primary_color=payload.primary_color,
        secondary_color=payload.secondary_color,
        description=payload.description,
    )

    db.add(vendor)
    db.commit()
    db.refresh(vendor)

    return vendor



@router.get("/vendor-template/{slug}", response_model=VendorDemoResponse)
def get_vendor_template(slug: str, db: Session = Depends(get_db)):
    vendor = db.query(VendorDemo).filter_by(slug=slug).first()
    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor template not found")
    return vendor
