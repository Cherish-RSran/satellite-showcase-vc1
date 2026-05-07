from sqlalchemy import Column, Integer, String, Text, Date, Integer, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Article(Base):
    __tablename__ = "articles"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)  # 富文本
    category = Column(String(50), nullable=False)
    cover_image = Column(String(255), nullable=True)
    publish_date = Column(Date, nullable=False)
    view_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())