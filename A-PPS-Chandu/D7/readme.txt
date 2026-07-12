Strings
    Manipulate Text Data

name = "Sai"
print(name[0])  S
print(name[1])  a
print(name[2])  i


for x in name:
    print(name[x])



Learn how to store, access, manipulate, and format text data using pythong strings.

Learning Objectives
    Understand what strings are
    Access characters using indexing
    Extract portion of text using slicing
    Use common string methods
    format strings prefessionally
    build text-processing applications


Almost every application works with text data.
    Examples:
        Names
        Email addresses
        Passwords
        Product descriptions
        Chat messages
        Search keywords

Python stores text using Strings

name = "Chandrashekhar"

What is a String?
    A string is a sequence of characters enclosed within quotes.
        name="John"
        city="Mumbai"
        course"Python Full Stack"

        print(name)
        print(city)

        print(len(name))
        print(name[0])
        print(name[2])
        print(name[-1])
        print(name[-2])

        print(course[2:11])

        #Full
        print(course[])

        #Python
        print(course[:?])

        #Full Stack
        print(course[?:])

        #Reverse String
        print(city[::-1])


String Methods
    Learning Goal
        Modify and analyze text.

    upper() ? conver to uppercase
        name = "python"
        print(name.upper())

        PYTHON

    lower()

    title() ? first letter of each word capital

    replace() ? replace text
        text = "I Love Java"
        print( text.replace("Java","Python"))

    strip() ? extra space before after
        text = "    Python    ";
        print(text.strip())

    find()
        find position

        text ="Python"
        print(text.find("o"))

        4

    count()
        count occurrences
        text = "banana"
        print(text.count("a"))

    startswith()
        email="abc@gmail.com"
        print(email.startswith("abc"))

    endswith()
        print(email.endswith(".com"))

String Formatting
    Learning Goal
        Display professional output.

    Method 1: Comma Separation
        name = "Rahul"
        age = 25
        print("Name:", name, "Age:", age)

    Method 2: f-string (Recommended)
        name = "Rahul"
        age = 25

        print(f"My name is {name} and I am {age} years old.")

    Output
        My name is Rahul and I am 25 years old.
    
Hands-On 1: Email Validator
    Problem Statement
        Write a Python program that checks whether an email address is valid.

    A valid email must:
        Contain "@"
        End with ".com"
    
    Sample Input
        Enter Email: abc@gmail.com
    Expected Output
        Valid Email




Hands-On 2: Palindrome Checker
    Problem Statement
        A palindrome is a word that reads the same forward and backward.

    Examples:
        madam
        level
        radar

    Write a Python program to check whether a word is a palindrome.

    Sample Input
        Enter Word: madam
    Expected Output
        Palindrome
    
    Solution
        word = input("Enter Word: ")

        if word == word[::-1]:
            print("Palindrome")
        else:
            print("Not Palindrome")


    Reverse string:
        word[::-1]

    Example:
        madam → madam

    Both strings match.

Hands-On 3: Word Counter
    Problem Statement
        Write a Python program that counts the number of words in a sentence.

    Sample Input
        Enter Sentence:
            Python is easy to learn
    Expected Output
        Total Words: 5
    
    Solution
        sentence = input("Enter Sentence: ")
        words = sentence.split()

        print("Total Words:", len(words))
    
    
    split() converts:
    Python is easy to learn

    into: ['Python', 'is', 'easy', 'to', 'learn']

    Length becomes:
    5

Additional Hands-On 4: Username Generator
    Problem Statement
    Create a username using first name and last name.

    Example:
    Rahul Sharma

    Output:
    rahul.sharma
    
    Solution
        first_name = input("Enter First Name: ").lower()
        last_name = input("Enter Last Name: ").lower()

        username = first_name + "." + last_name

        print("Username:", username)

Additional Hands-On 5: Character Counter
    Problem Statement
        Count how many times a character appears in a sentence.

    Solution
        text = input("Enter Text: ")
        char = input("Enter Character: ")

        count = text.count(char)

        print("Occurrences:", count)
