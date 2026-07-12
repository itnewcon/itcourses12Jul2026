User input in Python
    Build interactive Python programs by accepting data from users 
    and processing it to solve real-world problems.

Learning Objectives
    Understand the purpose of user input.
    Use the input() function.
    Convert input data into appropriate data types.
    Accept multiple inputs from users.
    Build interactive console applications.

Until now, our programs worked with values that we manually entered into the code.
    age = 25
    salary = 50000

Real-world application work like this:
    ATM machines ask for your PIN.
    Online shopping websites ask for your address.
    Banking applications ask for transaction amounts.
    Registration forms ask for your personal details.

What is User Input?
    User input means accepting information from the user while the program is running.
    Example:
        name = input("Enter your name: ")
        print("Hello", name)


    The input() Function
        Syntax: variable = input("Message")

    Example:
        city = input("Enter your city: ")
        print(city)

    The input() function always returns data as a string.
    Example:
        age = input("Enter Age: ")
        print(type(age))  // type is string   "25"


    Type Conversion:
        Learning Goal
            Convert user input into the correct data type.
            Why?
            Suppose:

            num1 = input("Enter First Number: ")
            num2 = input("Enter Second Number: ")

            print(num1 + num2)

            Input:
                10
                20
            Output:
                1020

        + for string will join
        + for numbers will add

        Python joins strings instead of adding numbers.


    Integer Conversion
        Use: int()

        Example:

        num1 = int(input("Enter First Number: "))
        num2 = int(input("Enter Second Number: "))

        print(num1 + num2)

        Output:
        30        


Float Conversion
    Use: float()

    Example:
        price = float(input("Enter Price: "))   
        print(price)

String Conversion
    Use: str()

    Example:
        mobile = str(input("Enter Mobile Number: "))

Type Conversion Functions
    Function	Converts To
    int()	    Integer
    float()	    Decimal Number
    str()	    String
    bool()	    Boolean


Multiple Inputs
Learning Goal
    Accept more than one value from the user.

    Method 1: Separate Inputs
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        city = input("Enter City: ")

    Method 2: Multiple Inputs in One Line
        name, city = input("Enter Name and City: ").split()

        print(name)
        print(city)

    Sample Run
        Enter Name and City: John Mumbai
            John
            Mumbai

Multiple Integer Inputs
    num1, num2, num3 = map(int, input("Enter Two Numbers: ").split())
    print(num1 + num2 + num3 )
    Sample Run
        Enter Two Numbers: 10 20 30
        60


Hands-On 1: Age Calculator
Problem Statement
    Write a Python program that asks the user for their birth year 
    and calculates their current age.
    Assume the current year is 2026.

    The program should display the user's age.

Hands-On 2 : Bill Generator
    Problem Statement
        A grocery store wants to generate a customer bill.

    Write a Python program that:
        Accepts the customer's name.
        Accepts the prices of three items.
        Calculates the total amount.
        Displays the final bill.    


Hands-On 3: Salary Calculator
    Problem Statement
        An employee receives a fixed monthly bonus.
    
    Write a Python program that:
        Accepts the employee's name.
        Accepts the basic salary.
        Accepts the bonus amount.
        Calculates the net salary.
        Displays the salary details.
