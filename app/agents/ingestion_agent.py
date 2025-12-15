import os
import pdfplumber
import pytesseract
from PIL import Image


class IngestionAgent:

    def extract_text(self, file_path: str) -> str:
        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".pdf":
            return self._extract_from_pdf(file_path)

        if ext in [".png", ".jpg", ".jpeg"]:
            return self._extract_from_image(file_path)

        raise ValueError("Unsupported file type for ingestion")

    def _extract_from_pdf(self, file_path: str) -> str:
        text = ""

        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        return self._clean_text(text)

    def _extract_from_image(self, file_path: str) -> str:
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)
        return self._clean_text(text)

    def _clean_text(self, text: str) -> str:
        return " ".join(text.split())
