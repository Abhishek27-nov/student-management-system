import sqlite3
import json
import os

DB_FILE = "students.db"
JSON_FILE = "students.json"

if not os.path.exists(JSON_FILE):
    print("students.json not found!")
    raise SystemExit

with open(JSON_FILE, "r") as file:
    students = json.load(file)

connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL
)
""")

for student in students:
    cursor.execute("""
    INSERT OR IGNORE INTO students (id, name, age, course)
    VALUES (?, ?, ?, ?)
    """, (
        student["id"],
        student["name"],
        int(student["age"]),
        student["course"]
    ))

connection.commit()

cursor.execute("SELECT COUNT(*) FROM students")
count = cursor.fetchone()[0]

connection.close()

print("Migration completed!")
print("Total students in SQLite:", count)
