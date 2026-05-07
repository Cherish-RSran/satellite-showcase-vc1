import os

# 确保data目录存在
os.makedirs("data", exist_ok=True)

from app.database import engine, Base
from app.models import Satellite, SatelliteImage, News, Article, Admin

print("正在创建数据库表结构...")
Base.metadata.create_all(bind=engine)
print("数据库表结构创建完成！")

# 创建默认管理员
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.crud.admin import admin_crud
from app.schemas.admin import AdminCreate

db = SessionLocal()
try:
    # 检查是否已有管理员
    existing_admin = admin_crud.get_admin(db, "admin")
    if not existing_admin:
        # 创建默认管理员，密码为 admin123
        admin = AdminCreate(username="admin", password="admin123")
        admin_crud.create_admin(db, admin)
        print("默认管理员创建成功，用户名: admin, 密码: admin123")
    else:
        print("管理员已存在")
except Exception as e:
    print(f"创建管理员时出错: {e}")
finally:
    db.close()