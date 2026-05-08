In the previous session, we learned about Lists — which are mutable collections


we’ll learn two more important Python collections: Tuples and Sets

Learning Objectives:
    Understand Tuples
    Understand Sets
    Learn differences between List, Tuple, and Set
    Perform set operations
    Build a unique values program

    What is a Tuple?
        A Tuple is a collection of items similar to a list, but:
            Tuples cannot be changed after creation.
            This is called: Immutable

        my_tuple = (10, 20, 30)

        numbers = (10, 20, 30)
        print(numbers)

    Key Features of Tuple
        Ordered
        Immutable
        Faster than lists
        Allows duplicate values

    Access Tuple Elements
        numbers = (10, 20, 30)

        print(numbers[0])
        print(numbers[1])         


    Tuple Slicing
        numbers = (10, 20, 30, 40, 50)

        print(numbers[1:4])

        # ERROR: numbers[1] = 50  



Hands-On
    students = ("Rahul", "Anita", "John")

    print(students)
    print("First student:", students[0])
    print("Total students:", len(students))


Feature     List   Tuple
Mutable     Yes     No
Barckets     []     ()
Faster       NO     Yes


4. What is a Set?
   A Set is an unordered collection of unique values
   Main purpose:
        Remove duplicates 

        my_set = {10, 20, 30}

        numbers = {10, 20, 30}
        print(numbers)



        Features
            Unordered
            No duplicate values
            Mutable
            Fast searching

        Important Example
            numbers = {10, 20, 20, 30, 30, 40}
            print(numbers)    


        Duplicates removed automatically.

        Add Elements to Set
            numbers = {10, 20}
            numbers.add(30)
            print(numbers)

        Remove Elements
            numbers.remove(20)

            print(numbers)    

        Loop Through Set
            numbers = {10, 20, 30}

            for num in numbers:
                print(num)   

        Union
            Combines all unique values.

            a = {1, 2, 3}
            b = {3, 4, 5}

            print(a | b)  

    Intersection
        Common values only.
        print(a & b)                                       

    Difference
        Values present in first set only.

        print(a - b)        

    Hands-On 2: Set Operations
        set1 = {1, 2, 3, 4}
        set2 = {3, 4, 5, 6}

        print("Union:", set1 | set2)
        print("Intersection:", set1 & set2)
        print("Difference:", set1 - set2)

Mini Project: Unique Values Program

    Objective

        Remove duplicate values from user input.

    Code
        numbers = [1, 2, 2, 3, 4, 4, 5]

        unique_numbers = set(numbers)

        print("Unique values:", unique_numbers)

    Advanced Version
        values = input("Enter numbers separated by space: ")

        numbers = values.split()

        unique = set(numbers)

        print("Unique values are:")
        for num in unique:
            print(num)

10. Practice Tasks
    Task 1

        Create a tuple and print all elements.

    Task 2

        Create a set with duplicate values.

    Task 3

        Find common values between two sets.

    Task 4

        Count unique words in sentence.

        text = input("Enter sentence: ")

        words = text.split()

        unique_words = set(words)

        print("Unique words:", len(unique_words))        