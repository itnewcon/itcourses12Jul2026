Collections
    List - mutable
        [10,20,30,40]

    Tuple - immutable
        (10,20,30,40)
    
    Sets - no duplicates
        {10,20,30,10,40}

        e.g. names = [ "Rahul", "Durgesh", "Rahul", "Rahul" ]
        newnames = set( names )

    Dictionary
        {
            "key":"value",
            "key":10
        }

Learning Goal
    Understand what collections are and why they are used.
    Work with Lists, Tuples, Dictionaries, and Sets.
    Store multiple values efficiently.
    Perform CRUD (Create, Read, Update, Delete) operations on collections.
    Choose the appropriate collection for different scenarios.
    Build real-world Python programs using collections.


You need to store:
    Student names
    Employee details
    Product prices
    Customer orders
    Shopping cart items


    Python provides Collections to solve this problem.
    Collections allow us to store multiple values inside a single variable.

1. List
    What is a List?
    A List is an ordered collection of items.

    Lists are:
        Ordered
        Changeable (Mutable)
        Allow duplicate values

    Syntax
        students = ["Rahul", "Amit", "Priya", "Amit"]
        print(students[2])

        students[0] = "Durgesh"
        print(students[0])

        print(students)

        print(students[-1])   # last
        print(students[-2])   # second last

        students.append("John")  # last
        students.insert(2, "Peter")   # Durgesh, Amit, Peter, Priya, Amit, John

        students.remove("Amit")

        students.pop()  # john remove

        print(len(students))

        Loop Through - Durgesh Peter Priya 
            for x in students:
                print(x)

    Common List Methods
            Method	    Purpose
            append()	Add item
            insert()	Insert item
            remove()	Remove item
            pop()	    Remove last item
            clear()	    Remove all items
            sort()	    Sort list
            reverse()	Reverse list
            count()	    Count occurrences
            index()	    Find index


Tuple

What is Tuple ?
    it is similar to List, but cannot be modified after creation.

    Tuple is:
        Ordered
        immutable
        allows duplicates

    colors = ( "Red", "Blue", "Green")
    print(colors)
    print(colors[0])

    for x in colors:
        print(x)


Dictionary
    What is Dictionaries ?
        it stores data as Key:Value pairs
        Name:Rahul
        Age:22
        City:Mumbai    


    Example:
        student = {
            "Name":"Rahul",
            "Age":22,
            "City":"Mumbai"
        }
        print(student)
        print(student["Name"])
        student["Marks"] = 90
        student["Age"] = 25

        for k in student.keys():
            print(k)

        for v in student.values():
            print(v)

        for k,v in student.items():
            print(k,"->",v)

Dictionary Methods
    Method	    Purpose
    keys()	    Get all keys
    values()	Get all values
    items()	    Key-value pairs            


Set
    What is Set ?
    A set stores unique values

    unordered
    no duplicates
    mutable

    numbers={10,20,30}
    print(numbers)

    numbers={10,20,10,30,10,40,10,50,20,30,60,20}
    print(numbers)    

    numbers.add(30)
    print(numbers)

    numbers.remove(20)
    print(numbers)

    for x in numbers:
        print(x,"->", x*x)

Union
    A = {1,2,3}
    B = {3,4,5}

    print(A|B)

    12345




Intersection
A = {1, 2, 3}
B = {3, 4, 5}

print(A & B)




List vs Tuple vs Dictionary vs Set
Feature	    List	Tuple	Dictionary	Set
Ordered	    Yes	    Yes	    Yes	        No
Mutable	    Yes	    No	    Yes	        Yes
Duplicate 	Yes	    Yes	    KeysNo	    No
Indexing	Yes	    Yes	    By Key	    No
Syntax	    []	    ()	    {}	        {}


Hands-On Project 1 – Student Marks Manager
Problem Statement

Store student marks and calculate average.

students = {
    "Rahul": 85,
    "Amit": 92,
    "Priya": 78
}

print("Student Marks")

for name, marks in students.items():
    print(name, ":", marks)

total = sum(students.values())

average = total / len(students)

print("Average Marks =", average)
Sample Output
Student Marks

Rahul : 85
Amit : 92
Priya : 78

Average Marks = 85.0




Hands-On Project 2 – Shopping Cart
Problem Statement

Store shopping items using a list.

cart = []

cart.append("Laptop")
cart.append("Mouse")
cart.append("Keyboard")

print("Shopping Cart")

for item in cart:
    print(item)

print("Total Items =", len(cart))
Sample Output
Shopping Cart

Laptop
Mouse
Keyboard

Total Items = 3





Hands-On Project 3 – Employee Database
Problem Statement

Store employee information using dictionaries.

employees = {
    101: {
        "name": "Rahul",
        "department": "IT",
        "salary": 50000
    },
    102: {
        "name": "Priya",
        "department": "HR",
        "salary": 45000
    }
}

for emp_id, details in employees.items():
    print("\nEmployee ID:", emp_id)
    print("Name:", details["name"])
    print("Department:", details["department"])
    print("Salary:", details["salary"])
Sample Output
Employee ID: 101
Name: Rahul
Department: IT
Salary: 50000

Employee ID: 102
Name: Priya
Department: HR
Salary: 45000




