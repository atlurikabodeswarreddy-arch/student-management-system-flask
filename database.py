import sqlite3


def create_table():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY,
        full_name TEXT NOT NULL,
        age INTEGER,
        gender TEXT,
        email TEXT NOT NULL,
        phone TEXT,
        course TEXT,
        department TEXT,
        year_of_study INTEGER
    )
    """)

    connection.commit()
    connection.close()


def add_student(student):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO students (
        student_id,
        full_name,
        age,
        gender,
        email,
        phone,
        course,
        department,
        year_of_study
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        student.student_id,
        student.full_name,
        student.age,
        student.gender,
        student.email,
        student.phone,
        student.course,
        student.department,
        student.year_of_study
    ))

    connection.commit()
    connection.close()


def get_all_students():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    connection.close()

    return students


def get_student_by_id(student_id):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    connection.close()

    return student


def update_student(student):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    print("Updating Student:")
    print("ID:", student.student_id)
    print("Name:", student.full_name)
    print("Phone:", student.phone)
    print("Email:", student.email)

    cursor.execute("""
    UPDATE students
    SET
        full_name = ?,
        age = ?,
        gender = ?,
        email = ?,
        phone = ?,
        course = ?,
        department = ?,
        year_of_study = ?
    WHERE student_id = ?
    """, (
        student.full_name,
        student.age,
        student.gender,
        student.email,
        student.phone,
        student.course,
        student.department,
        student.year_of_study,
        student.student_id
    ))

    connection.commit()

    print("Rows Updated:", cursor.rowcount)

    connection.close()


def delete_student(student_id):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE student_id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()


def search_students(keyword):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM students
        WHERE
            CAST(student_id AS TEXT) LIKE ?
            OR full_name LIKE ?
    """, (
        "%" + keyword + "%",
        "%" + keyword + "%"
    ))

    students = cursor.fetchall()

    connection.close()

    return students