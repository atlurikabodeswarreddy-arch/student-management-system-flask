class Student:
    def __init__(self, student_id, full_name, age, gender, email, phone, course, department, year_of_study):
        self.student_id = student_id
        self.full_name = full_name
        self.age = age
        self.gender = gender
        self.email = email
        self.phone = phone
        self.course = course
        self.department = department
        self.year_of_study = year_of_study
        
    def display_details(self):
        print(f"Student ID: {self.student_id}")
        print(f"Full Name: {self.full_name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender}")
        print(f"Email: {self.email}")
        print(f"phone: {self.phone}")
        print(f"Course: {self.course}")
        print(f"Department: {self.department}")
        print(f"Year of Study: {self.year_of_study}")
        