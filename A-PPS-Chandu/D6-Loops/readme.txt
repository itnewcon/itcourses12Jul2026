

Learning Objectives:
    Why loops are needed
    use for loops
    use while loops
    generate sequence using range
    control loop execution using break
    skip iteration using continue


Welcome - 100 times not practical

Loops allow us to repeat tasks automatically.
Loop is programming structure that repeatedly executes a block of code until condition is met.

for loop, while loop

fruits = ["Mango","Apple","Pineapple","Guava"]
                                                x
for x in fruits:
    print(x)


#range(5)  [0,1,2,3,4]

for x in range(5):
    print(x)           0,1,2,3,4   5 excluded    


for x in range(5,11):
    print(x)           5,6,7,8,9,10

# range(start, end, step)
for x in range(2,21,2):
    print(x)            2,4,6..20





while Loop
    Learning Goal

    repeat a task until a condition becomes false

    while condition:
        statements

    print 1 to 5

        x = 1
        while x <= 5:
            print(x,end=",")
            x=x+1


    1,2,3,4,5,



    counter = 0
    while True:
        print("Hello...")
        counter=counter+1
        if counter == 5:
            break

    
    can you print 5 table using while.



3. break statement
    for x in range(1,11):
        if x == 5:
            break

        print(x)

    print("hello")



    attempts = 0
    while attempts < 3:
        pin = input("Enter Pin:")

        if pin == "1234":
            print("Access Granted")
            break
        
        attempts += 1



4. continue Statement
   skip the current iteration and move to the next one

   for x in range(1,10):
        if x == 5:
            continue
        
        print(x)


Hands-On 2: Number Guessing Game
    Problem Statement
        Write a Python program where:
    
            Secret number is 7.
            User keeps guessing.
            If correct, display success message and stop.
            Otherwise ask again.
            Sample Run
            Guess Number: 5
            Wrong Guess

            Guess Number: 2
            Wrong Guess

            Guess Number: 7
            Correct Guess


Hands-On 3: Sum of Numbers
    Problem Statement
    Write a Python program that:

    Accepts a number N.
    Calculates the sum from 1 to N.

    Example:
        N = 5

    1 + 2 + 3 + 4 + 5 = 15
    Sample Input
        Enter Number: 10
        Expected Output
        Sum = 55

    sum = 0
    for x in range(6):
        sum = sum + x
    
    print("Total:",sum)

Practice Assignment (Homework)
Assignment 1: Student Marks Analyzer
Accept marks of 5 subjects and calculate total.

Assignment 2: ATM PIN Verification
Allow maximum 3 attempts.

Assignment 3: Electricity Bill Calculator
Accept monthly usage for 12 months and calculate annual consumption.

Assignment 4: Employee Salary Report
Display salary details of 10 employees.

Assignment 5: Prime Number Checker
Check whether a number is prime.

Assignment 6: Fibonacci Series
Display first N Fibonacci numbers.

Assignment 7: Sum of Even Numbers
Calculate sum of even numbers from 1 to N.

Assignment 8: Shopping Cart Total
Accept prices of N products and calculate total bill.

Assignment 9: Voting Survey
Collect ages of 20 people and count eligible voters.

Assignment 10: Mini Banking System
    Menu:

    1. Deposit
    2. Withdraw
    3. Check Balance
    4. Exit

    Use loops to keep the menu running until Exit is selected.


