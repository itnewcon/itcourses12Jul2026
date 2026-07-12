Conditional Statements in Python
    Learn how to make decisions in Python programs using Conditional Statements

Learning Objectives
    Understand the importance of decision-making in programming.
    Use if statements to execute code conditionally.
    Use if-else statements to handle two possible outcomes.
    Use if-elif-else statements for multiple conditions.
    Use nested if statements for complex decision-making.
    Build simple applications using conditional statements

if marks are above 90, print Grade A
If age is 18 or above, allow voting
If sufficient balance exists, allow withdrawal


What are Conditional Statements ?
    it allow a program to execute specific blocks of code based on a condition true / false.

    If age is 18 or above, allow voting.

    age = 8
    if age >= 18:
        print("Eligible to Vote")
    else:
        print("Not Eligible Vote")


The if-elif-else Statement:
    Handle multiple conditions

    month = 2

    if month == 1:
        print("Jan")
    elif month == 2:
        print("Feb")
    elif month == 3:    
        print("Mar")

    else:
        print("Wrong Month")


    Grade Classification:
    
    marks= int( input() )
    if marks > 80:
        print("Grade A")

        Grade B

        Grade C

        Fail



4. Nested if Statements
    Learning Goal
        Use one if statement inside another if.

    Syntax
        if condition1:
            if condition2:
                statements
    Example
        age = 22
        has_license = True

        if age >= 18:
            if has_license:
                print("Can drive")

    Output
        Can Drive
    
    Real-Life Example

        ATM Access:
            Card Inserted?
                ↓
            PIN Correct?
                ↓
            Proceed to Transactions

ATM Withdrawal System
    Problem Statement
        A customer wants to withdraw money from an ATM.

    Withdrawal is allowed only if:

        The entered PIN is correct.
        The withdrawal amount is less than or equal to the available balance.

    Write a Python program to simulate this process.

    Assume:
        Correct PIN = 1234
        Available Balance = ₹50,000            

        