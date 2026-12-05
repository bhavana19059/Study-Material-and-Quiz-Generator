
from pypdf import PdfReader
from docx import Document
from pptx import Presentation


def extract_pdf(file):
    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def extract_docx(file):
    document = Document(file)
    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_pptx(file):
    presentation = Presentation(file)
    text = ""

    for slide in presentation.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                text += shape.text + "\n"

    return text


def extract_txt(file):
    return file.getvalue().decode("utf-8", errors="replace")


def process_document(file):
    extension = file.name.split(".")[-1].lower()

    if extension == "pdf":
        return extract_pdf(file)
    elif extension == "docx":
        return extract_docx(file)
    elif extension == "pptx":
        return extract_pptx(file)
    elif extension == "txt":
        return extract_txt(file)
    else:
        return ""


def split_text(text, chunk_size=1000, overlap=200):
    if not text or not text.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks
