from pydantic import BaseModel, HttpUrl
from typing import Optional

class VendorDemoCreate(BaseModel):
    name: str
    logo_url: Optional[HttpUrl] = None
    primary_color: Optional[str] = None
    secondary_color: Optional[str] = None
    description: Optional[str] = None


class VendorDemoResponse(BaseModel):
    slug: str
    name: str
    logo_url: Optional[str]
    primary_color: Optional[str]
    secondary_color: Optional[str]
    description: Optional[str]

    class Config:
        from_attributes = True
