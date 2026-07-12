Dictionaries in Python
    So far we learned,
        Lists,
        Tuples,
        Sets

    Dictionaries are used everywhere:
        APIs
        JSON data
        Databases
        Real-world applications        

Learning Objectives
    Understand dictionaries
    Work with key-value pairs
    Add, update, and remove values
    Loop through dictionaries
    Build a student data storage program

What is a Dictionary?
    A Dictionary stores data in:
        Key : Value format
        Just like a real dictionary:
            Word → Meaning

        Python dictionary:
            Key → Value

        student = {
            "name": "Rahul",
            "age": 22,
            "course": "Python"
        }


    Example 1: Create Dictionary
        student = {
            "name": "Rahul",
            "age": 22,
            "course": "Python"
        }

        print(student)

    Key-value pairs
    Mutable
    Fast lookup
    Keys must be unique

4. Access Dictionary Values
    student = {
        "name": "Rahul",
        "age": 22
    }

    print(student["name"])
    print(student["age"])


    print(student.get("city"))



Add New Values
    student = {
        "name": "Rahul"
    }

    student["age"] = 22

    print(student)


Update Values
    student["age"] = 25

    print(student)

Remove Values
    pop()
        student.pop("age")

        print(student)

    del
        del student["name"]

        print(student)

    student = {
    "name": "Rahul",
    "age": 22
}

    for key in student:
        print(key)

    for key in student:
        print(student[key])

    Loop through values
        for value in student.values():
            print(value)

        for k in student.keys():
            print(k)            

        for k,v in student.items():
            print(k,":",v)              

Hands-On 1: Employee Data
    employee = {
        "id": 101,
        "name": "John",
        "salary": 50000
    }

    print(employee)

    print("Employee Name:", employee["name"])            


Useful Dictionary Functions
    len()
        print(len(employee))   

    keys()
        print(employee.keys())

    values()
        print(employee.values())

    items()
        print(employee.items())




    student = {}

    student["name"] = input("Enter student name: ")
    student["age"] = int(input("Enter age: "))
    student["course"] = input("Enter course: ")

    print("\nStudent Details")

    for key, value in student.items():
        print(key, ":", value)


Task 1
Create dictionary for a car.
car = {
    "brand": "Toyota",
    "model": "Camry",
    "year": 2024
}

print(car)

Task 2
Update one value.
Task 3
Remove one key.
Task 4
Print all keys and values.
