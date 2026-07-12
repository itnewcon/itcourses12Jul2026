Dictionaries in Python

Learn how to store, retrieve, and manage data using key=value pairs with Python
dictionaries

Learning Objectives
    Understand what a dictionary is.
    Create and access dictionaries.
    Add, update, and delete dictionary items.
    Use common dictionary methods.
    Understand nested dictionaries.


store emloyee information


    employee1 = {
        "name":"chandrashekhar",
        "id":101,
        "department":"Developer"
    }

What is a Dictionary ?
    a dictionary stores data in key-value
    mutable
    ordered
    keys are unique
    values can be duplicated



employee = {
    "name": "Rahul",
    "age": 25,
    "salary": 50000
}

print(employee)


employee = {
    "name": "Rahul",
    "age": 25,
    "salary": 50000
}

print(employee["name"])
print(employee["salary"])


print(employee.get("age"))


Adding new items
    employee["department"] = "IT"

print(employee)


Removing Items
    employee.pop("salary")


    del employee["age"]

    clear()
    employee.clear()





print( employee.keys() )
print ( employee.values() )
print( employee.items() )

employee.update({"salary":60000})

for k in employee.keys():
    print( k, " -> ", employee[k] )

for k,v in employee.items():
    print(k, " -> ", v)






Nested Dictionaries
    Learning Goal
    Store multiple records inside one dictionary.

    Example
        employees = {

            101: {
                "name": "Rahul",
                "salary": 50000
            },

            102: {
                "name": "Priya",
                "salary": 60000
            }
        }

        print(employees)

    Access Nested Data
        print(employees[101]["name"])

    Output
    Rahul

Hands-On 1: Employee Database
        Problem Statement
            Create an employee database.
            Store details of 3 employees.

        Each employee should have:
            Employee ID
            Name
            Department
            Salary

        Display all employee information.
            Sample Output
                Employee ID: 101
                Name: Rahul
                Department: IT
                Salary: 50000

                Employee ID: 102
                Name: Priya
                Department: HR
                Salary: 60000


    employees = {}

    for i in range(3):

        emp_id = input("Enter Employee ID: ")

        name = input("Enter Name: ")

        department = input("Enter Department: ")

        salary = float(input("Enter Salary: "))

        employees[emp_id] = {
            "name": name,
            "department": department,
            "salary": salary
        }

    print("\nEmployee Database\n")

    for emp_id, details in employees.items():

        print("Employee ID:", emp_id)
        print("Name:", details["name"])
        print("Department:", details["department"])
        print("Salary:", details["salary"])
        print()



Hands-On 2: Contact Book
    Problem Statement
    Create a contact book.

    Allow the user to:
        Add contact
        Search contact
        Display all contacts
        Exit

    Each contact contains:
        Name
        Phone Number

    Solution
        contacts = {}

        while True:

            print("\n1. Add Contact")
            print("2. Search Contact")
            print("3. Display Contacts")
            print("4. Exit")

            choice = int(input("Enter Choice: "))

            if choice == 1:

                name = input("Enter Name: ")

                phone = input("Enter Phone Number: ")

                contacts[name] = phone

            elif choice == 2:

                name = input("Enter Name: ")

                if name in contacts:
                    print("Phone:", contacts[name])
                else:
                    print("Contact Not Found")

            elif choice == 3:

                print("\nContacts")

                for name, phone in contacts.items():
                    print(name, "-", phone)

            elif choice == 4:
                break

            else:
                print("Invalid Choice")


Additional Hands-On 3: Student Result Manager
    Problem Statement
    Store student names and marks.

    Display:
        Student Name
        Marks
        Grade (A, B, C, Fail)

    Solution
        students = {}

        for i in range(3):

            name = input("Enter Student Name: ")
            marks = int(input("Enter Marks: "))

            students[name] = marks

        print("\nResults")

        for name, marks in students.items():

            if marks >= 90:
                grade = "A"
            elif marks >= 75:
                grade = "B"
            elif marks >= 60:
                grade = "C"
            else:
                grade = "Fail"

            print(name, "-", marks, "-", grade)

Additional Hands-On 4: Product Price Lookup
    Problem Statement
        Store product names and prices.
        Allow users to search for a product.

        Solution
            products = {
                "Laptop": 65000,
                "Mouse": 800,
                "Keyboard": 1500,
                "Monitor": 12000
            }

            product = input("Enter Product Name: ")

            if product in products:
                print("Price: ₹", products[product])
            else:
                print("Product Not Found")



