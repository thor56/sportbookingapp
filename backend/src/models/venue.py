import uuid
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Integer
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from core.database import Base

class Venue(Base):
    __tablename__ = "venues"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    vendor_id = Column(UUID(as_uuid=True), ForeignKey("vendor_demo.id"), nullable=False)

    name = Column(String(200), nullable=False)
    address = Column(Text, nullable=True)
    city = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)

    images = Column(JSONB, default=list)  # list of image URLs
    primary_sport = Column(String(50), nullable=False)
    amenities = Column(JSONB, default=list)  # list of strings
    price_per_hour = Column(Integer, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
