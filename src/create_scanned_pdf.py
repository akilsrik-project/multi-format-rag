import fitz

source_path = r"C:\Users\Admin\Desktop\AKIL's WorkSpace\multi-format-rag\documents\employee_policy.pdf"
output_path = r"C:\Users\Admin\Desktop\AKIL's WorkSpace\multi-format-rag\documents\scanned_policy.pdf"

source = fitz.open(source_path)
scanned = fitz.open()

for page in source:
    pix = page.get_pixmap(dpi=200)
    new_page = scanned.new_page(width=page.rect.width, height=page.rect.height)
    new_page.insert_image(new_page.rect, stream=pix.tobytes("png"))

scanned.save(output_path)
print("Scanned PDF created")