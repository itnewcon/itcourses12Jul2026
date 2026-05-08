OOP Basics (Object-Oriented Programming)

Learning Objectives
    Understand OOP
    Learn Class and Object concepts
    Understand Constructor (init)
    Learn Inheritance (Parent-Child relationship)
    Build a  real-world program using Bank Account class

So far we have written programs using:
    Variables
    Functions
    Data Structures

    But in real-world software development, programs are much larger and more complex

    To manage this complexity, we use a programming approach called Object-Oriented Programming

    OOP helps us organize code using real-world concepts (objects)

    So today we will learn:
        Class
        Object
        Constructor
        Inheritance
    
What is a Class?
    A class is a blueprint or template.
    It defines:
        color
        model
        speed

    class ClassName:
        pass

What is an Object ?
    if class = Car
    then Object = BMW, AUDI, Tesla, Tata


    class Student:
        name = "Rahul"
        age = 20

    s1 = Student()
    print(s1.name)
    print(s1.age)

    s2 = Student()
    print(s1.name)
    print(s1.age)    

Constructor (init)
    A Constructor is a special function that runs automatically when an object is created

    def __init__(self, parameters):


    s1
    ----------------
        name: rahul
        age: 20
    ----------------

    s2
    ----------------
        name: John
        age: 30
    ----------------    
    Example:
        class Student:
            def __init__(self, name, age):
                self.name = name
                self.age = age



        s1 = Student("Rahul",20)
        print(s1.name)
        print(s1.age)  

        s2 = Student("John",30)
        print(s1.name)
        print(s1.age)   

        The constructor initializes the object with values

Inheritance
    Inheritance allows one class to inherit properties from another class.

    Parent -> Animal
    Child -> Dog       

    Dog inherits properties of Animal

    
    Example:

        class Animal:
            def speak(self):
                print("Animal makes sound")
            
        class Dog(Animal):
            def bark(self):
                print("Dog barks... Bow bow")

        d = Dog()
        d.speak()
        d.bark()

        Dog class can use methods from Animal class


Practical – Bank Account Class    
    bank_account.py    

    class BankAccount:
        def __init__(self, name, balance):
            self.name = name
            self.balance = balance

        def deposit(self, amount):
            self.balance += amount
            print("Amount Deposited:", amount)                


        def withdraw(self, amount):
            if amount <= self.balance:
                self.balance -= amount
                print("Amount Withdrawn:", amount)
            else:
                print("Insufficient Balance")

        def display(self):
            print("Account Holder:", self.name)
            print("Balance:", self.balance)


    acc1 = BankAccount("Rahul", 1000)

    acc1.deposit(500)
    acc1.withdraw(300)
    acc1.display()

OOP is used in almost every software system:

    Examples:

    • Banking systems
    • E-commerce platforms
    • Mobile applications
    • Game development