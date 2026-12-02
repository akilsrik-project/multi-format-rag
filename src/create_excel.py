import random
from openpyxl import Workbook

random.seed(1)

wb = Workbook()

ws1 = wb.active
ws1.title = "Employees"
ws1.append(["Employee_ID", "Name", "Department", "Leave_Balance", "Salary"])
ws1.append(["HR-204", "Arun", "HR", 12, 52000])
ws1.append(["IT-101", "Priya", "IT", 8, 68000])
ws1.append(["FN-302", "Kumar", "Finance", 15, 61000])

names = [
    "Ravi", "Meena", "Suresh", "Divya", "Karthik", "Anitha", "Vijay", "Lakshmi",
    "Ganesh", "Deepa", "Manoj", "Revathi", "Sathish", "Kavya", "Naveen", "Pooja",
    "Rahul", "Sneha", "Hari", "Nithya", "Prakash", "Swathi", "Mohan", "Geetha",
    "Bala", "Janani", "Dinesh", "Shalini", "Venkat", "Bhavani", "Ajay", "Keerthi",
    "Siva", "Harini", "Gopal", "Mythili", "Raja", "Sudha", "Arjun", "Indira",
    "Murali", "Preethi", "Senthil", "Roja", "Kiran", "Vasanth", "Latha", "Selvam",
    "Uma", "Babu",
]
departments = {"HR": "HR", "IT": "IT", "Finance": "FN", "Sales": "SL", "Operations": "OP"}

for i, name in enumerate(names):
    dept = list(departments)[i % len(departments)]
    emp_id = f"{departments[dept]}-{400 + i}"
    ws1.append([emp_id, name, dept, random.randint(0, 20), random.randint(30, 90) * 1000])

ws2 = wb.create_sheet("Departments")
ws2.append(["Department_ID", "Department", "Manager"])
ws2.append(["D01", "HR", "Ravi"])
ws2.append(["D02", "IT", "Priya"])
ws2.append(["D03", "Finance", "Kumar"])
ws2.append(["D04", "Sales", "Meena"])
ws2.append(["D05", "Operations", "Suresh"])

wb.save("documents/employee_data.xlsx")
print("Excel created:", ws1.max_row - 1, "employees")