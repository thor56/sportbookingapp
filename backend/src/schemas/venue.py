from pydantic import BaseModel, HttpUrl
from typing import List, Optional
from pydantic import BaseModel, HttpUrl
from typing import List, Optional
from uuid import UUID

class VenueCreate(BaseModel):
    vendor_id: str
    name: str
    address: Optional[str]
    city: str
    description: Optional[str]
    images: Optional[List[HttpUrl]] = []
    primary_sport: str
    amenities: Optional[List[str]] = []
    price_per_hour: Optional[int]

class VenueResponse(BaseModel):
    id: UUID
    vendor_id: UUID
    name: str
    address: Optional[str]
    city: str
    description: Optional[str]
    images: Optional[list]
    primary_sport: str
    amenities: Optional[list]
    price_per_hour: Optional[int]

    class Config:
        from_attributes = True
