# Student Report Card Manager

## Overview
This is a console-based Python application built using Object-Oriented Programming (OOP) concepts.  
The project allows users to manage student grade records, including adding students, entering subject-wise marks, calculating averages, assigning grades, and saving or loading data from a file (`grades.json`).

---

## Features
- Add new student records with multiple subjects and marks  
- Update subject scores for existing students  
- View individual student reports (average score and grade)  
- Delete student records  
- Save and load data using a JSON file for persistence  

---

## Technologies Used
- Python 3  
- JSON module (for file handling)  
- Visual Studio Code (IDE)

---

## Project Structure
Student-Report-Card-Manager/
│
├── grades.json # Data file (auto-generated after saving)
├── main.py # Main Python program
└── README.md # Project documentation


---

## How to Run
1. Open the project in Visual Studio Code (or any Python IDE).  
2. Run the Python file:
   ```bash
   python main.py


Follow the on-screen menu options to add, update, or view student records.

Grading System

Average Marks	Grade
60 and above	A
40 to 59	    B
Below 40	    F

Example Workflow

Choose "Add Student" and enter name and subject marks.
Choose "View Student Report" to see the average and grade.
Choose "Save and Exit" to store all data in grades.json.

Future Improvements

Include overall class average reports.
Add GUI support for a better user interface.

Author

Created by Vedhavathi Kosuri
Developed and tested using Visual Studio Code on Windows.