from database import create_table, delete_student, get_all_students

create_table()

delete_student(104)

students = get_all_students()

print(students)