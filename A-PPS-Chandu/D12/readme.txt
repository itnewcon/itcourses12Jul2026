Modules and Packages



Learn how to organize python code into reusable modules and packages, use built-in modules
and create your own module for larger applications

import and use built-in modules
create custom modules
organize python projects into multiple files
import functions, variables and classes
Build reusable utilities


professional developers split applications into multiple files

modules and packages help organize code, improve readability, and promote code reuse


What is a module?

    module is .py file, contains code (variables, functions, classes)
    can be reused  in other python programs


    mymath.py
        def add(a, b):
            return a + b

        def multiply(a, b):
            return a * b


What is a Package?
    A Package is a collection of related modules inside a folder.

    Packages help organize large projects.


Built-in Modules
    Python already provides many useful modules.

    Examples:
    Module	    Purpose
    math	    Mathematical functions
    random	    Random numbers
    datetime	Date and time
    os	        Operating system operations
    sys	        Python interpreter information
    statistics	Statistical calculations


    example1.py
    import math
    print(math.sqrt(25))



    Import Specific Function
    from math import sqrt
    print(sqrt(36))



    Import Multiple Functions
    from math import sqrt, factorial

    print(sqrt(64))
    print(factorial(5))


    Import Using Alias
    import math as m

    print(m.pi)


Using the math Module
    import math
    print(math.sqrt(49))

    import math
    print(math.pow(2, 5))

    import math
    print(math.ceil(4.2))

    import math
    print(math.floor(4.9))

Random Integer
    import random
    print(random.randint(1, 10))


    import random
    colors = ["Red", "Blue", "Green"]
    print(random.choice(colors))


    import random
        numbers = [1,2,3,4,5]
        random.shuffle(numbers)
        print(numbers)

Using datetime Module
    import datetime
    today = datetime.datetime.now()
    print(today)    


Create your own module
    calculator.py
    def add(a,b):
        return a + b

    def sub(a,b):
        return a - b
    
    project.py
    # import calculator as c
    from calculator import add

    print( c.add(5,2) )
    #print( c.sub(7,1) )

Import Multiple Functions
from calculator import add, subtract

print(add(5, 5))
print(subtract(10, 5))


Project Structure Example
EmployeeManagement/

employee.py

salary.py

database.py

main.py

Each file performs a separate responsibility.



Math Utility Module
Problem Statement

Create your own Python module called math_utils.py.

The module should contain the following functions:

Addition
Subtraction
Multiplication
Division
Square
Cube

Create another file named main.py that imports the module and uses all the functions.

Folder Structure
MathUtility/

math_utils.py

main.py

Currency Converter Module
Problem Statement

Create a custom module named currency_converter.py.

The module should contain functions to convert:

INR to USD
USD to INR

Assume:

1 USD = ₹85

Create another file that imports this module and performs conversions.

Folder Structure
CurrencyConverter/

currency_converter.py

main.py




Dice Roller
Problem Statement

Simulate rolling a six-sided dice.

Solution
import random

dice = random.randint(1, 6)

print("Dice Number:", dice)





Student Utility Module
Problem Statement

Create a module that calculates:

Total Marks
Average Marks
Grade

Import the module into another file.

File: student_utils.py
def total(marks):
    return sum(marks)

def average(marks):
    return sum(marks) / len(marks)

def grade(avg):

    if avg >= 90:
        return "A"

    elif avg >= 75:
        return "B"

    elif avg >= 60:
        return "C"

    return "Fail"
    
File: main.py
import student_utils

marks = [80, 90, 75]

total_marks = student_utils.total(marks)

average_marks = student_utils.average(marks)

grade = student_utils.grade(average_marks)

print("Total:", total_marks)
print("Average:", average_marks)
print("Grade:", grade)








