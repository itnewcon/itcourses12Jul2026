Dart Fundamentals
    
Part 1 - Variables in Dart
    Variable is a container used to store data
    int age = 25;

    int ? data type
    age ? variable name
    25 ? value

Types of Variables Declaration
    int age = 25;
    double price = 200.50;
    String name = "Vishal";
    bool isActive = true;

Using var
    var city = "Pune";

    Dart automatically detects the type.

Using final and const
    final country = "India";
    const pi = 3.14;

    final - Set once at runtime
    const - compile time constant

Data Types in Dart
    Numbers
        int marks = 90;
        double height = 5.9;
    
    String 
        String message = "Hello Dart";

    Boolean
        bool isLoggedIn = false;

    List 
        List<String> subjects = ["Math", "Science", "English"]
    
    Map
        Map<String, int> studentMarks =
        {
            "Math":90,
            "Science":85
        };

    
Functions in Dart
    What is a Function ?
        A block of code that performs a task

        void greet()
        {
            print("Welcome to Dart");
        }

        greet();

    Function with Parameters
        void greetUser(String name)
        {
            print("Hello $name");
        }

        greetUser("Ankita");

    
    Function with Return Value
        int add(int x, int y)
        {
            return x + y;
        }

        int ans = add(5,2);

    Null Safety
        Dart is null-safe

            By default, variables cannot be null
            String name = "Vishal";
            String name = null; // Error

        Allow Null using ?
            String? middleName;
            It can be null.


        Use ! (Force non-null)
        String? name;
        print(name!.length);


Practical 1 - Basic Dart Program
    main.dart    [ dart run main.dart ]

    void main()
    {
        String name="Vishal";
        int age = 30;
        print("Name:$name");
        print("Age:$age");
    }

Practical 2 - Console Calculator
    // importing input/output library
    // stdin ? takes input from keyboard

    import 'dart:io';

    // Exeuction starts from here
    void main()
    {
        print("Enter first number:");                   // ! -> Null safety operator
                                            // It tells Dart: “I am sure this value is not null.”
        int num1 = int.parse(stdin.readLineSync()!);   // takes user input from the console as a string
                                                // convert string to integer.
        print("Enter second number:");
        int num2 = int.parse(stdin.readLineSync()!); 

        int result = num1 + num2;

        print("Result: $result");

    }


Practical 3 - Student Data Logic Program
    Create Student Class

    class Student
    {
        String name;
        int marks;

        Student(this.name, this.marks);

        void display()
        {
            print("Name:$name");
            print("Marks:$marks");

        }

        String getGrade()
        {
            if(marks >= 90)
            {
                return "A";
            }else if(marks >=75 )
            {
                return "B";
            }else{
                return "C";
            }
        }


    }

    void main()
    {
        Student s1 = Student("Rahul",85);
        s1.display();
        print("Grade: ${s1.getGrade()}");
    }

Assignment for Students
    1. Create program to calculate:
        Total marks of 3 subjects
        Percentage
        Grade

    2. Create calculator using switch instead of if-else.
    3. Create List of students and print topper.    


After this session you can:
    Understand variables
    Use data types
    Write functions
    Understand null safety
    Build console apps
    Build logical programs