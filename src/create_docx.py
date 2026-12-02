from docx import Document

doc = Document()

rules = [
    "Sick Leave: 10 days.",
    "Casual Leave: 5 days.",
    "Leave Approval: Manager approval is required.",
    "Emergency Leave: Inform the manager immediately.",
    "Maternity Leave: 26 weeks.",
    "POL-101: Employees must submit leave requests at least 3 days in advance, except for emergency leave.",
    "POL-102: Sick leave of more than 2 consecutive days requires a medical certificate.",
    "POL-103: Unused casual leave cannot be carried forward to the next year.",
    "POL-104: Annual leave of up to 10 days can be carried forward with manager approval.",
    "POL-105: Paternity leave is 5 working days and must be taken within 3 months of the birth.",
    "POL-201: Standard working hours are 9:30 AM to 6:30 PM, Monday to Friday.",
    "POL-202: Employees must record attendance daily using the biometric system.",
    "POL-203: Three late arrivals in a month will be counted as one day of casual leave.",
    "POL-204: Work from home requires manager approval at least one day in advance.",
    "POL-205: Employees may work from home a maximum of 2 days per week.",
    "POL-301: Travel expenses must be submitted within 15 days with original bills.",
    "POL-302: Hotel stays during official travel are reimbursed up to 4000 rupees per night.",
    "POL-303: Daily food allowance during travel is 800 rupees.",
    "POL-304: Air travel requires prior approval from the department head.",
    "POL-305: Mobile and internet reimbursement is limited to 1000 rupees per month.",
    "POL-401: New employees have a probation period of 6 months.",
    "POL-402: Performance reviews are conducted twice a year, in April and October.",
    "POL-403: Employees who complete one year of service are eligible for a performance bonus.",
    "POL-404: Notice period for resignation is 60 days for all full-time employees.",
    "POL-405: Exit formalities include returning the laptop, ID card and access cards.",
    "IT-501: Passwords must be changed every 90 days and must be at least 12 characters long.",
    "IT-502: Company laptops must not be used to install unapproved software.",
    "IT-503: Confidential documents must not be shared over personal email accounts.",
    "IT-504: Lost or stolen devices must be reported to the IT team within 24 hours.",
    "SAF-601: Fire drills are conducted every 6 months and attendance is mandatory.",
    "SAF-602: Any workplace injury must be reported to HR on the same day.",
    "SAF-603: Visitors must register at reception and wear a visitor badge at all times.",
    "CON-701: Employees must declare any conflict of interest to their manager in writing.",
    "CON-702: Gifts worth more than 2000 rupees from vendors must be reported to HR.",
    "CON-703: Harassment of any kind is prohibited and must be reported to the HR committee.",
]

for rule in rules:
    doc.add_paragraph(rule)

doc.save(r"C:\Users\Admin\Desktop\AKIL's WorkSpace\multi-format-rag\documents\company_rules.docx")
print("DOCX created with", len(rules), "paragraphs")