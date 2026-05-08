Variables and Data Types

How to store and work with data in Python

If python is a kitchen
Then variables are containers that store ingredients (data)

Variable is a name given to a value
    x = 10
    x is variable name
    10 value stored in variable

Variable is like a box with a label
    Label = variable name
    Content = value

Rules of Variables:
    must start with letter or underscore
    cannot start with number
    Case-sensitive ( name not equal Name )

Hands-on 1: Create Variable
    name = "Amar"
    age = 29
    salary = 500000

    print(name)
    print(age)
    print(salary)

    We stored different values
    We printed them using print()

    
Data Types in Python    
    Python supports different types of data

    1. Integer (int)
    whole numbers
        x = 10

        5, 100, -20
    
    2. Float (float)
        Decimal numbers
        price = 99.99

        Examples:
            10.5, 3.14

    3. String (str)
        Text/ Characters

        name = "Python"

        Must be inside quotes:
            "Hello"
            "World"
        
    4. Boolean (bool)
        True or False

        is_active = True

        only two values:
            True
            False

Hands-on 2: Print Data Types

    Let's check the type of each variable:

    x = 10
    y = 10.5
    name = "Python"
    is_valid = True

    print(type(x))
    print(type(y))
    print(type(name))
    print(type(is_valid))

    Output:
        Output will show:

        <class 'int'>
        <class 'float'>
        <class 'str'>
        <class 'bool'>

Type Casting (Conversion)
    Sometimes we need to convert one data type into another
    This is called type casting

    x = 10
    y = float(x)
    print(y)      # 10.0   

    a = "20"
    b = int(a)
    print(b+5)  # 25

    num = 5.7
    val = int(num) 

    print(val)  #5


    not all conversions are valid.
    x = "hello"
    y = int(x)

Hands-on 3: Type Casting Practice
    num1 = "100"
    num2 = 50
    
    # Convert string to int
    num1 = int(num1)
    total = num1 + num2
    print("Total is:", total)    