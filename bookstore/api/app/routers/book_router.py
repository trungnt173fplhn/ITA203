from typing import List, Optional
from fastapi import APIRouter, UploadFile, Form, File,status
from app.services import book_service
from app.schemas.book_schema import BookBase

# Gom nhóm các router liên quan đến sách
router = APIRouter(prefix="/api/books", tags=["Books"])
@router.get("/", response_model=List[BookBase])
def get_books():
    return book_service.get_all_books()
@router.get("/{book_id}", response_model=BookBase)
def get_book(book_id: int):
    return book_service.get_book_by_id(book_id)
@router.post("/", response_model=BookBase, status_code= status.HTTP_201_CREATED)
def create_book(
    title: str = Form(...),
    price: float = Form(0.0),
    author_id: int = Form(...),
    category_id: int = Form(...),
    cover_image: UploadFile = File(None)
):
    return book_service.create_book(title, price, author_id, category_id, cover_image)
@router.put("/{book_id}", response_model=BookBase, status_code= status.HTTP_201_CREATED)
def update_book(
    book_id: int,
    title: str = Form(...),
    price: float = Form(0.0),
    author_id: int = Form(...),
    category_id: int = Form(...),
    cover_image: UploadFile = File(None)
):
    return book_service.update_book(book_id, title, price, author_id, category_id, cover_image)