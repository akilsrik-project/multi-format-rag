import pytesseract
import fitz
from PIL import Image
import io

# Tesseract location
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

# PDF file name
# pdf_path = "documents/employee_policy.pdf"

pdf_path = "documents/leave_policy.pdf"


doc = fitz.open(pdf_path)

for page_number, page in enumerate(doc):
    text = page.get_text().strip()

    # OCR fallback if normal extraction returns no text
    if not text:
        print(f"Using OCR on page {page_number + 1}")

        pix = page.get_pixmap(dpi=200)
        image = Image.open(
            io.BytesIO(pix.tobytes("png"))
        )

        text = pytesseract.image_to_string(image)

    print(f"\nPage {page_number + 1}:")
    print(text)

doc.close()