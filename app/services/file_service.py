import os
import uuid
from fastapi import UploadFile
from app.utils.config import UPLOAD_DIR

ALLOWED_EXTENSIONS = {".pdf", ".png", ".jpg", ".jpeg"}


def save_file(file: UploadFile) -> tuple[str, str]:
    ext = os.path.splitext(file.filename)[1].lower()

    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("Unsupported file type")

    document_id = str(uuid.uuid4())
    filename = f"{document_id}{ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    return document_id, file_path
