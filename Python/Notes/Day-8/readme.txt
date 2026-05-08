Lists in Python
    So far, we’ve worked with variables that store single values.
    we often need to store multiple values together

    Example:
        List of student names
        List of marks
        List of products

    That’s where Lists come in.

Learning Objectives
    By the end of this session,
        Understand what a list is
        Create and access lists
        Perform operations on lists
        Modify list elements
        Use loops with lists

    
A list is a collection of multiple values stored in a single variable.
    list_name = [value1, value2, value3]

    Example:
        numbers = [10, 20, 30, 40]
        print(numbers)
        print(numbers[0])  # 10


        Lists are ordered
        Lists are mutable (can change)
        Can store different data types

    Create List
        students = ["Rahul", "Anita", "John"]
        print(students)


    Indexing in Lists

        Just like strings, lists also use indexing.

        numbers = [10, 20, 30, 40]

        print(numbers[0])
        print(numbers[2])


    Negative Indexing
        numbers = [10, 20, 30, 40, 50]
        print(numbers[-1])   # 50

    Slicing Lists
        numbers = [10, 20, 30, 40, 50]
        print(numbers[1:3])

    Modify List Elements
        numbers = [10, 20, 30]

        numbers[1] = 25
        print(numbers)

    Add Elements
        append()
            numbers = [10, 20]

            numbers.append(30)
            print(numbers)  


    insert()
        numbers.insert(1, 15)
        print(numbers)

    Remove Elements
        remove()
            numbers = [10, 20, 30]

            numbers.remove(20)
            print(numbers)        


    pop()
        numbers.pop()
        print(numbers)


    9. List Functions
        Length
            numbers = [10, 20, 30]
            print(len(numbers))


        Sort
            numbers = [30, 10, 20]

            numbers.sort()
            print(numbers)
            # numbers.sort(reverse=True)

        reverse 
            numbers.reverse()
            print(numbers)

    10. Loop Through List
        For Loop
            numbers = [10, 20, 30]
            for num in numbers:
                print(num)

    11. Sum of List

    12. Find Maximum

    13. Find Minimum


