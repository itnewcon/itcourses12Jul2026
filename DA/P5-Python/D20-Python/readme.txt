Today we start Python — one of the most popular programming languages in Data Analytics 
and AI

Python is easy to read, easy to write, and used in real companies for:
    Data analysis
    Machine Learning
    Automation
    Web Development

Python is supported and maintained by Python Software Foundation

Python foundation - Variables, data types and input/output

Learning Objectives
    Write first python program
    Understand Variables
    Understand Data Types
    Take User Input
    Print Output

What is Python ?
    Python = Programming Language
    Used to talk with computer and solve problem.

    Examples:
        Calculate salary
        Analyze sales data
        Build ML models

Setup:
    Google: Visual Studio Code
    VSCode
        Extension -? python
    Python 
        CMD > python --version

hi.py
    print("Hello Data Analytics")
    name = "Rima"
    age = 30
    salary = 50000
    print(f"My name is {name} and my age is {age}, my salary is {salary} ")

Terminal->New Terminal
> python hi.py


Data Types
    String  - "Hello"
    Integer - 10
    Float   - 3.147
    Boolean - true/false


Example 2 - addition.py
    x = 10
    y = 20
    add = x + y
    print(f"Addition of {x} and {y} is {add}")

    Assignment: + - * /
    
input() → Takes user data
print() → Shows output

    Example 3 - input.py
        x = int( input("Enter number 1:") )
        y = int( input("Enter number 2:") )
        add = x + y
        print(f"Addition of {x} and {y} is {add}")

    Example 4 - Salary Calculator - calculator.py
        name = input("Enter Name: ")
        salary = float( input("Enter Salary: "))

        bonus = salary * 0.10
        total = salary + bonus

        print("Employee:", name)
        print("Total Salary:", total)
