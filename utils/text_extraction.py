import os
from PyPDF2 import PdfReader
import docx
from .text_cleaner import clean_text

def extract_text_from_pdf(path):
    text_pages = []
    reader = PdfReader(path)

    for page in reader.pages:
        try:
            page_text = page.extract_text() or ""
            text_pages.append(page_text.strip())
        except Exception:
            continue  # Skip corrupted pages

    # Preserve structure using page breaks
    text = "\n\n".join(text_pages)
    return clean_text(text)


def extract_text_from_docx(path):
    document = docx.Document(path)
    text = "\n".join(p.text.strip() for p in document.paragraphs)
    return clean_text(text)


def extract_text_from_txt(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except UnicodeDecodeError:
        with open(path, "r", encoding="cp1252", errors="ignore") as f:
            text = f.read()

    return clean_text(text)


def load_document(path):
    ext = os.path.splitext(path)[1].lower()

    if ext == ".pdf":
        text = extract_text_from_pdf(path)
    elif ext == ".docx":
        text = extract_text_from_docx(path)
    elif ext == ".txt":
        text = extract_text_from_txt(path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

    return {"path": path, "text": text}
