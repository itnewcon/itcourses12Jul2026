Tuples and Sets

    Understand what tuples are
    Understand sets
    Perform set operations




Lists are mutable, meaning we can modify them.
    But sometimes data should never change.

    Examples:
        Days of the week
        Months
        Country codes
        Employee IDs

    For such fixed data, Python provides Tuples.

    set("Chandrashekhar","Chandrashekhar")

    dictionary words - common words 
    download library is 10 times

    set(library_words)



What is a Tuple?
    A Tuple is an ordered collection of items that cannot be modified after creation.

    Properties:
        Ordered
        Immutable
        Allows duplicate values
        Indexed

    fruits = ("Apple", "Banana", "Mango")

    print(fruits[1])


Tuple Slicing
    subjects = ("Python", "SQL", "AWS", "Linux")
    print(subjects[1:3])




Tuple Methods

    Tuples have only two built-in methods.

    count()

    Counts occurrences.
        numbers = (10,20,10,30,10)
        print(numbers.count(10))

    Output
    3


index()

    Returns the position of an element.

    subjects = ("Python","SQL","AWS")

    print(subjects.index("SQL"))


Tuple Immutability
    subjects = ("Python","SQL","AWS")

    subjects[0] = "Java"


Traversing Tuples
    subjects = ("Python","SQL","AWS")

    for s in subjects:
        print(s)



When Should We Use Tuples?
    Use tuples when data should never change.
    Examples:
        Days of the week
        Months
        Country names
        Employee IDs
        GPS coordinates




Part 2: Sets
    What is a Set?

    A Set is an unordered collection of unique elements.
    Properties:
        Unordered
        No duplicate values
        Mutable
        Not indexed

Creating Sets
    subjects = {"Python", "SQL", "AWS"}

    print(subjects)

    Output (order may vary)

    {'Python', 'AWS', 'SQL'}

Duplicate Values
    numbers = {10,20,10,30,20}

    print(numbers)

    Output

    {10,20,30}

    Duplicates are automatically removed.

Set Methods
    add()
        subjects = {"Python","SQL"}
        subjects.add("AWS")

        print(subjects)


    remove()
        subjects.remove("SQL")
        print(subjects)

    discard()
        Removes an element without raising an error if it doesn't exist.
        subjects.discard("Java")

    pop()
        Removes a random element.
        subjects.pop()

    clear()
        subjects.clear()
        print(subjects)

        Output
        set()

Traversing Sets
    subjects = {"Python","SQL","AWS"}

    for s in subjects:
        print(s)

Set Operations
    Suppose:
    python_students = {"Rahul", "Priya", "Amit"}

    sql_students = {"Amit", "Sneha", "Rahul"}

    Union
        Combines all unique elements.
            print(python_students | sql_students)

        Output
            {'Rahul', 'Priya', 'Amit', 'Sneha'}

    Intersection
        Common elements.
            print(python_students & sql_students)

        Output
            {'Rahul', 'Amit'}

    Difference
        Present in first set only.
            print(python_students - sql_students)

            Output
                {'Priya'}

    Symmetric Difference
        Elements present in only one set.
            print(python_students ^ sql_students)

        Output
            {'Priya', 'Sneha'}




Hands-On 1: Unique Visitor Tracker
    Problem Statement
    A website wants to track unique visitors.

    Write a Python program that:
        Accepts the names of 5 visitors.
        Stores them in a set.
        Displays the unique visitor names.
        Displays the total number of unique visitors.
    Sample Input
        Rahul
        Priya
        Rahul
        Amit
        Priya
    Expected Output
        Unique Visitors:
            Rahul
            Priya
            Amit

    Total Unique Visitors: 3



Hands-On 2: Subject Management
    Problem Statement
        A student is enrolled in multiple subjects.

    Write a Python program that:
        Stores subjects in a set.
        Adds a new subject.
        Removes an existing subject.
        Displays all available subjects.

    Sample Output
        Current Subjects:
            Python
            SQL
            AWS

        Adding Linux...
        Removing SQL...

        Updated Subjects:
            Python
            AWS
            Linux

    Solution
        subjects = {"Python", "SQL", "AWS"}

        print("Current Subjects:")
        print(subjects)

        subjects.add("Linux")

        subjects.remove("SQL")

        print("\nUpdated Subjects:")
        print(subjects)

Hands-On 3: Student Course Comparison
    Problem Statement
        Two students have enrolled in different courses.

    Display:
        All courses
        Common courses
        Courses only in Student 1
        Courses only in Student 2



Mini Challenges

Challenge 1
    Count how many unique vowels are present in a word.

    Example:
        Programming

    Output:
        {'o', 'a', 'i'}
        Total Unique Vowels: 3
Challenge 2
    Convert a list into a tuple.

    Input:
    [10, 20, 30]

    Output:
    (10, 20, 30)

Challenge 3
    Find common friends between two friend lists using sets.

Challenge 4
    Remove duplicate words from a sentence.
    Input:
    Python SQL Python AWS SQL
    Output:
    {'Python', 'SQL', 'AWS'}

Challenge 5
    Count the frequency of a number in a tuple using count().

Practice Assignment (Homework)

Assignment 1
    Create a Library Book Tracker using a set.

    Features:
        Add books
        Remove books
        Display available books

Assignment 2
    Store the months of the year in a tuple and display them using a loop.

Assignment 3
    Compare two cricket teams using set operations.

    Display:
        Common players
        Unique players

Assignment 4
    Create a Unique City Tracker.
    Accept city names from users and display unique cities visited.

Assignment 5
    Store product categories in a tuple and search for a category using index().

Assignment 6
    Create a Programming Language Manager using a set.
    Allow users to add and remove languages.

Assignment 7

    Find duplicate characters in a word by converting it to a set and comparing lengths.

Assignment 8

    Create a Movie Genre Collection using a set.

Assignment 9

    Store fixed exam dates in a tuple and display them.

Assignment 10

    Build a College Club Membership System.

    Store club members in sets and find:

    All members
    Common members
    Exclusive members



