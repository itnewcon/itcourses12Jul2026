Double Under
    AI Frameworks
    LangChain
    FastAPI
    Django
    File handling
    Database libraries

Part 1 - Dunder Methods

What are Dunder Methods ?

__init__
__str__
__repr__
__eq__
__it__


They allow your object to behave like built-in Python objects
    Print object nicely
    compare objects
    sort objects


Part 2 - Lifecycle Method - __init__
    What is __init__()
        Automatically runs when object is created

        class Student:

            def __init__(self, name, age):
                self.name = name 
                self.age = age

                print("Student object created")

        s1 = Student("Amit",21)
           


__lt__() → Sorting Objects
    Sorting
    comparisons

    class Student:

        def __init__(self, name, marks):
            self.name = name
            self.marks = marks

        def __lt__(self, other):
            return self.marks < other.marks

        def __str__(self):
            return f"{self.name} - {self.marks}"


    s1 = Student("Yuvan", 90)
    s2 = Student("Rahul", 70)
    s3 = Student("Aman", 80)

    students = [s1,s2,s3]

    students.sort()

    for s in students:
        print(s)



Part 7 - Context Managers
    file handling
    database connections
    APIs
    sockets

    First Understand with
        with open("test.txt") as f:
            data = f.read()

    Why use with ?
        Automatically opens file
        Automatically closes file

    Even if error occurs

    Behind the scenes
        Python uses:
            __enter__()
            __exit__()

Hands-On Example
    class MyContext:
        def __enter__(self):
            print("Entering Context")
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            print("Exiting Context")


    with MyContext():
        print("Inside with block")




    class Database:
        def __enter__(self):
            print("Database Connected")
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            print("Database Closed")


    with Database():
        print("Running Query")