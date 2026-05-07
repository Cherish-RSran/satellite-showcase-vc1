from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.schemas.satellite import SatelliteResponse, SatelliteImageResponse
from app.crud.satellite import satellite_crud

router = APIRouter()

@router.get("", response_model=List[SatelliteResponse])
async def get_satellites(
    skip: int = 0,
    limit: int = 100,
    country: Optional[str] = Query(None, description="国家筛选"),
    type: Optional[str] = Query(None, description="类型筛选"),
    resolution_min: Optional[float] = Query(None, description="最小分辨率"),
    resolution_max: Optional[float] = Query(None, description="最大分辨率"),
    launch_start: Optional[str] = Query(None, description="发射日期开始"),
    launch_end: Optional[str] = Query(None, description="发射日期结束"),
    sort_by: Optional[str] = Query("launch_date_desc", description="排序方式"),
    db: Session = Depends(get_db)
):
    """获取卫星列表(支持筛选)"""
    satellites = satellite_crud.get_satellites(
        db, 
        skip=skip, 
        limit=limit, 
        country=country, 
        type=type,
        resolution_min=resolution_min,
        resolution_max=resolution_max,
        launch_start=launch_start,
        launch_end=launch_end,
        sort_by=sort_by
    )
    return satellites

@router.get("/{satellite_id}", response_model=SatelliteResponse)
async def get_satellite(satellite_id: int, db: Session = Depends(get_db)):
    """获取卫星详情"""
    satellite = satellite_crud.get_satellite(db, satellite_id)
    if not satellite:
        raise HTTPException(status_code=404, detail="卫星不存在")
    return satellite

@router.get("/{satellite_id}/images", response_model=List[SatelliteImageResponse])
async def get_satellite_images(satellite_id: int, db: Session = Depends(get_db)):
    """获取卫星影像"""
    images = satellite_crud.get_satellite_images(db, satellite_id)
    return images

@router.get("/types", response_model=List[str])
async def get_satellite_types(db: Session = Depends(get_db)):
    """获取卫星类型列表"""
    types = satellite_crud.get_satellite_types(db)
    return [t[0] for t in types]

@router.get("/countries", response_model=List[str])
async def get_satellite_countries(db: Session = Depends(get_db)):
    """获取国家列表"""
    countries = satellite_crud.get_satellite_countries(db)
    return [c[0] for c in countries]