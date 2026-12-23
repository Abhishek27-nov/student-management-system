from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, make_response, session
)
from werkzeug.security import check_password_hash
from functools import wraps
import sqlite3
import csv
import io
import os
import secrets

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "students.db")
KEY_FILE = os.path.join(BASE_DIR, "secret_key.txt")

if not os.path.exists(KEY_FILE):
    with open(KEY_FILE, "w") as key_file:
        key_file.write(secrets.token_hex(32))

with open(KEY_FILE, "r") as key_file:
    app.secret_key = key_file.read().strip()

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


def get_db():
    connection = sqlite3.connect(DB_FILE)
    connection.row_factory = sqlite3.Row
    return connection


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "admin_id" not in session:
            return redirect(url_for("login"))
        return function(*args, **kwargs)
    return wrapper


def load_students():
    connection = get_db()
    students = connection.execute(
        "SELECT * FROM students ORDER BY id"
    ).fetchall()
    connection.close()
    return [dict(student) for student in students]


@app.route("/login", methods=["GET", "POST"])
def login():
    if "admin_id" in session:
        return redirect(url_for("index"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        connection = get_db()
        admin = connection.execute(
            "SELECT * FROM admins WHERE username = ?",
            (username,)
        ).fetchone()
        connection.close()

        if admin and check_password_hash(
            admin["password_hash"], password
        ):
            session.clear()
            session["admin_id"] = admin["id"]
            session["admin_username"] = admin["username"]
            return redirect(url_for("index"))

        flash("Invalid username or password.")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have logged out successfully.")
    return redirect(url_for("login"))


@app.route("/")
@login_required
def index():
    students = load_students()
    return render_template("index.html", students=students)

@app.route("/student/<student_id>")
@login_required
def student_details(student_id):
    connection = get_db()

    student = connection.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    connection.close()

    if student is None:
        flash("Student not found!")
        return redirect(url_for("index"))

    return render_template(
        "student_details.html",
        student=student
    )
@app.route("/add", methods=["POST"])
@login_required
def add_student():
    student_id = request.form.get("id", "").strip()
    name = request.form.get("name", "").strip()
    age = request.form.get("age", "").strip()
    course = request.form.get("course", "").strip()

    if not all([student_id, name, age, course]):
        flash("Please fill in all fields.")
    elif not age.isdigit() or not 1 <= int(age) <= 100:
        flash("Enter a valid age between 1 and 100.")
    else:
        connection = get_db()
        try:
            connection.execute(
                """INSERT INTO students (id, name, age, course)
                   VALUES (?, ?, ?, ?)""",
                (student_id, name, int(age), course)
            )
            connection.commit()
            flash("Student added successfully!")
        except sqlite3.IntegrityError:
            flash("Student ID already exists!")
        finally:
            connection.close()

    return redirect(url_for("index"))


@app.route("/edit/<student_id>", methods=["POST"])
@login_required
def edit_student(student_id):
    name = request.form.get("name", "").strip()
    age = request.form.get("age", "").strip()
    course = request.form.get("course", "").strip()

    if not all([name, age, course]):
        flash("Please fill in all fields.")
    elif not age.isdigit() or not 1 <= int(age) <= 100:
        flash("Enter a valid age between 1 and 100.")
    else:
        connection = get_db()
        cursor = connection.execute(
            """UPDATE students
               SET name=?, age=?, course=?
               WHERE id=?""",
            (name, int(age), course, student_id)
        )
        connection.commit()

        if cursor.rowcount == 0:
            flash("Student not found!")
        else:
            flash("Student updated successfully!")

        connection.close()

    return redirect(url_for("index"))


@app.route("/delete/<student_id>", methods=["POST"])
@login_required
def delete_student(student_id):
    connection = get_db()
    cursor = connection.execute(
        "DELETE FROM students WHERE id=?",
        (student_id,)
    )
    connection.commit()

    if cursor.rowcount == 0:
        flash("Student not found!")
    else:
        flash("Student deleted successfully!")

    connection.close()
    return redirect(url_for("index"))


@app.route("/export")
@login_required
def export_students():
    students = load_students()
    output = io.StringIO()
    output.write("\ufeff")

    writer = csv.writer(output)
    writer.writerow(["Student ID", "Name", "Age", "Course"])

    for student in students:
        writer.writerow([
            student["id"],
            student["name"],
            student["age"],
            student["course"]
        ])

    response = make_response(output.getvalue())
    response.headers["Content-Disposition"] = (
        "attachment; filename=students.csv"
    )
    response.headers["Content-Type"] = "text/csv; charset=utf-8"
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
