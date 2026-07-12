Python Basics for PySpark

Learning Goal
    Understand Python Syntax
    Create and use variables
    Work with different data types
    Perform calculations using operators
    Take user input
    Convert data using type casting
    Build simple Python programs
    Develop the programming foundation required for PySpark


Yesterday we learned:
    What is Data Engineering
    Big Data overview
    PySpark introduction
    AI tools overview
    Python installation
    VS Code setup
    First Python program

Part 1 — What is a Variable?
    A variable is a container used to store data.
    Example:
        Name = Rahul
        Age = 25
        Salary = 50000

    Here:
        Name is a variable
        Age is a variable
        Salary is a variable

    Why Variables?
        Instead of storing values directly in code repeatedly, 
        we store them in variables.

        Example:

        Without Variable:
            print("Rahul")
            print("Rahul")
        
        With Variable:
            name = "Rahul"

            print(name)
            print(name)

    Variable Naming Rules
        Valid:
            name = "Rahul"
            salary = 50000
            student_name = "Amit"
            age1 = 25    

        Invalid:
            1name = "Rahul"
            student-name = "Amit"
            class = "Python"


Hands-On 1
    Create file:
        variables_demo.py

    Code:
        name = "Rahul"
        age = 25
        salary = 50000

        print(name)
        print(age)
        print(salary)

    Run:
        python variables_demo.py


Part 2 — Python Data Types
    Every value in Python belongs to a data type.
    Common Data Types:
        int
        float
        str
        bool


    Integer (int)
        Whole numbers

        Examples:
            age = 25
            marks = 100
            salary = 50000

        Float
            Decimal numbers

            Examples:
                percentage = 89.5
                temperature = 37.6


        String (str)
            Text values

            Examples:
                name = "Rahul"
                course = "PySpark"


        Boolean (bool)
            True or False

            Examples:
                is_active = True
                is_completed = False


    Hands-On 2
        Create file:
            data_types.py

        Code:
            age = 25
            percentage = 88.5
            name = "Rahul"
            is_active = True

            print(age)
            print(percentage)
            print(name)
            print(is_active)

            print(type(age))
            print(type(percentage))
            print(type(name))
            print(type(is_active))


Part 3 — Operators
    Operators perform calculations.

    Arithmetic Operators
        + Addition
        - Subtraction
        * Multiplication
        / Division
        % Modulus

    Example:
        a = 10
        b = 5

        print(a + b)
        print(a - b)
        print(a * b)
        print(a / b)


Hands-On 3
    Code:
        a = 20
        b = 10

        print("Addition:", a + b)
        print("Subtraction:", a - b)
        print("Multiplication:", a * b)
        print("Division:", a / b)

    Comparison Operators
        Used to compare values.

        Examples:
            a = 10
            b = 20

            print(a > b)
            print(a < b)
            print(a == b)
            print(a != b)

    Logical Operators
        and
        or
        not

        Example:
            print(True and True)
            print(True and False)
            print(True or False)








Part 4 — Input and Output
    Output
        Used to display information.

    Example:
        print("Welcome to PySpark")

    User Input
        Used to accept values from keyboard.

    Syntax:
        input()

    Example:
        name = input("Enter Name: ")
        print("Hello", name)

    Hands-On 4
        Create file:
            input_demo.py

        Code:
            name = input("Enter Name: ")
            city = input("Enter City: ")

            print("Name:", name)
            print("City:", city)


        Important Note
            input() always returns String.

            Example 1:
                age = input("Enter Age: ")
                print(type(age))

                Output:
                    <class 'str'>

            Example 2: convert to int (number)
                age = int ( input("Enter Age: ") )
                print(type(age))

                Output:
                    number

Part 5 — Type Casting

    Type Casting means converting one data type into another.

    Convert String to Integer
        Example:
            age = int(input("Enter Age: "))
            print(age)
    Convert String to Float
        Example:
            salary = float(input("Enter Salary: "))
            print(salary)

    Convert Integer to String
        Example:
            age = 25
            print(str(age))

    Hands-On 5
        Code:
            age = int(input("Enter Age: "))
            salary = float(input("Enter Salary: "))
            print(age)
            print(salary)

