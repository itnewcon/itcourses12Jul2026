Operators and Conditional Statements

Learning Objectives
    Understand Arithmetic Operators in Python
    Understand Comparison Operators
    Learn how programs make decisions making if, elif, else statements
    Build real-world program
        Even/Odd Checker
        Grade Calculator
        Voting Eligibility Program    

    Understand how Conditional logic is used in real software systems

in the previous session we learned Variables and Data Types
Today we will learn how programs perform calculations and make decisions.

ATM machines decide whether to allow withdrawal
Websites check login credentials
Online exams calculate grades

All these systems work using operators and conditions

Operators help us perform calculations and conditional statements 
help us make decision in programs.

So today we will learn two important things:
    Operators
    Conditional Statements

Part 1 - Arithmetic Operators
    “Arithmetic operators are used to perform mathematical calculations.”


    Operator	Meaning	        Example
    +	        Addition	    10 + 5
    -	        Subtraction	    10 - 5
    *	        Multiplication	10 * 5
    /	        Division	    10 / 5
    %	        Modulus (remainder)	10 % 3

    Example:
        x = 10
        y = 5

        print(x + y)
        print(x - y)
        print(x * y)
        print(x / y)
        print(x % y)


    # Checking even or odd numbers
        x = 6

        if x % 2 == 0:
            print("EVEN")
        else:
            print("ODD")

    Output:
        PS C:\vat\SW\CO\DS-GenAI-Dhruv\Notes\D3\code> python even.py 
        ODD
        PS C:\vat\SW\CO\DS-GenAI-Dhruv\Notes\D3\code> python even.py
        EVEN    


Part 2 - Comparison Operators

    “Comparison operators compare two values and return True or False.”

    Example:
        x and y
        Smaller: x < y     True -> X is Smaller     False -> Y is smaller
        Greater: x > y     True -> X is Greater     False -> Y is Greater
        Equal:   x == y    True -> X and Y Equal    False -> X and Y Not Equal

        Operator	Meaning
        ==	        Equal
        !=	        Not Equal
        >	        Greater than
        <	        Less than
        >=	        Greater than or equal
        <=	        Less than or equal

        # Find Greater >
        x = 100
        y = 200

        if x > y:
            print("X is Greater")
        else:
            print("Y is Greater")


    Example:
        a = 10
        b = 5

        print(a > b)
        print(a < b)
        print(a == b)
        print(a != b)

    Note: These operators are mainly used in decision making


Part 3 - Conditional Statements (if, elif, else)

    Programs often need to take decisions.

    For example:

        If marks are greater than 40 → Pass
        Otherwise → Fail

        This logic is implemented using if statements

    if condition:
        statement        

    Example:

    age = 18
    if age >= 18:
        print("You can vote")

    
    if-else example:

        age = 16

        if age >= 18:
            print("Eligible to vote")
        else:
            print("Not eligible to vote")
        

    if–elif–else Example
        marks = 75

        if marks >= 90:
            print("Grade A")

        elif marks >= 60:
            print("Grade B")

        elif marks >= 40:
            print("Grade C")

        else:
            print("Fail")        

        This structure allows programs to check multiple conditions


P1 - Even/Odd Checker
    num = int( input("Enter a number: "))

    if num % 2 == 0:
        print("Number is Even")
    else:
        print("Number is Odd")    

P2 - Grade Calculator

    marks = int(input("Enter your marks: "))

    if marks >= 90:
        print("Grade A")
    elif marks >= 70:
        print("Grade B")
    elif marks >= 50:
        print("Grade C")
    else:
        print("Fail")

P3 - Voting Eligibility
    age = int(input("Enter your age: "))

    if age >= 18:
        print("You are eligible to vote")
    else:
        print("You are not eligible to vote")        

Conditional logic is used everywhere:
    • Login systems
    • ATM withdrawals
    • Online exam grading
    • E-commerce discounts        

Assignment
    Create a Python program that simulates an ATM.

    Ask user for PIN
    If PIN is correct:
    Correct Pin 1234
        Show options:

        1. Check Balance
        2. Withdraw Money
        3. Exit

    If PIN is wrong:

    Print "Invalid PIN"

    Example logic:

    pin = int(input("Enter PIN: "))

    if pin == 1234:
        print("Welcome to ATM")
    else:
        print("Invalid PIN")

    should expand this program.    