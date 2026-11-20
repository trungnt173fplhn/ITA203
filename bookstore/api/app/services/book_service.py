# Code sql
from typing import Optional
from fastapi import HTTPException
from app.config.database import get_connection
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