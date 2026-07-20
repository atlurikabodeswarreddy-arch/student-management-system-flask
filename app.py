from flask import Flask, render_template, request, redirect, url_for
from database import (
    get_all_students,
    get_student_by_id,
    add_student,
    update_student,
    delete_student,
    search_students
)
from student import Student

app = Flask(__name__)


# Home Page
@app.route("/")
def home():
    students = get_all_students()
    return render_template("index.html", students=students)


# Search Student
@app.route("/search")
def search():
    keyword = request.args.get("keyword", "")

    if keyword:
        students = search_students(keyword)
    else:
        students = get_all_students()

    return render_template("index.html", students=students)


# Add Student
@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        student = Student(
            int(request.form["student_id"]),
            request.form["full_name"],
            int(request.form["age"]),
            request.form["gender"],
            request.form["email"],
            request.form["phone"],
            request.form["course"],
            request.form["department"],
            int(request.form["year_of_study"])
        )

        add_student(student)
        return redirect(url_for("home"))

    return render_template("add_student.html")


# Edit Student
@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit(student_id):

    student = get_student_by_id(student_id)

    if request.method == "POST":

        updated_student = Student(
            student_id,
            request.form["full_name"],
            int(request.form["age"]),
            request.form["gender"],
            request.form["email"],
            request.form["phone"],
            request.form["course"],
            request.form["department"],
            int(request.form["year_of_study"])
        )

        update_student(updated_student)

        return redirect(url_for("home"))

    return render_template("edit_student.html", student=student)


# Delete Student
@app.route("/delete/<int:student_id>")
def delete(student_id):
    delete_student(student_id)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)