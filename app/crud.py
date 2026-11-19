from sqlalchemy import or_
from sqlalchemy.orm import Session

from . import models, schemas


def get_news(db: Session, news_id: int) -> models.NewsItem | None:
    return db.get(models.NewsItem, news_id)


def list_news(
    db: Session,
    skip: int = 0,
    limit: int = 20,
    search: str | None = None,
) -> list[models.NewsItem]:
    query = db.query(models.NewsItem)
    if search:
        pattern = f"%{search}%"
        query = query.filter(
            or_(
                models.NewsItem.title.ilike(pattern),
                models.NewsItem.author.ilike(pattern),
            )
        )
    return query.order_by(models.NewsItem.created_at.desc(), models.NewsItem.id.desc()).offset(skip).limit(limit).all()


def create_news(db: Session, news: schemas.NewsCreate) -> models.NewsItem:
    data = news.model_dump()
    if data.get("url") is not None:
        data["url"] = str(data["url"])
    item = models.NewsItem(**data)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_news(
    db: Session,
    item: models.NewsItem,
    news: schemas.NewsUpdate,
) -> models.NewsItem:
    for field, value in news.model_dump(exclude_unset=True).items():
        if field == "url" and value is not None:
            value = str(value)
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item


def delete_news(db: Session, item: models.NewsItem) -> None:
    db.delete(item)
    db.commit()