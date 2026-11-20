from typing import List
from fastapi import APIRouter
from app.services import book_service
from app.schemas.book_schema import BookBase
# Gom nhóm các router liên quan đến sách
router = APIRouter(prefix="/api/books", tags=["Books"])
@router.get("/", response_model=List[BookBase])
def get_books():
    return book_service.get_all_books()
    