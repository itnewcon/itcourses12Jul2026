Conditional Statements (If-Else)

So far, we've learned:
    Variables
    Data Types
    Operators

if it rains, take an umbrella
if marks are above 40, pass
if password correct, login

Python uses if-else statements to make these decisions.


Learning Objectives
    By the end of this session, you will be able to:
        Use if statements
        Work with if-else
        Use multiple conditions with elif
        Write real-world decision-making programs


What is If Statement?
    An if statement executes code only when a condition is True.

    if condition:
        statements
    
    age = 20
    if age >= 18:
        print("You are eligible to vote")

    Python checks the condition.
    If it is True, code executes.
    If False, Python skips it.


    Hands-On 1: Positive Number Check


If-Else Statement

    When one condition is True, one block runs.
    Otherwise, another block runs.

    if condition:
        statements
    else:
        statements

    
    Hands-On 1- Even or Odd
        num % 2 == 0

    Hands-On 2: Voting Eligibility


Elif Statement

    Used when multiple conditions exist.

    if condition1:
        statement 1
    elif condition2:
        statement 2
    elif condition3:
        statement 3
    else:
        statements

    Example: Grade Calculator

    Python checks conditions from top to bottom.
    The first matching condition executes.

    Hands-On 3: Largest of Two Numbers
    Hands-On 4: Login Validation
        username = input("Enter username: ")
        password = input("Enter password: ")


Nested If
    An if inside another if.

    age = int(input("Enter age: "))
    citizen = input("Are you a citizen? (yes/no): ")

    if age >= 18:
        if citizen == "yes":
            print("Eligible to vote")
        else:
            print("Citizenship Required")
    else:
        print("Underage")
    
Exercise 1

Check whether a number is positive, negative, or zero.    

Exercise 2

Check whether a year is a leap year.