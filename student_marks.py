"""
STUDENT MARKS MANAGEMENT SYSTEM
Beginner-level Python capstone project

Core concepts: Lists, Dictionaries, Functions
Additional features: JSON file handling, validation, CSV export
Run: python student_marks.py
"""

import json
import csv
import os

DATA_FILE = "students.json"


def load_students():
    """Load student records from JSON. Return an empty list if no file exists."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read saved data. Starting with an empty list.")
        return []


def save_students(students):
    """Save the list of student dictionaries to JSON."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4, ensure_ascii=False)


def calculate_percentage(marks):
    return round(sum(marks) / len(marks), 2)


def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    elif percentage >= 33:
        return "E"
    return "F"


def get_marks():
    """Read five subject marks and validate each value."""
    subjects = ["English", "Mathematics", "Science", "Computer", "Social Science"]
    marks = []
    for subject in subjects:
        while True:
            try:
                value = float(input(f"Enter marks in {subject} (0-100): "))
                if 0 <= value <= 100:
                    marks.append(value)
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")
    return subjects, marks


def add_student(students):
    print("\n--- Add Student ---")
    roll_no = input("Enter roll number: ").strip()
    if not roll_no:
        print("Roll number cannot be empty.")
        return
    if any(s["roll_no"].lower() == roll_no.lower() for s in students):
        print("A student with this roll number already exists.")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    subjects, marks = get_marks()
    percentage = calculate_percentage(marks)
    student = {
        "roll_no": roll_no,
        "name": name,
        "subjects": subjects,
        "marks": marks,
        "total": round(sum(marks), 2),
        "percentage": percentage,
        "grade": calculate_grade(percentage),
        "result": "Pass" if all(mark >= 33 for mark in marks) else "Fail"
    }
    students.append(student)
    save_students(students)
    print(f"Record added successfully. Grade: {student['grade']}")


def display_student(student):
    print("\n" + "-" * 54)
    print(f"Roll Number : {student['roll_no']}")
    print(f"Name        : {student['name']}")
    for subject, mark in zip(student["subjects"], student["marks"]):
        print(f"{subject:<14}: {mark:>6.2f}/100")
    print(f"Total       : {student['total']:.2f}/500")
    print(f"Percentage  : {student['percentage']:.2f}%")
    print(f"Grade       : {student['grade']}")
    print(f"Result      : {student['result']}")
    print("-" * 54)


def view_all_students(students):
    print("\n--- All Student Records ---")
    if not students:
        print("No student records found.")
        return
    for student in students:
        display_student(student)


def search_student(students):
    roll_no = input("Enter roll number to search: ").strip()
    for student in students:
        if student["roll_no"].lower() == roll_no.lower():
            display_student(student)
            return
    print("Student not found.")


def update_student(students):
    roll_no = input("Enter roll number to update: ").strip()
    for student in students:
        if student["roll_no"].lower() == roll_no.lower():
            print(f"Updating marks for {student['name']}.")
            subjects, marks = get_marks()
            percentage = calculate_percentage(marks)
            student.update({
                "subjects": subjects,
                "marks": marks,
                "total": round(sum(marks), 2),
                "percentage": percentage,
                "grade": calculate_grade(percentage),
                "result": "Pass" if all(mark >= 33 for mark in marks) else "Fail"
            })
            save_students(students)
            print("Student record updated successfully.")
            return
    print("Student not found.")


def delete_student(students):
    roll_no = input("Enter roll number to delete: ").strip()
    for index, student in enumerate(students):
        if student["roll_no"].lower() == roll_no.lower():
            confirm = input(f"Delete {student['name']}? (y/n): ").strip().lower()
            if confirm == "y":
                students.pop(index)
                save_students(students)
                print("Record deleted.")
            else:
                print("Deletion cancelled.")
            return
    print("Student not found.")


def show_class_summary(students):
    print("\n--- Class Performance Summary ---")
    if not students:
        print("No data available.")
        return
    percentages = [s["percentage"] for s in students]
    topper = max(students, key=lambda s: s["percentage"])
    passed = sum(1 for s in students if s["result"] == "Pass")
    print(f"Total students : {len(students)}")
    print(f"Class average  : {sum(percentages) / len(percentages):.2f}%")
    print(f"Highest score  : {topper['name']} ({topper['percentage']:.2f}%)")
    print(f"Passed         : {passed}")
    print(f"Failed         : {len(students) - passed}")
    print(f"Pass percentage: {(passed / len(students)) * 100:.2f}%")


def export_to_csv(students):
    if not students:
        print("No records to export.")
        return
    filename = "student_marks_report.csv"
    headers = ["Roll Number", "Name", "English", "Mathematics", "Science",
               "Computer", "Social Science", "Total", "Percentage", "Grade", "Result"]
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        for s in students:
            writer.writerow([s["roll_no"], s["name"], *s["marks"], s["total"],
                             s["percentage"], s["grade"], s["result"]])
    print(f"CSV report exported as {filename}")


def show_menu():
    print("""
========== STUDENT MARKS MANAGEMENT SYSTEM ==========
1. Add student record
2. View all student records
3. Search student by roll number
4. Update student marks
5. Delete student record
6. View class performance summary
7. Export records to CSV
8. Exit
=====================================================
""")


def main():
    students = load_students()
    print("Welcome to the Student Marks Management System!")
    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            show_class_summary(students)
        elif choice == "7":
            export_to_csv(students)
        elif choice == "8":
            save_students(students)
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
