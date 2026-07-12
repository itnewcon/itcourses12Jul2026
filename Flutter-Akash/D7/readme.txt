Object-Oriented Programming (OOP) Fundamentals in Dart

Learning Goal:
Understand the concept of Object-Oriented Programming (OOP).
Create and use Classes and Objects in Dart.
Understand Constructors and their purpose.
Create and call Methods.
Use the this keyword to refer to current object properties.
Build simple real-world applications using OOP concepts.
Understand why Flutter is built using Object-Oriented Programming.


we have learned:

Variables
Data Types
Control Statements
Functions
Lists
Sets
Maps

Today, we are entering one of the most important topics in programming:

Object-Oriented Programming (OOP)

Flutter itself is built using Object-Oriented Programming.

Every widget you use—such as Text, Container, Scaffold, or MaterialApp
—is actually a class.


What is Object-Oriented Programming?
Definition
Object-Oriented Programming (OOP) is a programming approach where we organize our code using Classes and Objects.
Instead of writing everything in one place, we divide our program into small, reusable components.



What is a Class?
Definition

A Class is a blueprint or template used to create objects.

Think of it as a design or plan.




A building blueprint is not a building.
    It only describes:
        Number of rooms
        Number of floors
        Design

    Using that blueprint, many buildings can be constructed.

    class Student { }

    Here we created a class named Student.

    Currently, it doesn't contain anything.


What is an Object?
    Definition
        An Object is a real instance of a class.
        If a Class is the blueprint,
        an Object is the actual building.


    class Student { } 
    void main() 
    { 
        Student s1 = Student(); 
    }


    Student() creates an object.

    s1 stores that object.

    We can create many objects.

        Student s1 = Student();
        Student s2 = Student();
        Student s3 = Student();

    Each object is different.






Adding Properties

A class becomes useful when it stores data.

Example:

    class Student {

        String name = "Rahul";
        int age = 20;

    }

    void main() 
    { 
        Student s1 = Student(); 
        print(s1.name); 
        print(s1.age); 
    }




What is a Constructor?

A constructor is a special method that runs automatically when an object is created.

It is mainly used to initialize object data.

Example
    class Student {

        Student() {
            print("Constructor Called");
        }

    }

    void main() {

        Student s1 = Student();

    }




Parameterized Constructor

Instead of assigning fixed values, we can pass values while creating the object.

Example:

    class Student {

        String name;
        int age;

        Student(this.name, this.age);

    }

void main() {

    Student s1 = Student("Rahul", 20);

    print(s1.name);
    print(s1.age);

    Student s2 = Student("Sushil", 24);

    print(s2.name);
    print(s2.age);

}





Methods
Definition

A method is simply a function inside a class.

Methods define the behavior of an object.

Example
    class Student {

        String name;

        Student(this.name);

        void display() {
            print("Student Name: $name");
        }

    }

    void main() {

        Student s1 = Student("Rahul");
        s1.display();

    }









class Employee 
{ 
    String name; 
    double salary; 

    Employee(this.name, this.salary); 
    
    void display() { 
        print("Name: $name"); 
        print("Salary: $salary"); 
    } 
} 
    
    void main() { 
        Employee emp = Employee("Amit", 50000); 
        emp.display(); 
    }







