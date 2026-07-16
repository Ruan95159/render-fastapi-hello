from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

# 模擬資料庫
books_db = {
    1: {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "published_year": 1925, "genre": "Fiction"},
    2: {"id": 2, "title": "1984", "author": "George Orwell", "published_year": 1949, "genre": "Dystopian"}
}

# Pydantic 資料模型
class Book(BaseModel):
    id: int
    title: str
    author: str
    published_year: int
    genre: Optional[str] = None

class BookCreate(BaseModel):
    title: str
    author: str
    published_year: int
    genre: Optional[str] = None

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    published_year: Optional[int] = None
    genre: Optional[str] = None


@app.get("/")
def read_root():
    return {"message": "Hello"}

@app.get("/api/hello")
def read_api_hello():
    return {"message": "Hello from API"}


# CRUD 路由

# 1. 取得所有書籍
@app.get("/books", response_model=List[Book])
def get_books():
    return list(books_db.values())

# 2. 取得單一書籍
@app.get("/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    if book_id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    return books_db[book_id]

# 3. 新增書籍
@app.post("/books", response_model=Book, status_code=201)
def create_book(book: BookCreate):
    new_id = max(books_db.keys(), default=0) + 1
    new_book = {
        "id": new_id,
        "title": book.title,
        "author": book.author,
        "published_year": book.published_year,
        "genre": book.genre
    }
    books_db[new_id] = new_book
    return new_book

# 4. 更新書籍
@app.put("/books/{book_id}", response_model=Book)
def update_book(book_id: int, book_update: BookUpdate):
    if book_id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    
    current_book = books_db[book_id]
    # 使用 model_dump(exclude_unset=True) 只更新有傳入的欄位 (Pydantic v2)
    update_data = book_update.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        current_book[key] = value
        
    books_db[book_id] = current_book
    return current_book

# 5. 刪除書籍
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    if book_id not in books_db:
        raise HTTPException(status_code=404, detail="Book not found")
    del books_db[book_id]
    return {"message": f"Book with id {book_id} has been deleted"}
