from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.schemas.news import NewsResponse
from app.crud.news import news_crud

router = APIRouter()

@router.get("", response_model=List[NewsResponse])
async def get_news(
    skip: int = 0,
    limit: int = 100,
    is_top: Optional[bool] = Query(None, description="是否置顶"),
    db: Session = Depends(get_db)
):
    """获取新闻列表"""
    news_list = news_crud.get_news_list(db, skip=skip, limit=limit, is_top=is_top)
    return news_list

@router.get("/{news_id}", response_model=NewsResponse)
async def get_news_detail(news_id: int, db: Session = Depends(get_db)):
    """获取新闻详情"""
    news = news_crud.get_news(db, news_id)
    if not news:
        raise HTTPException(status_code=404, detail="新闻不存在")
    return news