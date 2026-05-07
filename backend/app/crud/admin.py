from sqlalchemy.orm import Session
from app.models.admin import Admin
from app.schemas.admin import AdminCreate
from typing import Optional
import hashlib
import uuid

class AdminCRUD:
    def get_password_hash(self, password: str) -> str:
        salt = uuid.uuid4().hex
        hashed_password = hashlib.sha256((salt + password).encode()).hexdigest()
        return f"{salt}${hashed_password}"
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        parts = hashed_password.split('$')
        if len(parts) != 2:
            return False
        salt = parts[0]
        stored_hash = parts[1]
        computed_hash = hashlib.sha256((salt + plain_password).encode()).hexdigest()
        return computed_hash == stored_hash
    
    def get_admin(self, db: Session, username: str) -> Optional[Admin]:
        return db.query(Admin).filter(Admin.username == username).first()
    
    def create_admin(self, db: Session, admin: AdminCreate) -> Admin:
        hashed_password = self.get_password_hash(admin.password)
        db_admin = Admin(username=admin.username, password_hash=hashed_password)
        db.add(db_admin)
        db.commit()
        db.refresh(db_admin)
        return db_admin
    
    def get_admins(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Admin).offset(skip).limit(limit).all()
    
    def get_admin_by_id(self, db: Session, admin_id: int) -> Optional[Admin]:
        return db.query(Admin).filter(Admin.id == admin_id).first()
    
    def update_admin(self, db: Session, admin_id: int, username: Optional[str] = None, 
                    email: Optional[str] = None, password: Optional[str] = None) -> Optional[Admin]:
        db_admin = self.get_admin_by_id(db, admin_id)
        if not db_admin:
            return None
        if username:
            db_admin.username = username
        if email:
            db_admin.email = email
        if password:
            db_admin.password_hash = self.get_password_hash(password)
        db.commit()
        db.refresh(db_admin)
        return db_admin
    
    def delete_admin(self, db: Session, admin_id: int) -> bool:
        db_admin = self.get_admin_by_id(db, admin_id)
        if db_admin:
            db.delete(db_admin)
            db.commit()
            return True
        return False

admin_crud = AdminCRUD()