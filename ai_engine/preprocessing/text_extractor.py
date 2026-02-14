import os
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
from docx import Document


def extract_text(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    try:
        # TXT
        if ext == ".txt":
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()

        # PDF
        elif ext == ".pdf":
            text = ""
            with fitz.open(file_path) as pdf:
                for page in pdf:
                    text += page.get_text()
            return text

        # IMAGE (OCR)
        elif ext in [".png", ".jpg", ".jpeg"]:
            image = Image.open(file_path)
            return pytesseract.image_to_string(image)

        # DOCX
        elif ext == ".docx":
            doc = Document(file_path)
            return "\n".join([p.text for p in doc.paragraphs])

        else:
            print(f"Unsupported file type: {ext}")
            return ""

    except Exception as e:
        print(f"Error extracting text from {file_path}: {e}")
        return ""
