# Code sql
from typing import List,Optional
from fastapi import HTTPException, UploadFile
from app.config.database import get_connection
from app.utils.file_handler import save_upload_file, delete_upload_file
import psycopg2

# 1, Lấy tất cả danh sách
def get_all_books():
    con = get_connection() 
    if con is None:
        raise HTTPException(status_code=500, detail="Database connection error")
    try:
        query = """SELECT b.*, a.name AS author_name, c.name AS category_name
                    FROM books b
                    JOIN authors a ON a.id = b.author_id
                    JOIN categories c ON c.id = b.category_id
                    ORDER BY b.id DESC"""
        with con.cursor() as cursor:
            cursor.execute(query)
            return cursor.fetchall()
    finally:
        con.close()
# 2, Lấy sách theo id
def get_book_by_id(book_id: int):
    con = get_connection()
    if con is None:
        raise HTTPException(status_code=500, detail="Database connection error")
    try:
        query = """SELECT b.*, a.name AS author_name, c.name AS category_name
                    FROM books b
                    JOIN authors a ON a.id = b.author_id
                    JOIN categories c ON c.id = b.category_id
                    WHERE b.id = %s"""
        with con.cursor() as cursor:
            cursor.execute(query, (book_id,))
            book = cursor.fetchone()
            if book is None:
                raise HTTPException(status_code=404, detail="Book not found")
            return book
    finally:
        con.close()
#  3, Cập nhật Sách
def update_book(
    book_id: int,
    title: str,
    price: float,
    author_id: int,
    category_id: int,
    cover_image: Optional[UploadFile],
):
    # validate input data
    if not title:
        raise HTTPException(status_code=400, detail="Tiêu đề băt buộc phải có")
    if price < 0:
        raise HTTPException(status_code=400, detail="Tiền phải là số dương")
    #  Upload ảnh
    old_image_url = get_book_by_id(book_id)["cover_image"]
    new_image_url = old_image_url
    uploaded_image = False
    if cover_image and cover_image.filename:
        new_image_url = save_upload_file(cover_image, sub_folder="books")
        uploaded_image = True
    # Kết nối database
    con = get_connection()
    if not con:
        if uploaded_image:
            delete_upload_file(old_image_url)  # Xóa ảnh nếu có lỗi kết nối DB
        raise HTTPException(status_code=500, detail="Database connection error")
    try:
        with con.cursor() as cursor:
            cursor.execute(
                """UPDATE books SET title=%s, price=%s, author_id=%s, category_id=%s, cover_image=%s 
                WHERE id=%s RETURNING id""",
                (title, price, author_id, category_id, new_image_url, book_id)
            )
            con.commit()
        return get_book_by_id(book_id)
    except psycopg2.errors.ForeignKeyViolation:
        con.rollback()
        delete_upload_file(new_image_url)  # Xóa ảnh nếu có lỗi khóa ngoại
        raise HTTPException(status_code=400, detail="Author or Category not found")
    except Exception as e:
        con.rollback()
        delete_upload_file(new_image_url)  # Xóa ảnh nếu có lỗi khác
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        con.close()
def create_book(
    title: str,
    price: float,
    author_id: int,
    category_id: int,
    cover_image: Optional[UploadFile],
):
    # validate input data
    if not title:
        raise HTTPException(status_code=400, detail="Tiêu đề băt buộc phải có")
    if price < 0:
        raise HTTPException(status_code=400, detail="Tiền phải là số dương")
    #  Upload ảnh
    image_url = (
        save_upload_file(cover_image, sub_folder="books")
        if cover_image  and cover_image.filename
        else None
    )
    # Kết nối database
    con = get_connection()
    if not con:
        delete_upload_file(image_url)  # Xóa ảnh nếu có lỗi kết nối DB
        raise HTTPException(status_code=500, detail="Database connection error")
    try:
        with con.cursor() as cursor:
            cursor.execute(
                """INSERT INTO books (title, price, author_id, category_id, cover_image)
                VALUES (%s, %s, %s, %s, %s) RETURNING id""",
                (title, price, author_id, category_id, image_url),  
            )
            new_book_id = cursor.fetchone()["id"]
            con.commit()
        return get_book_by_id(new_book_id)
    except psycopg2.errors.ForeignKeyViolation:
        con.rollback()
        delete_upload_file(image_url)  # Xóa ảnh nếu có lỗi khóa ngoại
        raise HTTPException(status_code=400, detail="Author or Category not found")
    except Exception as e:
        con.rollback()
        delete_upload_file(image_url)  # Xóa ảnh nếu có lỗi khác
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        con.close()