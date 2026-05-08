By the end of today’s session, you will be able to:
    Create and use variables
    Understand different data types
    Write functions
    Use conditions like if-else
    Use loops to repeat tasks


Hands-On 1: Variables
    void main() {
        var name = "John";
        int age = 25;
        double price = 99.99;
        bool isActive = true;

        print(name);
        print(age);
        print(price);
        print(isActive);
    }

Hands-On 2: Function
    void greet() {
        print("Welcome to Dart!");
    }

    void main() {
        greet();
    }    

    Create a function that takes 2 numbers and prints their sum.



Hands-On 3: if-else
    void main() {
        int age = 18;

        if (age >= 18) {
            print("You can vote");
        } else {
            print("You cannot vote");
        }
    }

Multiple Conditions
    void main() {
        int marks = 75;

        if (marks >= 90) {
            print("Grade A");
        } else if (marks >= 70) {
            print("Grade B");
        } else {
            print("Grade C");
        }
    }    

    Check if a number is even or odd    


Hands-On 4: for loop
    void main() {
        for (int i = 1; i <= 5; i++) {
            print(i);
        }
    }

while loop
    void main() {
        int i = 1;

        while (i <= 5) {
            print(i);
            i++;
        }
    }    

Exercise:
    Print numbers from 1 to 10
    Then print only even numbers    

Practice:
    Print your name 5 times using loop
    Create function to multiply 2 numbers
    Check largest of 2 numbers
    Print numbers from 10 to 1 (reverse)
    Check if number is positive or negative