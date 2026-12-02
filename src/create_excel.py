from openpyxl import Workbook

# Create workbook
wb = Workbook()

# First sheet
ws1 = wb.active
ws1.title = "Employees"

ws1.append(["Employee_ID", "Name", "Department"])
ws1.append(["HR-204", "Arun", "HR"])
ws1.append(["IT-101", "Priya", "IT"])
ws1.append(["FN-302", "Kumar", "Finance"])

# Second sheet
ws2 = wb.create_sheet("Departments")

ws2.append(["Department_ID", "Department", "Manager"])
ws2.append(["D01", "HR", "Ravi"])
ws2.append(["D02", "IT", "Priya"])
ws2.append(["D03", "Finance", "Kumar"])

# Save Excel file
wb.save("documents/employee_data.xlsx")

print("Excel file created successfully!")