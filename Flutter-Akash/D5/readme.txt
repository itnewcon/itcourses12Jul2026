Control Statements in Dart
Learning Goal
    Understand decision-making statements in Dart
    Use if, if-else, and nested if statements
    Implement switch-case statements
    Work with loops (for, while, do-while)
    Use break and continue effectively
    Build programming logic through practical examples
    Solve real-world problems using control statements


In our previous session, we learned:
    Variables
    Data Types
    Constants
    Operators
    Input and Output

Today, we move to one of the most important programming concepts:

Control Statements

Imagine you are building a mobile application.

Questions arise such as:
    If user enters correct password, what should happen?
    If marks are above 35, should student pass?
    How do we display data multiple times?
    How can we repeat tasks automatically?

The answer is:
Control Statements

Control statements allow us to make decisions and repeat tasks.
Without them, applications cannot think or make choices.

Today's goal is simple:
    Learn how programs make decisions and perform repetitive tasks

SECTION 1: What are Control Statements?

Control Statements control the flow of program execution.

There are two major categories:
    Decision Making
        if
        if-else
        nested if
        switch-case
        
    Loops
        for
        while
        do-while

SECTION 2: if Statement
    What is if?
        The if statement executes code only when a condition is true.

    Real-Life Example
        If it is raining:
            Take umbrella.

        If it is not raining:
            Do nothing.    


    if(condition) 
    { 
        statements; 
    }


    void main()
    {
        int age = 20;

        if(age >= 18)
        {
            print("Eligible for voting");
        }
    }


Section 3 - if-else statement
   void main() 
   { 
        int age = 20; 
        
        if(age >= 18) 
        { 
            print("Eligible for Voting"); 
        }else{
            print("Not Eligible");
        } 
    } 


    void main() { 
        int marks = 30; 
        if(marks >= 35) 
        { 
            print("Pass"); 
        } else 
        { 
            print("Fail"); 
        } 
    }


SECTION 4: Nested if

    Nested means:

        An if statement inside another if statement.

    Example
        void main() {
            String username = "admin";
            String password = "123";

            if(username == "admin") {
                if(password == "123") {
                    print("Login Successful");
                }
                else {
                    print("Wrong Password");
                }
            }
        }

SECTION 5: switch-case
    Used when there are multiple choices.

Example
    Days of week.

Syntax
    switch(variable)
    {
        case value:
            statement;
            break;

        default:
            statement;
    }        


void main() { 
    int day = 4; 
    switch(day) 
    { 
        case 1: 
            print("Monday"); 
            break; 
        case 2: 
            print("Tuesday"); 
            break; 
        case 3: 
            print("Wednesday"); 
            break; 

        default: 
            print("Invalid Day"); 
    } 
}    