import sqlite3
from werkzeug.security import generate_password_hash
from getpass import getpass

connection = sqlite3.connect("students.db")

connection.execute("""
CREATE TABLE IF NOT EXISTS admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
)
""")

username = input("Enter admin username: ").strip()
password = getpass("Create admin password: ")
confirm = getpass("Confirm admin password: ")

if not username or len(password) < 8:
    print("Username required and password must be at least 8 characters.")
elif password != confirm:
    print("Passwords do not match.")
else:
    try:
        connection.execute(
            "INSERT INTO admins (username, password_hash) VALUES (?, ?)",
            (username, generate_password_hash(password))
        )
        connection.commit()
        print("Admin account created successfully!")
    except sqlite3.IntegrityError:
        print("This admin username already exists.")

connection.close()
