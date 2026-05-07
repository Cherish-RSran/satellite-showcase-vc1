from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.schemas.article import ArticleResponse
from app.crud.article import article_crud

router = APIRouter()

@router.get("", response_model=List[ArticleResponse])
async def get_articles(
    skip: int = 0,
    limit: int = 100,
    category: Optional[str] = Query(None, description="分类筛选"),
    db: Session = Depends(get_db)
):
    """获取科普文章"""
    articles = article_crud.get_articles(db, skip=skip, limit=limit, category=category)
    return articles

@router.get("/{article_id}", response_model=ArticleResponse)
async def get_article_detail(article_id: int, db: Session = Depends(get_db)):
    """获取文章详情"""
    article = article_crud.get_article(db, article_id)
    if not article:
        raise HTTPException(status_code=404, detail="文章不存在")
    return article
