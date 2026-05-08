File Handling

Learning Objectives
    Understand File Handling in Python
    Learn how to read and write files
    Understand Exception Handling
    Use try, except and finally blocks

    Build programs that:
        Save student data into a file
        Handle division errors in programs 

    Understand how file handling is used in real-world applications

So far we have written several Python programs, but there is one limitation.
Whenever the program stops running, all the data is lost.

If we create a student database program, the data disappears when we close the program.
To solve problem, programming languages provide File Handling.
File Handling allows programs to store data permenently in files.

Another important concept is exception handling
Sometimes programs crash due to errors like:
    Division by zero
    Invalid user input
    Missing files

Instead of crashing, we can handle such errors using try and exception blocks.

What is File Handling?
    File handling allows us to create, read, write, and update files.

    Python provides a built in function:
        open()

    file = open("filename","mode")

    Common modes:

        Mode	Meaning
        r	    Read file
        w	    Write file
        a	    Append data
        x	    Create file

Writing Data to a File
    file = open("data.txt","w") 
    file.write("Hello Python")
    file.close()

    This will create a file and write data into it.    

Reading data from a file
    file = open("data.txt","r") 
    content = file.read()
    print(content)
    file.close()

    The read() function reads the entire file content.


Exception Handling
    Erros that occur during program execution are called exceptions.

    10 / 0 this causes ZeroDivisionError

    Instead of crashing the programs, we use try-except

    try-except

        try:
            num = 10/0
        except:
            print("Error occurred")
        
        print("Hello, I am still running")

    The program continues running even after the error.

    finally Block
        The finally block always runs, whether an error occurs or not.

        try:
            num = 10/2
        except:
            print("ERROR")

        finally:
            print("Program finished")


P 1 – Write Student Data to File

    student_file.py
    name = input("Enter student name: ")
    marks = input("Enter marks: ")

    file = open("student_file.txt", "a")

    file.write(name + " " + marks + "\n")
    file.close()

    print("Student data saved successfully")

P 2 - Read Student Data
    file = open("students.txt", "r")

    print(file.read())

    file.close()            

    This will display all stored student records

P 3 - Handle Division Errors
    division_error.py

    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))

        result = num1 / num2

        print("Result:", result)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except ValueError:
        print("Invalid input")

    finally:
        print("Program completed")

    This prevents the program from crashing.        


File handling is used in almost every software system:

Examples:

• Saving user accounts
• Storing application logs
• Recording transactions
• Storing datasets for machine learning

Assignment:
    Save & Retrieve Employee Data
    Name
    ID
    Department
    Salary

    Saves data into a file called:
        employees.txt

        Allows user to:
            1. Add Employee
            2. View Employees
            3. Exit

        Example structure:
            def add_employee():
                pass

            def view_employee():
                pass

            should use:
                File handling
                Functions
                Try-except