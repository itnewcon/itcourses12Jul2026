Python Data Structure

What are Data Structure
    Data Structure are ways to store and organize data, so we can use it efficiently.

List - Like a shopping List
Dictionary - Like a contact list ( Name-email-phone number)
Set - Unique items only ( roll number)
Tuple - fixed data ( coordinates )

1. List
    Ordered, Changeable, allows duplicates

    mylist.py
    fruits = ["Apple", "Mango", "Banana"]
              # 0        1         2

    fruits.append("Orange")
    print( fruits[0] )
    print(fruits)

    fruits.remove("Mango")
    print(fruits)

    fruits.insert(1, "Cherry")
    print(fruits)

    fruits.pop(2)
    print(fruits)

    fruits.sort()
    print(fruits)



Add Element to First Position
    insert()
        lst = [2, 3, 4]
        lst.insert(0, 1)
        print(lst)

    List Concatenation (+)
        lst = [ 3, 4]
        newlist = [1, 2] + lst
        print(newlist) 

        Creates new list
        Original list unchanged unless reassigned

    Unpacking (*)
        lst = [2, 3, 4]
        lst = [1, *lst]
        print(lst)   # [1, 2, 3, 4]

    pop(0) - Remove Element From First Position
        lst = [1, 2, 3, 4]
        removed = lst.pop(0)
        print(removed)  # 1
        print(lst)          

    del
        lst = [1, 2, 3, 4]
        del lst[0]
        print(lst)   # [2, 3, 4]            



Tuple
    Ordered, not changeable, allows duplicates

    colors = ("Red", "Green", "Blue")
    print(colors[1])


    mycolors = list(colors)
    mycolors.append("Orange")

    colors = tuple(mycolors)


Set
    Unordered, no duplicates

    numbers = {1, 2, 3, 3, 4}
    print(numbers)

    Unique values
    Membership checking

Dictionary
    Key - Value

    student = {
        "name":"ABC",
        "age":20,
        "course":"DA"
    }    

    print( student["course"] )
    print( student.keys() ) 
    print( student.values() )
    print( student.items() )

    # print all keys one by one
    for k in student.keys():
        print(k)

    # print all values one by one using key (k)
    for k in student.keys():
        print(student[k] )

    # print all values one by one
    for v in student.values():
        print(v)    

    # print all keys values one by one
    for k,v in student.items():
        print(k, "->",v)