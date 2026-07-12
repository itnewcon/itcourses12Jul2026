Day 5
Topics:
    Lists
    Tuples
    Sets
    Dictionaries
    Collection Operations

Hands-On:
    Student Record Management System
    Employee Database Simulation
    Collection-Based Mini Projects

Python Collections

    Learning Goal
        Store multiple values efficiently
        Work with Lists, Tuples, Sets, and Dictionaries
        Access, update, and manipulate collection data
        Use collections to model real-world business data
        Build simple data management applications
        Understand how collections are used in PySpark transformations

    We learned, Functions, Parameters, Return Values, Modules, Import Statements, Employee Salary Calculator 

Part 1 — What are Collections?
    Collections allow us to store multiple values in a single variable.           

    Without Collection:
        student1 = "Rahul"
        student2 = "Amit"
        student3 = "Neha"
        student4 = "Priya"

    With Collection:
        students = ["Rahul", "Amit", "Neha", "Priya"]

        Easier management
        Better performance
        Cleaner code
        Real-world data modeling

    Types of Collections
        List
        Tuple
        Set
        Dictionary


Part 2 — Lists
    A List stores multiple values in sequence.  
        Characteristics:
            Ordered
            Mutable
            Allows duplicates

    Code:
        students = ["Rahul", "Amit", "Neha"]
        print( students )
        print( students[0] )
        print( students[1] )
        print( students[2] )


Modifying Elements
    students = ["Rahul", "Amit", "Neha"]
    students[1] = "Priya"
    print(students)

    Output

    ['Rahul', 'Priya', 'Neha']

Adding Elements
    students.append("Ravi")

Removing Elements
    students.remove("Priya")    


#Loop
students = ["Rahul", "Amit", "Neha"]
for x in students:
    print(x)



Part 3 — Tuples
    Tuple stores multiple values.
    Ordered
    Faster
    Immutable (cannot change)
    Allows duplicates


    Creating Tuple
        cities = ("Pune", "Mumbai", "Nashik")
        print(cities)


    Access Tuple Elements
        print(cities[0])

    Why Tuples?
        Used when data should not change.

        Examples:
            Employee IDs
            Country Codes
            Configuration Values

Part 4 — Sets
    Set stores unique values.

    Unordered
    No duplicates
    Fast Searching

    skills = { "Python", "SQL", "PySpark", "SQL"}
    print(skills)

    skills.add("Snowflake")

    skills.remove("SQL")

    
Part 5 — Dictionaries
    Dictionary stores data in:

    Key : Value format

    student = {
        "id": 101,
        "name": "Rahul",
        "city": "Pune"
    }

    print(student["name"])

    Add New Value
    student["course"] = "PySpark"
    print(student)

    student["city"] = "Mumbai"
    print(student)


    for x in student.keys():
        print(x)

    
    
    for y in student.values():
        print(y)


    for x,y in student.items():
        print(x + " => " + y)



Part 6 - Collection Operations

    List Length
        students = ["A", "B", "C"]
        print(len(students))

    Check Value Exists
        if "A" in students:
            print("Found")

    Sort List
        numbers = [30,10,20]

        numbers.sort()
        print(numbers)



Hands-On Project 1
    Student Record Management System

    Goal: Manage student information using collections.

    Step 1
        Create: student_management.py

    students = []
    students.append("Rahul")
    students.append("Amit")
    students.append("Neha")

    print("Student Records")
    for s in students:
        print(s)




    students = [
            {
                "id": 101,
                "name": "Rahul",
                "course": "PySpark"
            },

            {
                "id": 102,
                "name": "Amit",
                "course": "SQL"
            }
        ]

        for s in students:
            print(s)


Hands-On Project 2
Employee Database Simulation

Goal:

Store employee information using dictionaries.

Step 1

Create:

employee_database.py

Step 2

Code:

employees = [

{

    "id": 1,

    "name": "Rahul",

    "salary": 50000

},

{

    "id": 2,

    "name": "Amit",

    "salary": 60000

}

]

for employee in employees:

print(employee)
Output

{'id': 1, 'name': 'Rahul', 'salary': 50000}

{'id': 2, 'name': 'Amit', 'salary': 60000}


Mini Project 1

    Find Total Salary

    employees = [

    {"salary":50000},

    {"salary":60000},

    {"salary":70000}

    ]

    total_salary = 0

    for employee in employees:

    total_salary += employee["salary"]

    print(total_salary)

Mini Project 2

    Find Highest Marks

    marks = [80, 95, 88, 75]

    print(max(marks))

Mini Project 3

    Remove Duplicate Technologies

    technologies = {

    "Python",

    "SQL",

    "Python",

    "PySpark"

    }

    print(technologies)

Assignment 1

    Create Product Inventory System

    Store:

    Product ID

    Product Name

    Price

    Quantity

    Using Dictionary

Assignment 2

    Create Customer Database

    Store:

    Customer ID

    Customer Name

    City

    Using List of Dictionaries

Assignment 3

Find:
    Highest Salary
    Lowest Salary
    Average Salary
    Using List


