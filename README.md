# Student Management System

A web-based Student Management System built with Python Flask and SQLite.

## Features

- Admin login and logout
- Password hashing
- Protected dashboard
- Add, view, edit and delete student records
- Search student records
- Dashboard statistics
- Export student records to CSV
- SQLite database
- Responsive dark-themed interface

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- Werkzeug

## Installation

1. Clone the repository:

   git clone YOUR_REPOSITORY_URL

2. Open the project folder:

   cd student-management-system

3. Create a virtual environment:

   python3 -m venv venv

4. Activate it:

   source venv/bin/activate

5. Install dependencies:

   pip install -r requirements.txt

6. Create an admin account:

   python setup_admin.py

7. Start the application:

   python app.py

8. Open http://127.0.0.1:5000 in your browser.

## Database

Student records and administrator credentials are stored locally in SQLite. Private database and secret-key files are excluded from Git.

## Author

Abhishek Choudhary

## Project Status

Core CRUD operations, authentication, database integration, CSV export and dashboard implemented.
## Screenshots

### Login Page
![Login Page](screenshots/login.jpg)

### Dashboard
![Dashboard](screenshots/dashboard.jpg)

### Student Profile
![Student Profile](screenshots/student-profile.jpg)
