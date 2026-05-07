from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional

class NewsBase(BaseModel):
    title: str = Field(..., max_length=200)
    content: str
    publish_date: date
    source: Optional[str] = Field(None, max_length=100)
    cover_image: Optional[str] = None
    is_top: bool = False

class NewsCreate(NewsBase):
    pass

class NewsUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=200)
    content: Optional[str] = None
    publish_date: Optional[date] = None
    source: Optional[str] = Field(None, max_length=100)
    cover_image: Optional[str] = None
    is_top: Optional[bool] = None

class NewsResponse(NewsBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True