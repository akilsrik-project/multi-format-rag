import io
from pathlib import Path

import fitz
import pytesseract
from docx import Document
from openpyxl import load_workbook
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def load_docx(path):
    doc = Document(path)
    items = []
    number = 0

    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            number += 1
            items.append({
                "text": paragraph.text,
                "source": Path(path).name,
                "page_or_section": f"paragraph {number}",
            })

    return items


def load_pdf(path):
    doc = fitz.open(path)
    items = []

    for page_number, page in enumerate(doc, start=1):
        text = page.get_text().strip()
        section = f"page {page_number}"

        # OCR fallback: normal reading found no text (scanned page)
        if not text:
            pix = page.get_pixmap(dpi=200)
            image = Image.open(io.BytesIO(pix.tobytes("png")))
            text = pytesseract.image_to_string(image).strip()
            section = f"page {page_number} (OCR)"

        if text:
            items.append({
                "text": text,
                "source": Path(path).name,
                "page_or_section": section,
            })

    doc.close()
    return items


def load_xlsx(path):
    workbook = load_workbook(path, data_only=True)
    items = []

    for sheet in workbook.worksheets:
        rows = list(sheet.iter_rows(values_only=True))
        if not rows:
            continue

        headers = [str(h) for h in rows[0]]

        for row_number, row in enumerate(rows[1:], start=2):
            parts = []
            for header, value in zip(headers, row):
                if value is not None:
                    parts.append(f"{header}: {value}")

            if parts:
                items.append({
                    "text": ", ".join(parts),
                    "source": Path(path).name,
                    "page_or_section": f"sheet {sheet.title}, row {row_number}",
                })

    return items


def load_document(path):
    extension = Path(path).suffix.lower()

    if extension == ".docx":
        return load_docx(path)

    if extension == ".pdf":
        return load_pdf(path)

    if extension == ".xlsx":
        return load_xlsx(path)

    raise ValueError(f"File type not supported yet: {extension}")


if __name__ == "__main__":
    documents_folder = Path(__file__).parent.parent / "documents"

    files = [
        "company_rules.docx",
        "leave_policy.pdf",
        "employee_policy.pdf",
        "employee_data.xlsx",
    ]

    for file_name in files:
        items = load_document(documents_folder / file_name)
        print("----", file_name, "->", len(items), "items")
        if items:
            print(items[0])