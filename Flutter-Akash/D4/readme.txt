Dart Fundamentals

Understand Dart programming language basics
Work with variables and data types
Use constants effectively
Apply operators in real programs
Understand input/output concepts in Dart
Use type inference (var, final, const)
Build simple console-based programs (Calculator, Student Info, Area Calculator)

Till now, we have understood:

What Flutter is
How Flutter projects are structured
How to create and run a Flutter application

Before building mobile applications using Flutter, we must learn the language behind it — Dart.

Dart is the programming language used by Flutter.

If Flutter is the body of an application, then Dart is the brain.

Without Dart, we cannot build logic, functionality, or real applications.

So today we will focus on building a strong foundation in Dart programming.


Dart is an object-oriented programming language developed by Google.
It is used to build:

    Mobile apps (Flutter)
    Web applications
    Server-side applications

Simple definition:
    Dart is the language used to write logic in Flutter apps.


ECTION 2: Variables in Dart
    What is a Variable?
        A variable is a container used to store data.

    Example in real life:
        A box storing clothes
        A bottle storing water

    In programming:
        A variable stores values like numbers, text, etc.

    Syntax:
        int age = 25;
        String name = "John";
        double price = 99.99;

    Explanation:
        int → integer numbers
        String → text
        double → decimal numbers


    Real Example:
        String studentName = "Amit";
        int rollNumber = 101;


SECTION 3: Data Types
    Dart supports several data types:
    1. int
        Whole numbers
        int marks = 85;
    
    2. double
        Decimal numbers
        double height = 5.9;
    
    3. String
        Text data
        String city = "Nagpur";
    
    4. bool
        True or False
        bool isPassed = true;
        
    5. dynamic
        Can hold any type
        dynamic value = 10;
        value = "Hello";



SECTION 4: Constants
    Constants are values that cannot be changed.
    
    final
        Value assigned once at runtime
        final name = "Flutter";
    
    const
        Compile-time constant
        const pi = 3.14;
    
    Difference:
    final	        const
    Runtime value	Compile-time value
    Flexible	    Strict




SECTION 5: Operators

Operators are used to perform calculations.

Arithmetic Operators:
    +  // Addition
    -  // Subtraction
    *  // Multiplication
    /  // Division
    %  // Modulus


    int a = 10;
    int b = 20;

    sum = a + b;
    print(sum);

    sub ?
    mul ?
    div ?

Input and Output
    In Dart console applications:

        Input is taken using stdin
        Output is printed using print()        


    import 'dart:io'; 
    void main() 
    { 
        print("Enter your name:"); 
        String? name = stdin.readLineSync(); 
        print("Hello $name"); 
    }


PROGRAM 1: Calculator Program
import 'dart:io';

void main() {
  print("Enter first number:");
  int a = int.parse(stdin.readLineSync()!);

  print("Enter second number:");
  int b = int.parse(stdin.readLineSync()!);

  print("Addition: ${a + b}");
  print("Subtraction: ${a - b}");
  print("Multiplication: ${a * b}");
  print("Division: ${a / b}");
}

PROGRAM 2: Student Information Program
import 'dart:io';

void main() {
  print("Enter Student Name:");
  String? name = stdin.readLineSync();

  print("Enter Roll Number:");
  int roll = int.parse(stdin.readLineSync()!);

  print("Enter Marks:");
  int marks = int.parse(stdin.readLineSync()!);

  print("----- Student Details -----");
  print("Name: $name");
  print("Roll Number: $roll");
  print("Marks: $marks");
}

PROGRAM 3: Area Calculation Program
import 'dart:io';

void main() {
  print("Enter length:");
  double length = double.parse(stdin.readLineSync()!);

  print("Enter width:");
  double width = double.parse(stdin.readLineSync()!);

  double area = length * width;

  print("Area of Rectangle: $area");
}


