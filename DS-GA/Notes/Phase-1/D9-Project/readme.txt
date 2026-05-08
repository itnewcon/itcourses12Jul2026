Student Management System (CLI Based)

Learning Objectives
    Build a complete CLI-based project

    Apply concepts learned so far:
        variables
        conditions
        loops
        functions
        data structures
        file handling
    
    Understsand real-world project flow
    create menu-driven application

So far, we have learned many concepts in Python:
    • Variables
    • Data Types
    • Loops
    • Functions
    • Data Structures
    • File Handling
    • OOP Basics

How do we use all these concepts together in a real project?
So today, we will build a complete project.

Student Management System
    This is similar to systems used in:
        • Schools
        • Colleges        

    This project will help you understand:
        How to design logic
        how to structure code
        how to build real applications

Project Overview
    1. Add Student
    2. View Students
    3. Search Student
    4. Delete Student
    5. Exit


    All using a simple command-line interface (CLI)



Open VSCode

Step 1 - Create Project File
    student_management.py

Step 2 – Create Data Storage
    students = []
    We will store student data inside a list.


Step 3 - Add Student Function
    def add_student():
        name = input("Enter Name:")
        roll = input("Enter Roll Number:")
        marks = input("Enter Marks:")

        std = {
            "name": name,
            "roll":roll,
            "marks":marks
        }

        students.append(std)

        print("Student added succesfully")

    
Step 4 - View Students
    def view_students():
        if len(students) == 0:
            print("No students found")
        else:
            for s in students:
                print(s)
            
Step 5 - Search Student
    def search_student():
        roll = input("Enter Roll Number to search:")

        for s in students:
            if s["roll"] == roll:
                print("Student Found",s)
                return
        print("Student not found")


Step 6 - Delete Student
    def delete_student():
        roll = input("Enter Roll Number to delete: ")

        for s in students:
            if s["roll"] == roll:
                students.remove(s)
                print("Student Deleted")
                return
        print("Student not Found")

Step 7 – Menu System (Main Loop)
    while True:
        print("\n --- Student Management System ---")
        print("1: Add student")
        print("2: View Students")
        print("3: Search Student")
        print("4: Delete Student")
        print("5: Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program")
            break

Run The Program:
    python student_management.py

This project uses:
    List → to store data
    Dictionary → to store student details    
    Functions → for modular code
    Loops → to keep program running
    Conditions → for decision making

This is exactly how real systems are built


Assignment:
    Improve the Project with Validation
    1. Name should not be empty
        if name == "":
            print("Name cannot be empty")
    2. Marks should be numeric
    3. Roll number should be unique
    4. Save data to file
    5. Load data from file
    6. Add Update student option
    
Today we built our first real project.
We combined everything we learned so far.


