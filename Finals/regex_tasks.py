import re

data = "ID: 2025-001 | Name: Juan Dela Cruz | Email: juan.cruz@example.com | Age: 20"

# Regex with named groups
pattern = re.compile(
    r"ID:\s*(?P<id>\d{4}-\d{3})\s*\|\s*"
    r"Name:\s*(?P<name>[A-Za-z\s]+)\s*\|\s*"
    r"Email:\s*(?P<email>\S+@\S+\.\S+)\s*\|\s*"
    r"Age:\s*(?P<age>\d+)"
)

match = pattern.search(data)
if match:
    student_id = match.group("id")
    name = match.group("name")
    email = match.group("email")
    age = int(match.group("age"))

    print("Extracted Data:")
    print(student_id, name, email, age)

# Validate email
def is_valid_email(email):
    return re.fullmatch(r"^[\w\.-]+@[\w\.-]+\.\w+$", email) is not None

print("Email valid?", is_valid_email(email))

# Mask email username
masked_email = re.sub(r"^[^@]+", "*****", email)
print("Masked Email:", masked_email)

# Find all words in name
name_words = re.findall(r"\w+", name)
print("Words in Name:", name_words)
