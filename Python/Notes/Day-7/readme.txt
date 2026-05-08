we will learn how to write clean, reusable, and organized code.

The concept is called Functions

Think of functions as:
    Write once, use many times

Learning Objectives:
    Understand what a function is
    Create your own functions
    Use parameters
    Return values from functions
    Write reusable code

What is a Function ?
    A function is a block of code that performs a specific task

Why Use Functions?
    Avoid code repetition
    Make code clean
    Easy debug
    Reusable

4. Creating a Function
    def function_name():
        statements
    
    def welcome():
        print("Hello, welcome to Python!")


    Calling Function:
        welcome()

    def ? define function
    welcome ? name of the function
    () ? parmaters

Hands-on 1: Simple Function
    def say_hello():
        print("Hello Students!")

    say_hello()    



Functions with Parameters

    def function_name(parameter):
        statements

    Example:

    def welcome(name):
        print("Welcome,",name)

    welcome("Yuvan")
    welcome("Nidhi")


Hands-On : perform addition

    def add(a, b):
        print("Sum:", a + b)

    add(10, 5)


Functions with Return values
    Functions can also send data back using return

    def function_name():
        return value

    
    Example:
        def add(a, b):
            return a+b;

        result = add(4,3)
        print("Result:",result)
    

Hands-On:
    def square(num):
        return num * num

    ans = square(4)
    print(ans)

Function with Multiple operations:
    def calculator(a, b):
        print("Add:", a + b)
        print("Sub:", a - b)
        print("Mul:", a * b)

    calculator(10, 5)


Example:
def greet(name):
    print("Welcome", name)

greet("Rahul")
greet("Anita")
greet("John")