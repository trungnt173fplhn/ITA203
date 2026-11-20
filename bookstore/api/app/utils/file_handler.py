import os
import uuid
import shutil
from fastapi import UploadFile, HTTPException

# Thư mục gốc chứa ảnh tải lên (nằm cùng cấp với thư mục app)
UPLOAD_ROOT = "uploads"
# Các đuôi file ảnh được phép tải lên
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}


def save_upload_file(upload_file: UploadFile, sub_folder: str = "books") -> str:
    # Lấy phần mở rộng của file (ví dụ: .jpg, .png) và chuyển về chữ thường
    ext = os.path.splitext(upload_file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Định dạng ảnh không hợp lệ!")

    # Tạo thư mục lưu ảnh nếu chưa tồn tại (ví dụ: uploads/books)
    folder_path = os.path.join(UPLOAD_ROOT, sub_folder)
    os.makedirs(folder_path, exist_ok=True)

    # Đặt tên file ngẫu nhiên bằng UUID để tránh bị trùng tên ghi đè ảnh cũ
    unique_filename = f"{uuid.uuid4().hex}{ext}"
    file_path = os.path.join(folder_path, unique_filename)

    # Ghi nội dung file từ request xuống ổ cứng
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)

    # Trả về đường dẫn dạng URL (dùng dấu /) để lưu vào cột cover_image trong DB
    return f"/{UPLOAD_ROOT}/{sub_folder}/{unique_filename}"


def delete_upload_file(file_url: str | None) -> None:
    # Nếu sách không có ảnh thì bỏ qua
    if not file_url:
        return
    # Bỏ dấu "/" ở đầu để chuyển từ URL "/uploads/books/a.jpg" thành đường dẫn máy "uploads/books/a.jpg"
    relative_path = file_url.lstrip("/")
    # Kiểm tra file có tồn tại trên ổ cứng không rồi mới xóa
    if os.path.exists(relative_path):
        os.remove(relative_path)