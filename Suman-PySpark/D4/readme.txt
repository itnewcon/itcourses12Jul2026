Functions, Parameters, Return Values, Modules and Import Statement

Learning Goal:
    Create reusable functions
    Pass data using Parameters
    Return results from functions
    Organize code into modules
    Import modules into other programs
    Build maintainable applications
    Understand concepts heavily used in PySpark Projects

Why Functions?
    calculate salary for 100 employees.
    we would write the same code repeatedly
        Problems:
            Duplicate code
            Difficult maintenance
            More bugs
            Poor readability            
        Functions solve these problems.

What is a Function?
    A function is a reusable block of code that performs a specific task
    Input -> Function -> Output

    def function_name():
        statements



    def welcome():
        print("Welcome to PySpark Training")
        print("Bye from welcome function")
        
    welcome()



    Example 1
        def greet():
            print("Hello Students")
        
        greet()

    Example 2
        def display_course()
            print("Course: PySpark")
        
        display_course()

    

Part 2 - Parameters
    allow function to receive data

def add(x, y):
    print("Addition is ", (x+y) )

add(10,20)



Example:
def student(name, city):
    print(name)
    print(city)

student("Rahul", "Pune")


Example: 
def employee(emp_name, department):
    print("Employee:", emp_name)
    print("Department:", department)

employee("Amit", "IT")



Part 3 - Return Value

def add():
    return 10 + 20

result = add()
print(result)


Example :

    def add(a, b):
        return a + b

    result = add(10, 20)
    print(result)



Example:
arith.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def division(a, b):
    return a/b
    
print( add(5,2) )
print( sub(10,2) )
print( multiply(10, 5) )
