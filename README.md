# Hacker News API

使用 FastAPI + PostgreSQL + SQLAlchemy 建立的新聞管理 API

## 技術

- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Swagger

## 功能

- Create News
- Read News
- Update News
- Delete News

## 啟動   >>> 現在全部只要 docker compose up -d

uvicorn app.main:app --reload

## Swagger

http://127.0.0.1:8000/docs



## 忘記n8n密碼時
docker exec -it <n8n-container> sh
n8n user-management:reset

## 再來
docker stop d133629edb22

或

PowerShell
docker rm -f d133629edb22




## N8N
Host:
postgres

Port:
5432

Database:
appdb

User:
admin

Password:
admin123


## PG建表

CREATE TABLE news (
    id SERIAL PRIMARY KEY,
    title TEXT,
    link TEXT,
    published_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


## 上 Git 存版本 
git add .



git commit -m "Add n8n RSS pipeline with PostgreSQL"  
#   git commit -m "這次改版的名稱或增減的東西"



https://github.com/lun-7055/HAKER-NEWS.git