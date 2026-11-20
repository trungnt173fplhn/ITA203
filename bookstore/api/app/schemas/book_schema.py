from datetime import datetime
from pydantic import BaseModel
from typing import Optional
class BookBase(BaseModel):
    id: int
    title: str
    price: float
    cover_image: Optional[str] = None
    author_id: int
    category_id: int
    category_name: Optional[str] = None
    author_name: Optional[str] = None
    created_at: Optional[datetime] = None
