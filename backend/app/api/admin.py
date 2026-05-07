from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from jose import JWTError, jwt
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from app.database import get_db
from app.schemas.admin import AdminCreate, AdminLogin, Token, TokenData
from app.schemas.satellite import SatelliteResponse, SatelliteCreate, SatelliteUpdate, SatelliteImageCreate, SatelliteImageResponse
from app.schemas.news import NewsResponse, NewsCreate, NewsUpdate
from app.schemas.article import ArticleResponse, ArticleCreate, ArticleUpdate
from app.crud.admin import admin_crud
from app.crud.satellite import satellite_crud
from app.crud.news import news_crud
from app.crud.article import article_crud
from app.config import settings
from typing import Optional

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/admin/login")

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt

def get_current_admin(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无法验证凭据",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except JWTError:
        raise credentials_exception
    admin = admin_crud.get_admin(db, username=token_data.username)
    if admin is None:
        raise credentials_exception
    return admin

@router.post("/login", response_model=Token)
async def login(admin_login: AdminLogin, db: Session = Depends(get_db)):
    """管理员登录"""
    admin = admin_crud.get_admin(db, admin_login.username)
    if not admin or not admin_crud.verify_password(admin_login.password, admin.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": admin.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer", "username": admin.username}

@router.get("/satellites", response_model=list[SatelliteResponse])
async def get_admin_satellites(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """管理端卫星列表"""
    satellites = satellite_crud.get_satellites(db, skip=skip, limit=limit)
    return satellites

@router.post("/satellites", response_model=SatelliteResponse)
async def create_satellite(satellite: SatelliteCreate, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """创建卫星"""
    return satellite_crud.create_satellite(db, satellite)

@router.put("/satellites/{satellite_id}", response_model=SatelliteResponse)
async def update_satellite(satellite_id: int, satellite: SatelliteUpdate, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """更新卫星"""
    updated_satellite = satellite_crud.update_satellite(db, satellite_id, satellite)
    if not updated_satellite:
        raise HTTPException(status_code=404, detail="卫星不存在")
    return updated_satellite

@router.delete("/satellites/{satellite_id}")
async def delete_satellite(satellite_id: int, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """删除卫星"""
    deleted_satellite = satellite_crud.delete_satellite(db, satellite_id)
    if not deleted_satellite:
        raise HTTPException(status_code=404, detail="卫星不存在")
    return {"message": "卫星删除成功"}

# 卫星影像管理接口
@router.get("/satellites/{satellite_id}/images", response_model=list[SatelliteImageResponse])
async def get_satellite_images(satellite_id: int, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """获取卫星影像列表"""
    images = satellite_crud.get_satellite_images(db, satellite_id)
    return images

@router.post("/satellites/{satellite_id}/images", response_model=SatelliteImageResponse)
async def create_satellite_image(satellite_id: int, image: SatelliteImageCreate, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """添加卫星影像"""
    image_data = image.model_dump()
    image_data['satellite_id'] = satellite_id
    return satellite_crud.create_satellite_image(db, image_data)

@router.delete("/satellites/images/{image_id}")
async def delete_satellite_image(image_id: int, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """删除卫星影像"""
    deleted = satellite_crud.delete_satellite_image(db, image_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="影像不存在")
    return {"message": "影像删除成功"}

# 用户管理接口
@router.get("/users", response_model=list[dict])
async def get_admin_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """获取用户列表"""
    users = admin_crud.get_admins(db, skip=skip, limit=limit)
    return [{"id": u.id, "username": u.username, "email": u.email, "created_at": u.created_at} for u in users]

@router.post("/users")
async def create_admin_user(username: str, password: str, email: Optional[str] = None, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """创建用户"""
    existing = admin_crud.get_admin(db, username)
    if existing:
        raise HTTPException(status_code=400, detail="用户名已存在")
    admin = admin_crud.create_admin(db, {"username": username, "password": password, "email": email})
    return {"message": "用户创建成功", "user": {"id": admin.id, "username": admin.username}}

@router.put("/users/{user_id}")
async def update_admin_user(user_id: int, username: Optional[str] = None, email: Optional[str] = None, password: Optional[str] = None, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """更新用户"""
    updated = admin_crud.update_admin(db, user_id, username, email, password)
    if not updated:
        raise HTTPException(status_code=404, detail="用户不存在")
    return {"message": "用户更新成功"}

@router.delete("/users/{user_id}")
async def delete_admin_user(user_id: int, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """删除用户"""
    deleted = admin_crud.delete_admin(db, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="用户不存在")
    return {"message": "用户删除成功"}

# 新闻管理接口
@router.get("/news", response_model=list[NewsResponse])
async def get_admin_news(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """管理端新闻列表"""
    return news_crud.get_news_list(db, skip=skip, limit=limit)

@router.post("/news", response_model=NewsResponse)
async def create_news(news: NewsCreate, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """创建新闻"""
    return news_crud.create_news(db, news)

@router.put("/news/{news_id}", response_model=NewsResponse)
async def update_news(news_id: int, news: NewsUpdate, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """更新新闻"""
    updated_news = news_crud.update_news(db, news_id, news)
    if not updated_news:
        raise HTTPException(status_code=404, detail="新闻不存在")
    return updated_news

@router.delete("/news/{news_id}")
async def delete_news(news_id: int, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """删除新闻"""
    deleted_news = news_crud.delete_news(db, news_id)
    if not deleted_news:
        raise HTTPException(status_code=404, detail="新闻不存在")
    return {"message": "新闻删除成功"}

# 文章管理接口
@router.get("/articles", response_model=list[ArticleResponse])
async def get_admin_articles(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """管理端文章列表"""
    return article_crud.get_articles(db, skip=skip, limit=limit)

@router.post("/articles", response_model=ArticleResponse)
async def create_article(article: ArticleCreate, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """创建文章"""
    return article_crud.create_article(db, article)

@router.put("/articles/{article_id}", response_model=ArticleResponse)
async def update_article(article_id: int, article: ArticleUpdate, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """更新文章"""
    updated_article = article_crud.update_article(db, article_id, article)
    if not updated_article:
        raise HTTPException(status_code=404, detail="文章不存在")
    return updated_article

@router.delete("/articles/{article_id}")
async def delete_article(article_id: int, db: Session = Depends(get_db), current_admin: str = Depends(get_current_admin)):
    """删除文章"""
    deleted_article = article_crud.delete_article(db, article_id)
    if not deleted_article:
        raise HTTPException(status_code=404, detail="文章不存在")
    return {"message": "文章删除成功"}