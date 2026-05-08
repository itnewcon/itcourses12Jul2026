Strings in Python

We have learned:
    Variables
    Data Types
    Operators
    Conditional Statements
    Loops

    Strings ?
        whenever you work with names, emails, messages, passwords, or text data
        you are working with strings.

Learning Objectives
    Understand strings
    Perform string operations
    Use indexing and slicing
    Apply important string functions
    Solve real-world string problems

What is a String?
    A string is simply a sequence of characters enclosed in quotes.
        name = "Amar"

    Examples:
        "Hello"
        'Welcome'
        "123"

    Creating Strings
        name = "Yuvan"
        city = 'Pune'

        print(name)
        print(city)        


    String operations
        Concatenation
            Joining two strings
                first = "Hello"
                second = "World"

                print(first + " " + second)

        Repetition
            print("Python " * 3)                


    Hands-On 1
        name = input("Enter your name: ")
        print("Welcome " + name)

    Indexing

Every character has a position.

    word = "Python"
    Character	P	y	t	h	o	n
    Index	    0	1	2	3	4   5              

    Access Characters
        word = "Python"

        print(word[0])
        print(word[3])

    
    Negative Indexing
        print(word[-1])
        print(word[-2])

    Slicing
        Extract multiple characters.
        string[start:end]

        Example:
            word = "Python"

            print(word[0:3])   # Pyt
            print(word[2:5])   # tho
            print(word[:4])    # Pyth
            print(word[3:])    # hon


        Hands-On 2
            name = "Programming"

            print(name[0:6])
            print(name[3:8])

Important String Functions
    Uppercase
        text = "python"
        print(text.upper()) 

    Lowercase
        text = "PYTHON"
        print(text.lower())               

    Title Case
        text = "hello world"
        print(text.title())

    Length
        text = "Python"
        print(len(text))

    Replace
        text = "I like Java"
        print(text.replace("Java", "Python"))        

    Find
        text = "Python Programming"
        print(text.find("Pro"))

    Count
        text = "banana"
        print(text.count("a"))


    Hands-On 3: Count Characters
        text = input("Enter a string: ")
        print("Total characters:", len(text))

    Reverse a String
        Method 1: Slicing
            text = input("Enter a string: ")
            print("Reversed:", text[::-1])

    Method 2: Loop
        text = input("Enter a string: ")

        reverse = ""

        for char in text:
            reverse = char + reverse

        print(reverse)    

         

    Mini Project: Palindrome Checker  aba    aba     



Exercise 1

    Print the first and last character.

    text = input("Enter text: ")

    print("First:", text[0])
    print("Last:", text[-1])
    
Exercise 2

    Count vowels.

    text = input("Enter text: ").lower()

    count = 0

    for char in text:
        if char in "aeiou":
            count += 1

    print("Vowels:", count)

Exercise 3

    Check whether a string contains a specific word.

    text = input("Enter sentence: ")

    if "python" in text.lower():
        print("Found")
    else:
        print("Not Found")