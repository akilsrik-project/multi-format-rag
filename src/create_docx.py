from docx import Document

doc = Document()

doc.add_paragraph("Sick Leave: 10 days.")
doc.add_paragraph("Casual Leave: 5 days.")
doc.add_paragraph("Leave Approval: Manager approval is required.")
doc.add_paragraph("Emergency Leave: Inform the manager immediately.")
doc.add_paragraph("Maternity Leave: 26 weeks.")

doc.save(r"C:\Users\Admin\Desktop\AKIL's WorkSpace\multi-format-rag\documents\company_rules.docx")
print("DOCX created")