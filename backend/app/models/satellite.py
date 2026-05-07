from sqlalchemy import Column, Integer, String, Float, Boolean, Date, ForeignKey, Text, DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base

class Satellite(Base):
    __tablename__ = "satellites"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    name_en = Column(String(100), nullable=False)
    country = Column(String(50), nullable=False)
    type = Column(String(50), nullable=False)  # 光学/雷达/气象/海洋/导航等
    launch_date = Column(Date, nullable=False)
    operator = Column(String(100), nullable=False)
    orbit_type = Column(String(50), nullable=False)
    orbit_height = Column(Float, nullable=False)  # 轨道高度, km
    resolution = Column(Float, nullable=False)  # 分辨率, m
    revisit_period = Column(Float, nullable=False)  # 重访周期, 天
    swath_width = Column(Float, nullable=False)  # 幅宽, km
    description = Column(Text, nullable=True)
    cover_image = Column(String(255), nullable=True)
    download_url = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # 关系
    images = relationship("SatelliteImage", back_populates="satellite", cascade="all, delete-orphan")

class SatelliteImage(Base):
    __tablename__ = "satellite_images"
    
    id = Column(Integer, primary_key=True, index=True)
    satellite_id = Column(Integer, ForeignKey("satellites.id"), nullable=False)
    image_url = Column(String(255), nullable=False)
    thumbnail_url = Column(String(255), nullable=True)
    capture_date = Column(DateTime(timezone=True), nullable=True)
    location = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)
    is_preview = Column(Boolean, default=False)
    
    # 关系
    satellite = relationship("Satellite", back_populates="images")