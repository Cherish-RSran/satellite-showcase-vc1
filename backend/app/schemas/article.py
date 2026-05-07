from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional

class ArticleBase(BaseModel):
    title: str = Field(..., max_length=200)
    content: str  # 富文本
    category: str = Field(..., max_length=50)
    cover_image: Optional[str] = None
    publish_date: date

class ArticleCreate(ArticleBase):
    pass

class ArticleUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=200)
    content: Optional[str] = None
    category: Optional[str] = Field(None, max_length=50)
    cover_image: Optional[str] = None
    publish_date: Optional[date] = None

class ArticleResponse(ArticleBase):
    id: int
    view_count: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True