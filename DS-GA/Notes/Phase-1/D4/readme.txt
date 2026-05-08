Loops in Python

Learning Objectives
    Understand what loops are and why they are used in programming
    Use for loop in Python
    Use while loop in Python
    Understand break and continue statements
    Write programs such as:
        Multiplication Table
        Factorial Program
        Fibonacci Series

    Apply loops to build small logic-based programs



In the previous session we learned about operators and conditional statements.
Those concepts allow programs to make decisions.

Suppose you want to print numbers from 1 to 100

Without loops you would have to write:
    print(1)
    print(2)

    This is clearly inefficient.
    Loop allow us to repeat a block of code multiple times automatically.

    Loops are widely used in real-world applications like:
        Processing large datasets
        Running machine learning models
        Automating tasks
        Data analysis

    So today we will learn two important types of loops in Python:
        for loop
        while loop


Part 1 - What is a Loop ?
    A loop is used to execute a block of code repeatedly until a condition is met.
    Printing numbers 1–5 using a loop.


    for loop:
        for variable in range(start,stop):
            statement

        Example:
            #          x
            # [1,2,3,4,5]
            for x in range(1,6):       
                print(x)

            x is the loop variable
            range(1,6) generates numbers from 1 to 5

    while loop:
        A while loop runs as long as a condition is true

        while condition:
            statement

        
        Example:
            x = 1

            while x < 6:
                print(x)
                x=x+1

            The loop runs until the condition becomes False


    break Statement
        The break statement stops the loop immediately

        for x in range(1,10):
            if x == 5:
                break

            print(x)

        Output
        1
        2
        3
        4

        when x becomes 5 the loop stops


    continue Statement
        The continue statement skips the current iteration

        for x in range(1,10):
            if x == 3:
                continue

            print(x)

        1
        2
        4
        :
        10

        Number 3 is skipped


Hands-on Practical

P1 - Multiplication Table

Create a file : table.py

    num = int( input("Enter a number: "))
    for x in range(1,11):
        print(num,"*",x,"=",num * x)

    Output:
        5 * 1 = 5
        5 * 2 = 10
        :
        5 * 10 = 50

P2 - Factorial Program
    5! = 5 * 4 * 3 * 2 * 1

    num = int( input("Enter a number: "))
    fact = 1
    for x in range(1, num+1):        # 1 2 3 4 5 
        fact = fact * x

    print("Factorial is :",fact)

    Output:
    Enter a number: 5
    Factorial is: 120

Loops are used heavily in real-world software systems such as:

• Data processing pipelines
• Machine learning training loops
• Web scraping scripts
• Automation systems    


Assignment:
    Number Guessing Game

    User must guess the number
        Program logic:
            Secret number = 7

            Ask user to guess number
            if guess is correct -> print Correct Guess
            If guess is wrong -> ask again

        secret = 7

        while True:
            guess = int(input("Guess the number: "))
            if guess == secret:
                print("Correct Guess!")
                break
            else:
                print("Try again")

    Improvement add:
        Attempt count
        Hint messages


Summary:
    Today we learned:
    What loops are
    foor, while loops
    break and continue
    built programs like multiplication, factorial

Note: Loops are extremely important because they allow programs to handle repetitive tasks efficiently.
            