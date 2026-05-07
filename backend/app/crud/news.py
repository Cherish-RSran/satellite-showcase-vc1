from sqlalchemy.orm import Session
from app.models.news import News
from app.schemas.news import NewsCreate, NewsUpdate
from typing import List, Optional

class NewsCRUD:
    def get_news(self, db: Session, news_id: int) -> Optional[News]:
        return db.query(News).filter(News.id == news_id).first()
    
    def get_news_list(self, db: Session, skip: int = 0, limit: int = 100, is_top: Optional[bool] = None) -> List[News]:
        query = db.query(News)
        if is_top is not None:
            query = query.filter(News.is_top == is_top)
        return query.order_by(News.publish_date.desc()).offset(skip).limit(limit).all()
    
    def create_news(self, db: Session, news: NewsCreate) -> News:
        db_news = News(**news.model_dump())
        db.add(db_news)
        db.commit()
        db.refresh(db_news)
        return db_news
    
    def update_news(self, db: Session, news_id: int, news: NewsUpdate) -> Optional[News]:
        db_news = self.get_news(db, news_id)
        if db_news:
            update_data = news.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_news, field, value)
            db.commit()
            db.refresh(db_news)
        return db_news
    
    def delete_news(self, db: Session, news_id: int) -> Optional[News]:
        db_news = self.get_news(db, news_id)
        if db_news:
            db.delete(db_news)
            db.commit()
        return db_news

news_crud = NewsCRUD()