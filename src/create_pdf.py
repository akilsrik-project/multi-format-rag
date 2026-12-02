from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from xml.sax.saxutils import escape

# Find project and documents folders
project_folder = Path(__file__).resolve().parent.parent
documents_folder = project_folder / "documents"

def create_pdf(txt_name, pdf_name):

    txt_path = documents_folder / txt_name
    pdf_path = documents_folder / pdf_name

    # Read text file
    with open(txt_path, "r", encoding="utf-8") as file:
        content = file.readlines()

    styles = getSampleStyleSheet()
    story = []

    for index, line in enumerate(content):
        line = line.strip()

        if not line:
            story.append(Spacer(1, 10))
        elif index == 0:
            story.append(Paragraph(escape(line), styles["Title"]))
        else:
            story.append(Paragraph(escape(line), styles["Normal"]))
            story.append(Spacer(1, 8))

    # Create PDF
    pdf = SimpleDocTemplate(str(pdf_path), pagesize=A4)
    pdf.build(story)

    print(f"Created successfully: {pdf_name}")


# Create both PDFs
create_pdf("employee_policy.txt", "employee_policy.pdf")
create_pdf("leave_policy.txt", "leave_policy.pdf")

print("Both PDF files created successfully!")