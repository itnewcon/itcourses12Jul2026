Python Functions

Learning Goal
    Understand what functions are and why they are used
    Create your own functions
    Pass data to functions using parameters
    Receive values from functions using the return statement
    Understand the difference between parameters and arguments
    Write reusable Python code

What is a Function ?
    A function is reusable block of code that performs a specific task.

    Instead of writing the same code again and again, we create it once and call it
    whenever needed.

    print("Welcome")
    ...
    ...



    def greet():
        print("Welcome")
        ...
        ...

    greet()
    greet()
    greet()

now the code is cleaner and easier to maintain.

Advantages of functions
    Reuse code
    Reduce duplication
    Easy maintenance
    Better readability
    Easier debugging
    Faster development


def function_name():
    statements

def greet():
    print("Hello students")

greet()
greet()



Function with parameters

def greet(name):
    print("Welcome ",name)

greet("John")
greet("Peter")
greet("Alice")



def student(name, age):
    print(name,end=" ")
    print(age)

student("Rahul", 22)



Multiple Parameters
    def employee(name, salary):
        print("Name :", name)
        print("Salary :", salary)

    employee("Amit", 50000)
    employee("Amit", 50000)

    Output
        Name : Amit
        Salary : 50000



Return Statement
    A function can also return a value.
    Syntax
        def function():
            return value

    Example
        def add():
            return 10 + 20

        result = add()
        print(result)

        Output
            30



        def add(x,y):
            return x + y

        result = add(10,20)
        print(f"Addition is {result}")

        Output
           Addition is 30

Returning Variables
    def square(number):
        answer = number * number
        return answer

    result = square(5)
    print(result)

    Output
        25

Returning Multiple Values
    def student():
        name = "Rahul"
        age = 20

        return name, age

    n, a = student()

    print(n)
    print(a)

Output
    Rahul
    20

Function Without Return
    def show():

        print("Python")

    show()

Output
    Python

Function With Return
    def show():
        return "Python"

    text = show()
    print(text)

    Output
        Python


