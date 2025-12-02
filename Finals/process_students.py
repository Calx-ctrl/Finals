import re
from student_class import Student, Scholar, is_valid_email, is_valid_id, is_valid_name, is_valid_age

pattern = re.compile(
    r"ID:\s*(?P<id>\d{4}-\d{3})\s*\|\s*"
    r"Name:\s*(?P<name>[A-Za-z\s]+)\s*\|\s*"
    r"Email:\s*(?P<email>\S+@\S+\.\S+)\s*\|\s*"
    r"Age:\s*(?P<age>\d+)"
)

students_raw = [
    "ID: 2025-001 | Name: Juan Dela Cruz | Email: juan.cruz@example.com | Age: 20",
    "ID: 2025-002 | Name: Maria Santos | Email: maria.santos@school.edu | Age: 21",
    "ID: 2025-003 | Name: Pedro Reyes123 | Email: pedro.reyes@domain.com | Age: 19",  # Invalid name
    "ID: 202X-004 | Name: Ana Lopez | Email: ana.lopez@school | Age: 22",  # Invalid ID & email
    "ID: 2025-005 | Name: Carlos Rivera | Email: carlos.rivera@school.edu | Age: -5"  # Invalid age
]

student_records = []

for raw in students_raw:
    try:
        m = pattern.search(raw)
        if not m:
            raise ValueError(f"Data format incorrect: {raw}")

        sid = m.group("id")
        n = m.group("name")
        e = m.group("email")
        a = int(m.group("age"))

        if sid == "2025-002":
            student = Scholar(sid, n, e, a, "Academic")
        else:
            student = Student(sid, n, e, a)

        student_records.append(student)

    except ValueError as ve:
        print(f"Error processing entry:\n{raw}\n{ve}\n")
    except Exception as ex:
        print(f"Unexpected error:\n{raw}\n{ex}\n")

# Display all valid student records
print("\n--- Valid Student Records ---\n")
for student in student_records:
    if isinstance(student, Scholar):
        student.display_scholar_info()
    else:
        student.display_info()
    print("-------------------------")
