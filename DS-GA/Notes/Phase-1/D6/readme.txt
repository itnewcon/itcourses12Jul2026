Functions


Learning Objectives:
    Understand what functions are in Python
    Learn how to define and call functions
    Use parameters and arguments in functions
    Understand the return statement
    Write lambda functions (anonymous functions)
    Build programs such as:
        Calculator using functions
    
So far we have learned:
    • Variables
    • Data types
    • Conditional statements
    • Loops
    • Data structures


If we keep writing all the code in one place the program becomes very difficult to read 
and maintain

A function is a reusable block of code that performs a specific task.

In a large application we may have functions like:
    calculate salary
    process payment
    validate login

    Instead of writing the same code again and again, we simply call the function.

    def function_name():
        statements

    def greet():
        print("Welcome to Python DS")

    greet()
    The code inside the function runs only when the function is called


Functions with Parameters

    “Functions can also accept inputs, called parameters.”

        def greet(name):
            print("Hello ",name)

        greet("Radha")  
        greet("Sandeep")  

        name is a parameter passed to the function

    
Return Statement
    sometimes functions need to return values

    def add(x, y):
        return x + y

    print( add(10,20) )
    print("Addition is ", add(5,2) )
    print(f"Addition is { add(1,2) }")

    ans = add(30,5)
    print("Addition is ",ans)

A lambda function is a small anonymous function


Lambda
    lambda arguments : expression
        add = lambda x,y : x + y
        print(add(5,3))

        Lambda functions are often used for short operations

P1 - Calculator using functions
    calculator_functions.py
    
    def add(a, b):
        return a + b        


    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    print("Addition is ", add(num1,num2) )

P2 - EVEN / ODD Numbers

    if num % 2  == 0:
        EVEN
    else:
        ODD


P3 - PRIME   11 prime  [ 2, 3 ,4 ,5 ,6, 7, 8, 9, 10 ]

    def prime(num):
        if num <= 1:
            return NOT PRIME

        # [ 2, 3 ,4 ,5 ,6, 7, 8, 9, 10 ]
        #         i
        for i in range(2, num):
            if num%i == 0:
                return "Not Prime"

        return "PRIME"

    prime(11)
    prime(9)    
        


Functions are heavily used in large software systems.
    Examples:
        • Banking systems
        • E-commerce websites
        • Data science pipelines        