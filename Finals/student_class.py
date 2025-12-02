import re

def is_valid_email(email):
    return re.fullmatch(r"^[\w\.-]+@[\w\.-]+\.\w+$", email) is not None

def is_valid_id(student_id):
    return re.fullmatch(r"\d{4}-\d{3}", student_id) is not None

def is_valid_name(name):
    return re.fullmatch(r"[A-Za-z\s]+", name) is not None

def is_valid_age(age):
    return 0 < age < 120

# Student Class
class Student:
    def __init__(self, student_id, name, email, age):
        if not is_valid_id(student_id):
            raise ValueError(f"Invalid ID: {student_id}")
        if not is_valid_name(name):
            raise ValueError(f"Invalid Name: {name}")
        if not is_valid_email(email):
            raise ValueError(f"Invalid Email: {email}")
        if not is_valid_age(age):
            raise ValueError(f"Invalid Age: {age}")

        self.student_id = student_id
        self.name = name
        self.__email = email
        self.__age = age

    def get_email(self):
        return self.__email

    def set_email(self, email):
        if is_valid_email(email):
            self.__email = email
        else:
            raise ValueError(f"Invalid email format: {email}")

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.__email}")
        print(f"Age: {self.__age}")

# Scholar subclass
class Scholar(Student):
    def __init__(self, student_id, name, email, age, scholarship_type):
        super().__init__(student_id, name, email, age)
        self.scholarship_type = scholarship_type

    def display_scholar_info(self):
        self.display_info()
        print(f"Scholarship: {self.scholarship_type}")
