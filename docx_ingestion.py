from docx import Document

docx_path = r"C:\Users\Admin\Desktop\AKIL's WorkSpace\multi-format-rag\documents\company_rules.docx"

doc = Document(docx_path)

text = []

for paragraph in doc.paragraphs:
    if paragraph.text.strip():
        text.append(paragraph.text)

print("DOCX TEXT:")
print("\n".join(text))