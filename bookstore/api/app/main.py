from fastapi import FastAPI
# from app.config.database import get_connection
from app.routers import book_router
app = FastAPI()
app.include_router(book_router.router)
# @app.get("/test-connection")
# def test_connection():
#     db = get_connection()
#     if db:
#         db.close()  # Close the connection after testing
#         return {"message": "Database connection successful"}
#     else:
#         return {"message": "Failed to connect to the database"}