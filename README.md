# Student Marks Management System

A beginner-friendly Python capstone project based on the first project in the supplied list.

## Concepts
- Lists: store multiple student records and subject marks.
- Dictionaries: store each student's details.
- Functions: divide the program into reusable tasks.
- File handling: save and reload records using JSON.
- CSV: export a spreadsheet-friendly report.
- Validation: prevent duplicate roll numbers and invalid marks.

## Requirements
- Python 3.8 or later
- No third-party packages required

## Run
Open a terminal in this folder and execute:

```bash
python student_marks.py
```

The program creates `students.json` automatically when records are saved.
Choose menu option 7 to export `student_marks_report.csv`.

## Grading rule used
A+: 90-100 | A: 80-89.99 | B: 70-79.99 | C: 60-69.99 |
D: 50-59.99 | E: 33-49.99 | F: below 33

A student passes only if every subject mark is at least 33.
These are project-defined rules and can be changed by the instructor.
