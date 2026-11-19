from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .database import engine, get_db


models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Haker News API",
    description="A simple Hacker News-style API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["system"])
def root():
    return {"message": "Haker News API"}


@app.get("/health", tags=["system"])
def health():
    return {"status": "ok"}


@app.post("/news", response_model=schemas.NewsResponse, status_code=status.HTTP_201_CREATED, tags=["news"])
def create_news(news: schemas.NewsCreate, db: Session = Depends(get_db)):
    return crud.create_news(db, news)


@app.get("/news", response_model=list[schemas.NewsResponse], tags=["news"])
def list_news(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=100),
    search: str | None = Query(default=None, max_length=100),
    db: Session = Depends(get_db),
):
    return crud.list_news(db, skip=skip, limit=limit, search=search)


@app.get("/news/{news_id}", response_model=schemas.NewsResponse, tags=["news"])
def get_news(news_id: int, db: Session = Depends(get_db)):
    item = crud.get_news(db, news_id)
    if item is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "News item not found")
    return item


@app.patch("/news/{news_id}", response_model=schemas.NewsResponse, tags=["news"])
def update_news(news_id: int, news: schemas.NewsUpdate, db: Session = Depends(get_db)):
    item = crud.get_news(db, news_id)
    if item is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "News item not found")
    return crud.update_news(db, item, news)


@app.delete("/news/{news_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["news"])
def delete_news(news_id: int, db: Session = Depends(get_db)):
    item = crud.get_news(db, news_id)
    if item is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "News item not found")
    crud.delete_news(db, item)
