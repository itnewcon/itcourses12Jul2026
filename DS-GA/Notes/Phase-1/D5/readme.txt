Data Structures in Python

Learning Objectives
    Understand what data structures are in Python
    Learn the four major Python data structures:
        List
        Tuple
        Set
        Dictionary

    Perform basic list operations
    Build a Student Database using Dictionary
    Understand how data structures are used in real-world applications


    In the previous classes we learned:

    • Variables
    • Data types
    • Operators
    • Conditional statements
    • Loops

    These are the building blocks of programming.
    But in real-world applications, we often need to store large collections of data.


    A college may need to store:
        • Thousands of student names
        • Marks
        • Roll numbers
        • Email IDs

    If we store each value separately, the program becomes difficult to manage.
    That is why programming languages provide something called Data Structures.
    Data structures allow us to store multiple values in a single variable.


What are Data Structures?
    DS are special data types that store collections of data.

    Student - id, email, marks, mobile


    Python provides four important data structures: List, Tuple, Set, Dictionary

    Let us understand them one by one.
    
    1. List:
        List is used to store multiple values in a single variable.

        Lists are ordered and mutable.

        Mutable means we can change the values.

        # Index starts from 0 in Python
        #            0      1       2        3
        students = ["John", "Alex", "Peter", "Priya"]
        print(students)

        # Accessing List Elements
        print(students[0])
        print(students[1])

        # Adding Elements
        students.append("Riya")
        print(students)

        # Removing elements
        students.remove("Alex")


    2 . Tuple
        A Tuple is similar to a list but immutable
        Tuples are commonly used when data should not change, such as coordinates or configuration values.

        immutable means values cannot be changed

        students = ("John", "Alex", "Peter", "Priya")
        print(students)        


    3. Set
       A set is collection unique value
       Duplicate values are automatically removed

       numbers = {1,2,3,4,4,5}
       print(numbers)

       Output:
        {1,2,3,4,5}      

        Sets are useful for:
            • Removing duplicates


    4. Dictionary:
        A Dictionary stores data in key-value pairs

    student1={
        "name":"sandeep",
        "age":20,
        "course": "Data Science"
    }

    print(student1["name"])
    print(student1["age"])

    student2={
        "name":"Riya",
        "age":22,
        "course": "Data Engineering"
    }
        print(student2["name"])
    print(student2["age"])



Practical 1 – List Operations

Create file:

    list_demo.py

Code:

    students = ["Rahul", "Amit", "Sneha"]

    print("Original List:", students)

    students.append("Riya")
    print("After Adding:", students)

    students.remove("Amit")
    print("After Removing:", students)

    print("First Student:", students[0])

Run:

python list_demo.py


Student Database Using Dictionary

Create file:

student_db.py

Code:

student = {}

name = input("Enter student name: ")
age = input("Enter student age: ")
course = input("Enter course: ")

student["name"] = name
student["age"] = age
student["course"] = course

print("Student Information")
print(student)

Example output:

Enter student name: Rahul
Enter student age: 21
Enter course: Data Science

Student Information
{'name': 'Rahul', 'age': '21', 'course': 'Data Science'}



Assignment - Mini Contact Book
    Create a Contact Book Program using Python dictionary.
    Program features:
        1 Ask user to enter:
            Name
            Phone Number
            Email
        2 Store the data in a dictionary.
            Example structure:
            contacts = {
            "Rahul": "9876543210",
            "Amit": "9876541230"
            }
        3 Allow user to:
            • Add contact
            • View contacts
            • Search contact
    Example output:
        1. Add Contact
        2. View Contacts
        3. Search Contact