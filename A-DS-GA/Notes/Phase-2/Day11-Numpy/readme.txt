Numpy Basics
Learning Objectives

    1. Understand what NumPy is and why it is used
    2. Create and work with arrays
    3. Perform indexing and slicing
    4. Understand broadcasting concept
    5. Perform mathematical operations on arrays.
    6. Apply NumPy in real-world data science tasks.

Till now we have learned Python fundamentals and built a mini project

Now we are entering the DS phase 2

In real-world data scince, we deal with:
    Large datasets
    Numerical data
    Mathematical operations

    Python list are useful, but they are slow for large data
    That's why we use powerful library called NumPy

    NumPy stands for Numerical Python

So today we will learn:
    arrays
    indexing
    broadcasting

What is NumPy ?
    NumPy is a python library used for :
        Fast Numerical operations
        working with arrays
        performing mathematical calculations efficiently
        Suppose we have 1 million numbers
            Using python lists: operations becomes slower when data grows
            NumPy store data efficiently in memory and performs calculations much faster.


Arrays in NumPy
    An array is similar to a list but more powerful and faster

    Example:
        import numpy as np
        arr = np.array([1,2,3,4,5,6,7,8,9,10])
        print(arr)

        Output:
           [1,2,3,4,5,6,7,8,9,10]
            This is a NumPy array

2D Array (Matrix)
    Data Science often works with tables

    Student	Math	Science	English
    A	    80	    70	    90
    B	    85	    75	    95
    C	    88	    78	    92



    import numpy as np

    arr = np.array([    [1,2,3],
                        [4,5,6],
                        [7,8,9]
                     ])

    print(arr)

    Output:
    [     0 1 2
     0   [1,2,3],
     1   [4,5,6],
     2   [7,8,9]
    ]

   print( x[0] )     1 2 3
   print( x[0][1])   2

    Rows start from 0.

    Columns start from 0.
    
    This represents a matrix, widely used in Data Science

Indexing in Numpy
    Indexing allows us to access elements

    1D Array Indexing
        #                0  1  2  3  4
        arr = np.array([10,20,30,40,50])
        print(arr[0])
        print(arr[1])
        print(arr[2])
        print(arr[3])
        print(arr[4])
                                  x
                       0 1 2 3 4  5              
        for x in range(0,5):
            print(arr[x])


2D Array Indexing
         0   1   2
    0   10  20  30
    1   12  14  16
    2   50  60  70

        arr = np.array([ [10,20,30], [12,14,16],  [50,60,70]  ])
        print(arr[0][0])   # 10
        print(arr[0][1])   # 20
        print(arr[0][2])   # 30

        print(arr[1][0])   # 12
        print(arr[1][1])   # 14
        print(arr[1][2])   # 16

        print(arr[2][0])   # 50
        print(arr[2][1])   # 60
        print(arr[2][2])   # 70


        for x in range(0,3):
            for y in range(0,3):
                print(arr[x][y])


Interview Questions
Q1. What does NumPy stand for?

Answer: Numerical Python

Q2. Why is NumPy faster than Python Lists?

Answer: NumPy stores data efficiently in memory and performs vectorized operations.

Q3. What is an Array?

Answer: A collection of elements stored in a single NumPy object.

Q4. What is a 2D Array?

Answer: An array containing rows and columns (matrix).

Q5. What is indexing?

Answer: Accessing elements using position numbers.

Create this matrix:

[
 [1,2,3],
 [4,5,6],
 [7,8,9]
]

Print:

1
5
9

using indexing.


Summary
    Today we learned:
        What is NumPy
        Why NumPy is used in Data Science
        Importing NumPy
        Creating Arrays
        1D Arrays
        2D Arrays (Matrix)
        Indexing in 1D Arrays
        Indexing in 2D Arrays
        Traversing Arrays using Loops