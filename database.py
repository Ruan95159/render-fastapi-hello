import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 讀取環境變數，若無則預設為本地 SQLite 檔案
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///./sql_app.db")

# Render 的 PostgreSQL 網址開頭常為 postgres://，但 SQLAlchemy 要求 postgresql://
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# 如果是 SQLite，需要 check_same_thread: False 來支援多執行緒
connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# 取得資料庫 Session 的 Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
