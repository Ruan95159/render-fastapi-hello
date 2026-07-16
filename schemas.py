from pydantic import BaseModel
from typing import Optional

class BookBase(BaseModel):
    title: str
    author: str
    published_year: int
    genre: Optional[str] = None

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    published_year: Optional[int] = None
    genre: Optional[str] = None

class Book(BookBase):
    id: int

    class Config:
        from_attributes = True  # Pydantic v2 中用來支援 ORM 轉換的設定 (原本的 orm_mode)
