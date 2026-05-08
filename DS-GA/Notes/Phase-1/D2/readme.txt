Variables and Data Types

Learning Objectives
    Understand what Variables are in Python
    Identify different types like integer, float, string and boolean
    Perform type conversion
    Take input from the user
    Build small programs such as:
        Calculator
        Number swapping
        Temperature converter

    
Storing information:
    A student's marks
    A product price
    A user's name
    A login status

    All these values must be stored somewhere in the program.   

    Variables store data, and data types defines what type of data we are storing.

    x = true 

What is a Variable?
    age = 25

    Here:
        age -> variable
        25 -> value stored
    
    So a variable is simply container that stores data


Python Data Types
    Python has multiple data types, but today we will learn the most commonly used ones

    Integer (int) - whole numbers
        age = 25
        marks = 90
        year = 2026

    Float
        Float represents decimal numbers
        price = 199.99
        temperature = 36.5
        height = 5.8    

        These numbers contain decimal points.

    String
        String represents text data

        name = "vishal"
        city = "pune"

        Strings are always written inside quotes

    Boolean
        Boolean represents True or False values

        is_logged_in = True
        is_admin = False

        These values are commonly used in decision making and conditions

        if(is_admin)
        {
            welcome admin
        }else{
            welcome users
        }

    Type Conversion
        Sometimes we need to convert one data type int another

        User enter age as text, but we need it as a number

        age = int( input("enter age:") )     #  int( "25" )  => 25
        float(10)  # 10.0
        str(100)    # "100"
        int(9.8)    # 9


        This process is called type casting or type conversion
    
    User Input
        Programs become useful when they can take input from users

        name = input("Enter your name: ")
        print("Hello ",name)
        print(f"Hello {name} ")

        The input() function allows the user to type something from the keyboard

Practical - 

Create project folder : code
Create a python file : variable.py
    name = "Vishal"
    age = 30
    height = 5.8
    is_trainer = True

    print(name)
    print(age)
    print(height)
    print(is_trainer)

Open terminal and Change to Project Directory
    PS C:\vat\SW\CO\DS-GenAI-Dhruv> cd .\Notes\D2\code\
    PS C:\vat\SW\CO\DS-GenAI-Dhruv\Notes\D2\code> python variable.py
    Vishal
    30
    5.8
    True

P2 - simple calculator
    calculator.py

    num1 = int( input("Enter first number: ") )
    num2 = int( input("Enter second number: ") )

    sum = num1 + num2
    print("Sum =", sum)

    Enter first number: 10
    Enter second number: 5
    Sum = 15

P3 - Swap 2 numbers
    a = int( input("Enter first number: ") )
    b = int( input("Enter second number: ") )

    print("Before swap:")
    print("a=",a)
    print("b=",b)

    a,b = b,a

    print("After swap:")
    print("a=",a)
    print("b=",b)

P4 - Temperature Converter
    cel = float( input("Enter temperature in Celsius:"))

    fah = (cel* (9/5) ) + 32

    print(f"Temperature in Fahrenheit is {fah} ")
    print("Temperature in Fahrenheit is", fah)

Summary:
    What variables are
    Different data types in Python
    Type conversion
    User input
    Created multiple practical programs


Assignment:
    1. Area of circle
    2. Student marks Calculator
        Enter marks of 3 subjects
        Calculate total
        Calculate average
        Display result
