from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import List, Optional

class SatelliteBase(BaseModel):
    name: str = Field(..., max_length=100)
    name_en: str = Field(..., max_length=100)
    country: str = Field(..., max_length=50)
    type: str = Field(..., max_length=50)
    launch_date: date
    operator: str = Field(..., max_length=100)
    orbit_type: str = Field(..., max_length=50)
    orbit_height: float = Field(..., ge=0)
    resolution: float = Field(..., ge=0)
    revisit_period: float = Field(..., ge=0)
    swath_width: float = Field(..., ge=0)
    description: Optional[str] = None
    cover_image: Optional[str] = None
    download_url: Optional[str] = None
    is_active: bool = True

class SatelliteCreate(SatelliteBase):
    pass

class SatelliteUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    name_en: Optional[str] = Field(None, max_length=100)
    country: Optional[str] = Field(None, max_length=50)
    type: Optional[str] = Field(None, max_length=50)
    launch_date: Optional[date] = None
    operator: Optional[str] = Field(None, max_length=100)
    orbit_type: Optional[str] = Field(None, max_length=50)
    orbit_height: Optional[float] = Field(None, ge=0)
    resolution: Optional[float] = Field(None, ge=0)
    revisit_period: Optional[float] = Field(None, ge=0)
    swath_width: Optional[float] = Field(None, ge=0)
    description: Optional[str] = None
    cover_image: Optional[str] = None
    download_url: Optional[str] = None
    is_active: Optional[bool] = None

class SatelliteResponse(SatelliteBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

class SatelliteImageBase(BaseModel):
    image_url: str = Field(..., max_length=255)
    thumbnail_url: Optional[str] = None
    capture_date: Optional[datetime] = None
    location: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    is_preview: bool = False

class SatelliteImageCreate(SatelliteImageBase):
    satellite_id: Optional[int] = None

class SatelliteImageResponse(SatelliteImageBase):
    id: int
    satellite_id: int
    
    class Config:
        from_attributes = True