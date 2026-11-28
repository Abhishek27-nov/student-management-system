import json
import os

try:
    if os.path.exists("students.json"):
        with open("students.json", "r") as file:
            students = json.load(file)

            if not isinstance(students, list):
                raise ValueError("Invalid student data format!")
    else:
        students = []

except (json.JSONDecodeError, ValueError) as error:
    print("Error loading student records:", error)
    print("Please check your students.json file.")
    exit()


def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
print("================================")
print("   STUDENT MANAGEMENT SYSTEM")
print("================================")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        student_id = input("Enter Student ID: ")

        duplicate = False

        for student in students:
            if student["id"] == student_id:
                duplicate = True
                break

        if duplicate:
            print("Student ID already exists!")
        else:
            while True:
                name = input("Enter Student Name: ").strip()
                if name:
                    break
                print("Name cannot be empty!")
            while True:
                age = input("Enter Age: ")

                if age.isdigit() and 1 <= int(age) <= 100:
                    break
                else:
                    print("Invalid age! Enter a number between 1 and 100.")
            while True:
                course = input("Enter Course: ").strip()
                if course:
                    break
                print("Course cannot be empty!")

            student = {
                "id": student_id,
                "name": name,
                "age": age,
                "course": course
            }

            students.append(student)
            save_students()
            print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No student records found!")
        else:
            print("\n" + "=" * 65)
            print("{:<12} {:<20} {:<10} {:<15}".format(
                "ID", "NAME", "AGE", "COURSE"
            ))
            print("=" * 65)

            for student in students:
                print("{:<12} {:<20} {:<10} {:<15}".format(
                    student["id"],
                    student["name"],
                    student["age"],
                    student["course"]
                ))

            print("=" * 65)
            print("Total Students:", len(students))
    elif choice == "3":
        search_id = input("Enter Student ID to search: ")

        found = False

        for student in students:
            if student["id"] == search_id:
                print("\nStudent Found!")
                print("=" * 65)
                print("{:<12} {:<20} {:<10} {:<15}".format(
                    "ID", "NAME", "AGE", "COURSE"
                ))
                print("=" * 65)

                print("{:<12} {:<20} {:<10} {:<15}".format(
                    student["id"],
                    student["name"],
                    student["age"],
                    student["course"]
                ))

                print("=" * 65)
                found = True
                break

        if not found:
            print("Student not found!")
    elif choice == "4":
        update_id = input("Enter Student ID to update: ")
    
        found = False
    
        for student in students:
            if student["id"] == update_id:
                print("Current Name:", student["name"])
                print("Current Age:", student["age"])
                print("Current Course:", student["course"])
    
                while True:
                    new_name = input("Enter New Name: ").strip()
                    if new_name:
                        student["name"] = new_name
                        break
                    print("Name cannot be empty!")

                while True:
                    new_age = input("Enter New Age: ")
                    if new_age.isdigit() and 1 <= int(new_age) <= 100:
                        student["age"] = new_age
                        break
                    print("Invalid age! Enter a number between 1 and 100.")

                while True:
                    new_course = input("Enter New Course: ").strip()
                    if new_course:
                        student["course"] = new_course
                        break
                    print("Course cannot be empty!")

                save_students()
                print("Student updated successfully!")
                found = True
                break
    
        if not found:
            print("Student not found!")

    elif choice == "5":
        delete_id = input("Enter Student ID to delete: ")

        found = False

        for student in students:
            if student["id"] == delete_id:
                confirm = input("Are you sure you want to delete this student? (yes/no): ").strip().lower()

                if confirm == "yes":
                    students.remove(student)
                    save_students()
                    print("Student deleted successfully!")
                else:
                    print("Deletion cancelled!")

                found = True
                break

        if not found:
            print("Student not found!")

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice!")
