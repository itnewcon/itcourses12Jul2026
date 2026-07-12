Python Control Statements

Learning Goal
    Make decisions using if statements
    Execute code conditionally
    Use loops to repeat tasks
    Work with nested loops
    Control loop execution using break and continue
    Build logical programs
    Develop problem-solving skills required for PySpark transformations 
    and ETL development

Yesterday we learned:
    Variables
    Data Types
    Operators
    Input and Output
    Type Casting

Part 1 - What are control statements ?
    Control Statements determine:
        Which code executes
        How many times code executes
        When execution should stop

    This decision-making is done using control statements.

Part 2 - if Statement
    Used when we want to execute code only if a condition is true.

    Syntax:
        if condition:
            statement    

    Example 1

        age = 20

        if age >= 18:
            print("Eligible for Voting")

        Output:
            Eligible for Voting


    Example 2:
        marks = 35




age = int( input("Enter age please: ") )
if age >= 18:
    print("Eligible for Voting")

Run:
    python if_demo.py



if-else statement
    Used when one action should happen if condition is true and another action if false.

    Syntax:

        if condition:
            statements
        else:
            statements


    marks = int(    input("Enter Marks: ")  )

    if marks >= 40:
        print("Pass")
    else:
        print("Fail")            



Part 4 — if elif else
    Used when multiple conditions exist.

    if condition1:
        statement
    elif condition2:
        statement
    elif condition3:
        statement    
    else:
        statement


    marks = int(input("Enter Marks: "))

    if marks >= 90:
        print("Grade A")

    elif marks >= 75:
        print("Grade B")

Part 5 - Nested If
    Nested means one if inside another if

    age = int( input("Enter Age:") )
    citizen = input("Are you Citizen? (yes/no): ")

    if age >= 18:
        if citizen == "yes":
            print("Eligible to Vote")

        else:
            print("Citizen Required")

    else:
        print("Age Not Eligible")




    Bank Loan Approval
        Conditions:
            Age > 21
            AND
            Salary > 30000


Part 6 - Loops
    Loops execute code repeatedly

    Print numbers 1 to 5

    for x in [1,2,3,4,5]:
        print(x)



Part 7 - While Loops

    x = 1
    while x < 6:
          print(x,endl=" ")
          x = x + 1
    
    1 2 3 4 5


Part 9 - Nested Loops
    for x in range(1,4):   
        for y in range(1,4):
            print("*", end=" ")

        print()


    * * *
    * * *
    * * *

for row in range(1,6):
    for col in range(1,row+1):
        print("*", end=" ")

    print()    


Part 10 - break Statement
    break immediately stops the loop

    for x in range(1,10):
        if x == 5:
            break
        print(x)
    
Part 11 - continue Statement
    continue skips current iteration
    for x in range(1,11):
        if x == 5:
            continue
        
        print(x)

    1234678910

Mini Assignments
    Assignment 1
    Check Even or Odd Number

    Assignment 2
    Print Numbers 1 to 100

    Assignment 3
    Print Even Numbers 1 to 50

    Assignment 4
    Print Multiplication Tables 1 to 10    