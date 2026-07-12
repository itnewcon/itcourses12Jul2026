Functions


Understand what Functions are and why they are important
Create user-defined Functions
Pass parameters to Functions
Return values from Functions
Differentiate between built-in and user-defined Functions
Build reusable real-world applications using functions


write the logic once and call it many times.

What is a Function?

    A function is a named block of code that performs a specific task.

    Instead of writing the same code multiple times, we create a function once and call it whenever needed.



Types of Functions
    1. Built-in Functions
        Python provides many built-in functions.

        print("Hello")

        len("Python")

        sum([10, 20, 30])

        max([50, 80, 90])


    User-defined Functions
        Functions created by programmers.

        def greet():
            print("Welcome to Python")

        greet()
        greet()
        greet()


        def welcome():
            print("Welcome to Python Full Stack")

        welcome()


Function with Parameters
    Pass information to a function.


    def greet(name):
        print("Welcome", name)

    greet("Rahul")
    greet("Priya")









Function with Return Value
    Learning Goal
    Return a result from a function.
        Syntax
            def function_name():
                return value
        Example
            def add(a, b):
                return a + b

            result = add(10, 20)

            print(result)

        Output
        30

Another Example
    def square(number):
        return number * number

    answer = square(5)
    print(f"Square of 5 is {answer}")

    Output
    25





Hands-On 1: Calculator Functions
    Problem Statement
    Create a calculator using functions.

    The program should:
        Accept two numbers from the user.
    
    Create separate functions for:
        Addition
        Subtraction
        Multiplication
        Division
    Display the result of each operation.
    
    Sample Input
        Enter First Number: 20
        Enter Second Number: 10
    Expected Output
        Addition: 30
        Subtraction: 10
        Multiplication: 200
        Division: 2.0
    
    Solution
        def add(a, b):
            return a + b

        def subtract(a, b):
            return a - b

        def multiply(a, b):
            return a * b

        def divide(a, b):
            return a / b

        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))

        print("Addition:", add(num1, num2))
        print("Subtraction:", subtract(num1, num2))
        print("Multiplication:", multiply(num1, num2))

        if num2 != 0:
            print("Division:", divide(num1, num2))
        else:
            print("Division by zero is not allowed.")



Tax Calculator
    Problem Statement
    A    company calculates income tax using the following rules:

    Annual Salary	        Tax Rate
    Up to ₹5,00,000	        0%
    ₹5,00,001 – ₹10,00,000	10%
    Above ₹10,00,000	    20%

    Write a function that:
        Accepts annual salary.
        Returns the tax amount.
        Displays the calculated tax.

    Sample Input
        Enter Annual Salary: 800000
    Expected Output
        Tax Amount: ₹80000.0

Solution
    def calculate_tax(salary):

        if salary <= 500000:
            return 0

        elif salary <= 1000000:
            return salary * 0.10

        else:
            return salary * 0.20

    salary = float(input("Enter Annual Salary: "))

    tax = calculate_tax(salary)

    print("Tax Amount: ₹", tax)

Area Calculator
    Problem Statement
    Create functions to calculate:
        Area of a rectangle
        Area of a square
        Area of a circle

    def rectangle_area(length, width):
        return length * width

    def square_area(side):
        return side * side

    def circle_area(radius):
        return 3.14 * radius * radius

    print("Rectangle:", rectangle_area(10, 5))
    print("Square:", square_area(4))
    print("Circle:", circle_area(7))

Student Grade Calculator
    Problem Statement
    Create a function that accepts marks and returns the grade.

    Solution
        def calculate_grade(marks):

            if marks >= 90:
                return "A"

            elif marks >= 75:
                return "B"

            elif marks >= 60:
                return "C"

            elif marks >= 35:
                return "D"

            return "Fail"

        marks = int(input("Enter Marks: "))

        print("Grade:", calculate_grade(marks))




Mini Challenges
    Challenge 1
    Create a function to find the largest of three numbers.

    Challenge 2
    Create a function that reverses a string.

    Challenge 3
    Create a function to count vowels in a string.

    Challenge 4
    Create a function that checks whether a year is a leap year.

    Challenge 5
    Create a function that returns the factorial of a number.




