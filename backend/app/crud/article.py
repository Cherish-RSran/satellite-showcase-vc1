from sqlalchemy.orm import Session
from app.models.article import Article
from app.schemas.article import ArticleCreate, ArticleUpdate
from typing import List, Optional

class ArticleCRUD:
    def get_article(self, db: Session, article_id: int) -> Optional[Article]:
        article = db.query(Article).filter(Article.id == article_id).first()
        if article:
            article.view_count += 1
            db.commit()
            db.refresh(article)
        return article
    
    def get_articles(self, db: Session, skip: int = 0, limit: int = 100, category: Optional[str] = None) -> List[Article]:
        query = db.query(Article)
        if category:
            query = query.filter(Article.category == category)
        return query.order_by(Article.publish_date.desc()).offset(skip).limit(limit).all()
    
    def create_article(self, db: Session, article: ArticleCreate) -> Article:
        db_article = Article(**article.model_dump())
        db.add(db_article)
        db.commit()
        db.refresh(db_article)
        return db_article
    
    def update_article(self, db: Session, article_id: int, article: ArticleUpdate) -> Optional[Article]:
        db_article = db.query(Article).filter(Article.id == article_id).first()
        if db_article:
            update_data = article.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_article, field, value)
            db.commit()
            db.refresh(db_article)
        return db_article
    
    def delete_article(self, db: Session, article_id: int) -> Optional[Article]:
        db_article = db.query(Article).filter(Article.id == article_id).first()
        if db_article:
            db.delete(db_article)
            db.commit()
        return db_article

article_crud = ArticleCRUD()