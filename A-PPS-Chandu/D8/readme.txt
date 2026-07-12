Lists in Python

Learning Goal:
     Learn how to store, manage, and process multiple values using python lists.

Understand what a list is
Create and modify lists
Access elements using indexing
Traverse lists using loops
Use common list methods
Build real-world applications using list



mark1=80
mark2=75
mark3=90


Lists allow  us to store multiple values in a single variable

What is a List ?
    A list is a collection of multiple items stored in a single variable

    ordered
    mutable ( changed )
    allow duplicate values

Creating Lists
                0        1        2       3        4
    students = ["Rahul", "Priya", "Amit", "Sneha", "Manisha"]
    print(students)
    print(students[2])
    print(students[-3])
    print(students[1,4])  4th is excluded  Priya, Amit, Sneha


    students[2] = "Suresh"
    print(students)

Concatenation
    list1 = [1,2]
    list2 = [3,4]

    print(list1 + list2)


Repetation
    num = [3,4] * 10
    print(num)  3 4 3 4 ...

fruits = ["Apple", "Mango", "Banana"]
print( "Mango" in fruits )   # True



append()
    Adds item at the end.

        students = ["Rahul", "Priya"]
        students.append("Amit")

        print(students)

insert()
    Insert item at specific position.
        students.insert(1, "Sneha")
        print(students)

remove()
    Removes item by value.

        students.remove("Priya")
        print(students)


pop()
    Removes by index.

    students.pop(1)
    print(students)


sort()
    numbers = [50,20,10,40]
    numbers.sort()
    print(numbers)

reverse()
    numbers.reverse()  # Sai  ,  iaS
    print(numbers)

len()
    print(len(numbers))  # 3

sum()
    marks = [80,70,90]
    print(sum(marks))

max()
    print(max(marks))  # 90
    print(min(marks))  # 70
    
Find if the string is palindrome

aba - palindrome
jahaj


List Traversal
    students = ["Rahul", "Priya", "Amit"]

    for x in students:
        print(x)


    OR

    l = len(students)
    for x in range(l):
        print(students[x])


Shopping Cart
    Create a Shopping Cart Application
        Add 5 products
        Display all products
        Display total products added
        Menu Driven
        1. Add
        2. Display All
        3. Remove
        4. Total Products



cart = []

def addtocart():
    item = input("Enter item:")
    cart.append(item)

while True:

    print("1: Add")
    print("2: Display Total items")

    ch = int(input("Enter choice: "))

    if ch == 1:
        addtocart()
    elif ch == 2:
        ??

    else:
        ??



    print("Do you want to continue ?")
    option = input("Enter choice:(yes/no)")

    if option == 'y':
        break
        







