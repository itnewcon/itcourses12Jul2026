OOP in Dart

What is OOP ?
Why OOP is important in Flutter
Class and Object
Constructor
Named Constructor
Inheritance
Method Overriding
Abstract Class
Encapsulation


Part 1 - Introduction To OOP 

    We learned Dart Basics
    We learn OOP, without OOP you can not build real apps.

    Flutter is completely based on OOP.

    What is OOP ?
        OOP = Object Oriented Programming
        We create:
            Classes
            Objects
            Properties
            Methods

        Instead of writing everything inside main().

    Why OOP is Important in Flutter?
        Because:
            Every screen is a class
            Every model is a class
            Every service is a class
            Every API handler is a class
            If OOP is weak → Flutter will be difficult.

Part 2 - Class and Object
    A blueprint or template.
    Student is a blueprint.
    Actual student Rahul is an object.   

    Practical - Create First Class

    class Student{
        String name = "";
        int age = 0;

        void display()
        {
            print("Name: $name");
            print("Age: $age");
        }
    }         

    Create Object
        void main() {
            Student s1 = Student();

            s1.name = "Rahul";
            s1.age = 20;

            s1.display();

            Student s2 = Student();

            s2.name = "Vijay";
            s2.age = 21;

            s2.display();
        }
                        
        Student → Class
        s1 → Object
        name, age → Properties
        display() → Method

Part 3 - Constructor
    What is Constructor?
        A special function that runs automatically when object is created.
    
    Example – Default Constructor
        class Student {
            String name;
            int age;

            // this.name means assign class variable
            Student(this.name, this.age);

            void display() {
                print("Name: $name");
                print("Age: $age");
            }
        }

        void main() {
            Student s1 = Student("Vishal", 25);
            s1.display();
        }

Part 4 - Named Constructor
    Why named constructor ?
        When we want multiple ways to create object

        class Student {
            String name;
            int age;

            // this.name means assign class variable
            Student(this.name, this.age);
            Student.topper(this.name) : marks = 100;
            void display() {
                print("Name: $name");
                print("Age: $age");
            }
        }

        void main() {
            Student s1 = Student("Rahul", 85);
            Student s2 = Student.topper("Anjali");

            s1.display();
            s2.display();
        }

Part 5 - Inheritance
What is Inheritance
    Child class can reuse parent class properties and methods

    class Child extends Parent


    class Person{
        String name;

        Person(this.name);

        void display(){
            print("Name: $name");
        }
    }

    class Student extends Person {
        int marks;

        Student(String name, this.marks): super(name);

        void showMarks(){
            print("Marks: $marks");
        }
    }


    void main()
    {
        Student s = Student("Rahul", 90);
        s.display();
        s.showMarks();
    }


Part 6 - Method Overriding
    What is Overriding ?
        Child class changes parent method behavior. 

        class Animal
        {
            void sound()
            {
                print("Animal makes sound");
            }
        }           

        class Dog extends Animal
        {
            @override
            void sound()
            {
                print("Dog Barks");
            }
        }

        void main() {
            Dog d = Dog();
            d.sound();
        }

        @override - redefine in child class @override is good practice.

Part 7 - Abstract Class
    A class that cannot create object.

    Used for design.
    Abstract class forces child to implement method.

    abstract class Shape{
        void area();
    }

    class Circle extends Shape{
        double radius;

        Circle(this.radius);

        @override
        void area()
        {
            print("Area: ${3.14 * radius * radius}");
        }
    }

    void main() {
        Circle c = Circle(5);
        c.area();
    }

Part 8 - Encapsulation
    What is Encapsulation
    
    Hiding internal data.

    In Dart, use _ (underscore).

    class BankAccount
    {
        double _balance = 0;

        void deposit(double amount)
        {
            _balance += amount;
        }

        double getBalance()
        {
            return _balance;
        }
    }

    _balance is private

    Cannot access directly outside file

    void main() {
        BankAccount c = BankAccount();
       
        c.deposit(100000);
        print("Your Balance is : ${ c.getBalance() }" );
    }

ASSIGNMENTS

    1. Create Car class with:
        brand
        speed
        start()
        stop()

    2. Create Employee → Manager (Inheritance)

    3. Create abstract Payment class
        Cash
        Card    