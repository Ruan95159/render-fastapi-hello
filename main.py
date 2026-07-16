from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, SessionLocal, get_db

# 自動建立資料表 (若是 SQLite 會建立 sql_app.db 檔案)
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# 啟動時自動初始化模擬資料
@app.on_event("startup")
def startup_event():
    db = SessionLocal()
    try:
        if db.query(models.Book).count() == 0:
            mock_book_1 = models.Book(
                title="The Great Gatsby", 
                author="F. Scott Fitzgerald", 
                published_year=1925, 
                genre="Fiction"
            )
            mock_book_2 = models.Book(
                title="1984", 
                author="George Orwell", 
                published_year=1949, 
                genre="Dystopian"
            )
            db.add(mock_book_1)
            db.add(mock_book_2)
            db.commit()
    finally:
        db.close()


@app.get("/")
def read_root():
    return {"message": "Hello"}

@app.get("/api/hello")
def read_api_hello():
    return {"message": "Hello from API"}


# CRUD 路由

# 1. 取得所有書籍
@app.get("/books", response_model=List[schemas.Book])
def get_books(db: Session = Depends(get_db)):
    books = db.query(models.Book).all()
    return books

# 2. 取得單一書籍
@app.get("/books/{book_id}", response_model=schemas.Book)
def get_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

# 3. 新增書籍
@app.post("/books", response_model=schemas.Book, status_code=201)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    db_book = models.Book(
        title=book.title,
        author=book.author,
        published_year=book.published_year,
        genre=book.genre
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

# 4. 更新書籍
@app.put("/books/{book_id}", response_model=schemas.Book)
def update_book(book_id: int, book_update: schemas.BookUpdate, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    # 取得傳入有設定的欄位資料並更新
    update_data = book_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_book, key, value)
        
    db.commit()
    db.refresh(db_book)
    return db_book

# 5. 刪除書籍
@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    db.delete(db_book)
    db.commit()
    return {"message": f"Book with id {book_id} has been deleted"}
