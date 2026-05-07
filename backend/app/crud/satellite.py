from sqlalchemy.orm import Session
from app.models.satellite import Satellite, SatelliteImage
from app.schemas.satellite import SatelliteCreate, SatelliteUpdate, SatelliteImageCreate
from typing import List, Optional

class SatelliteCRUD:
    def get_satellite(self, db: Session, satellite_id: int) -> Optional[Satellite]:
        return db.query(Satellite).filter(Satellite.id == satellite_id).first()
    
    def get_satellites(self, db: Session, skip: int = 0, limit: int = 100, 
                       country: Optional[str] = None, type: Optional[str] = None,
                       resolution_min: Optional[float] = None, resolution_max: Optional[float] = None,
                       launch_start: Optional[str] = None, launch_end: Optional[str] = None,
                       sort_by: Optional[str] = None) -> List[Satellite]:
        query = db.query(Satellite).filter(Satellite.is_active == True)
        
        if country:
            query = query.filter(Satellite.country == country)
        if type:
            query = query.filter(Satellite.type == type)
        if resolution_min is not None:
            query = query.filter(Satellite.resolution >= resolution_min)
        if resolution_max is not None:
            query = query.filter(Satellite.resolution <= resolution_max)
        if launch_start:
            query = query.filter(Satellite.launch_date >= launch_start)
        if launch_end:
            query = query.filter(Satellite.launch_date <= launch_end)
        
        if sort_by:
            if sort_by == 'launch_date_desc':
                query = query.order_by(Satellite.launch_date.desc())
            elif sort_by == 'launch_date_asc':
                query = query.order_by(Satellite.launch_date.asc())
            elif sort_by == 'resolution_asc':
                query = query.order_by(Satellite.resolution.asc())
            elif sort_by == 'resolution_desc':
                query = query.order_by(Satellite.resolution.desc())
            elif sort_by == 'name':
                query = query.order_by(Satellite.name.asc())
        
        return query.offset(skip).limit(limit).all()
    
    def create_satellite(self, db: Session, satellite: SatelliteCreate) -> Satellite:
        db_satellite = Satellite(**satellite.model_dump())
        db.add(db_satellite)
        db.commit()
        db.refresh(db_satellite)
        return db_satellite
    
    def update_satellite(self, db: Session, satellite_id: int, satellite: SatelliteUpdate) -> Optional[Satellite]:
        db_satellite = self.get_satellite(db, satellite_id)
        if db_satellite:
            update_data = satellite.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_satellite, field, value)
            db.commit()
            db.refresh(db_satellite)
        return db_satellite
    
    def delete_satellite(self, db: Session, satellite_id: int) -> Optional[Satellite]:
        db_satellite = self.get_satellite(db, satellite_id)
        if db_satellite:
            db.delete(db_satellite)
            db.commit()
        return db_satellite
    
    def get_satellite_types(self, db: Session) -> List[str]:
        return db.query(Satellite.type).distinct().all()
    
    def get_satellite_countries(self, db: Session) -> List[str]:
        return db.query(Satellite.country).distinct().all()
    
    def get_satellite_images(self, db: Session, satellite_id: int) -> List[SatelliteImage]:
        return db.query(SatelliteImage).filter(SatelliteImage.satellite_id == satellite_id).all()
    
    def create_satellite_image(self, db: Session, image_data: dict) -> SatelliteImage:
        db_image = SatelliteImage(**image_data)
        db.add(db_image)
        db.commit()
        db.refresh(db_image)
        return db_image

    def delete_satellite_image(self, db: Session, image_id: int) -> bool:
        db_image = db.query(SatelliteImage).filter(SatelliteImage.id == image_id).first()
        if db_image:
            db.delete(db_image)
            db.commit()
            return True
        return False

satellite_crud = SatelliteCRUD()