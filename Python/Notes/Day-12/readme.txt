Exception Handling

our programs worked When users entered proper input

users can make mistakes.
    Entering text instead of number
    Dividing by zero
    Opening missing files

If we don't handle these errors properly, programs crash

Exception Handling
    This helps programs handle errors gracefully instead of stopping suddenly.

Learning Objectives
    Understand errors and exceptions
    Use try-except blocks
    Handle invalid input
    Prevent program crashes
    Build safer programs

What are Errors in Python?
     Errors are problems that stop program execution

     Error Type	Example
        Syntax Error	Missing colon
        Runtime Error	Divide by zero
        Logical Error	Wrong output   

Runtime Error
    num = 10 / 0
    print(num)

Output
    ZeroDivisionError

    Program crashes immediately.    



What is Exception Handling?

    Exception handling allows us to:
        Detect errors
        Handle errors
        Continue program execution

try-except Syntax
    try:
        statements

    except:
        statements        

Example 1: Divide by Zero
    try:
        num = 10 / 0
        print(num)

    except:
        print("Cannot divide by zero")


Hands-On 1: Invalid Number Input
try:
    age = int(input("Enter age: "))

    print("Age is:", age)

except:
    print("Invalid input")


Specific Exceptions

    Instead of generic except, we can handle specific errors.
        try:
            num = 10 / 0

        except ZeroDivisionError:
            print("Division by zero not allowed")


    Common Exceptions
    Exception	        Meaning
    ValueError	        Wrong data type
    ZeroDivisionError	Divide by zero
    FileNotFoundError	File missing
    IndexError	        Invalid index

ValueError
    try:
        num = int(input("Enter number: "))

    except ValueError:
        print("Please enter numbers only")

Multiple Exceptions
    try:

        num = int(input("Enter number: "))
        result = 10 / num

        print(result)

    except ValueError:
        print("Invalid number")

    except ZeroDivisionError:
        print("Cannot divide by zero")


try:
    num = int(input("Enter number: "))
    print(num)

except:
    print("Error occurred")

else:
    print("Program successful")


try:
    file = open("data.txt", "r")

except:
    print("File not found")

finally:
    print("Program ended")    


Safe Calculator
try:

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    print("Result:", a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Enter valid numbers only")    


correct_pin = "1234"

try:

    pin = input("Enter PIN: ")

    if pin == correct_pin:
        print("Login successful")

    else:
        print("Wrong PIN")

except:
    print("Error occurred")


Practice Tasks
Task 1

Handle invalid age input.

Task 2

Handle divide-by-zero error.

Task 3

Open file safely.

try:

    with open("abc.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("File does not exist")
Task 4

Handle list index error.

numbers = [10, 20, 30]

try:
    print(numbers[5])

except IndexError:
    print("Index out of range")