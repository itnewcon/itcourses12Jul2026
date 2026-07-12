Exception Handling
    Learn how to handle runtime errors gracefully using exception handling so that programs continue to run without crashing.

    10 / 0  [ infinity ]


Learning Objectives
    Understand what exceptions are
    Differentiate between syntax errors and runtime errors
    Use try,except, else, and finally
    Handle multiple exceptions
    Raise custom exceptions using raise

ATM :
    amount: abc

    without exception handling program crashes
    instead display meaningful error messages and continue running 

What is Exception
    runtime error that occours while running the program 

    dividing by zero
    invalid user input
    file not found

    number = 10
    print(number/0)


Why Exception Handling?

    Without exception handling:
        Program stops immediately.
        User loses progress.
        Poor user experience.

    With exception handling:
        Program continues running.
        Friendly error messages are displayed.
        Application becomes reliable.




Handle runtime errors safely.

    Syntax
    try:
        # Risky code
    except:
        # Error handling code


    try:
        number = 10 / 5
    except:
        print("Cannot divide by zero.")


ZeroDivisionError
    try:
        number = 20 / 0

    except ZeroDivisionError:
        print("Division by zero is not allowed.")



ValueError
    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Please enter numbers only.")



Handling Multiple Exceptions
    try:

        number = int(input("Enter Number: "))

        print(100 / number)

    except ValueError:
        print("Invalid number.")

    except ZeroDivisionError:
        print("Division by zero is not allowed.")



else Block

    Runs only when no exception occurs.

    try:
        number = int(input("Enter Number: "))
    except ValueError:
        print("Invalid Input")
    else:
        print("You Entered:", number)



finally Block
    Runs whether an exception occurs or not.

    Useful for:
        Closing files
        Closing database connections
        Cleaning resources

    try:
        print(10 / 2)
    except ZeroDivisionError:
        print("Error")
    finally:
        print("Program Finished")



Complete Flow
    try:
        print("Risky Code")

    except:
        print("Error Handling")

    else:
        print("Executed Successfully")

    finally:
        print("Always Executes")





Generate your own exceptions.

    Syntax
        raise Exception("Message")
    Example
        age = int(input("Enter Age: "))

        if age < 18:
            raise Exception("You must be at least 18 years old.")

        print("Eligible")


    salary = float(input("Enter Salary: "))

    if salary < 0:
        raise ValueError("Salary cannot be negative.")

Hands-On 1: Safe Division
    Problem Statement
    Create a program that:
        Accepts two numbers.
        Divides them.
    Handles:
        Division by zero.
        Invalid numeric input.
        Displays the result if successful.
    
    Sample Input
        Enter First Number: 20
        Enter Second Number: 0

    Expected Output
        Division by zero is not allowed.



try:

    num1 = float(input("Enter First Number: "))
    num2 = float(input("Enter Second Number: "))

    result = num1 / num2

except ValueError:

    print("Please enter valid numbers.")

except ZeroDivisionError:

    print("Division by zero is not allowed.")

else:

    print("Result:", result)

finally:

    print("Program Completed.")        