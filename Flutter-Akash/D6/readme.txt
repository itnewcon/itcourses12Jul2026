Functions and Collections in Dart

    Understand what functions are and why they are used.
    Create and call functions in Dart.
    Work with parameters and return values.
    Use named and optional parameters.
    Understand Dart collections: Lists, Sets, and Maps.
    Build simple real-world console applications using functions and collections.
    Write clean, reusable, and organized Dart code.


SECTION 1: What is a Function?
    Definition
        A function is a reusable block of code that performs a specific task.
        Instead of writing the same code repeatedly, we write it once inside a function and call it whenever needed.

    Syntax
        returnType functionName() {
            // code
        }


    void greet() 
    { 
        print("Welcome to Flutter"); 
    } 
    
    void main() 
    { 
        greet(); 
    }

void means the function does not return any value.
greet() is the function name.
main() calls the function.




SECTION 2: Parameters
    What are Parameters?
        Parameters allow us to pass data into a function.
        Instead of hardcoding values, we can reuse the same function with different inputs.

    Example
        void greet(String name) {
            print("Welcome $name");
        }

        void main() {
            greet("Rahul");
            greet("Amit");
        }

    Output
        Welcome Rahul
        Welcome Amit

    Explain:
        The same function works for different people.


SECTION 3: Return Values

    Sometimes we want a function to calculate something and send the result back.
    This is called a return value.

    Example
    int add(int a, int b) {
        return a + b;
    }

    void main() {
        int result = add(10, 20);
        print(result);
    }
    Output
    30




Named Parameters
    Named parameters make function calls easier to understand.

Example
    void student({
        required String name,
        required int age,
    }) {
        print("Name: $name");
        print("Age: $age");
    }

    void main() {
        student(name: "Rahul", age: 20);
    }

    Output
    Name: Rahul
    Age: 20

Explain:

Here we clearly specify which value belongs to which parameter.




SECTION 5: Optional Parameters
    Optional parameters are not mandatory.
    If we don't provide them, the function still works.

    Example
    void welcome(String name, [String city = "Unknown"]) {
        print("Name: $name");
        print("City: $city");
    }

    void main() {
        welcome("Rahul");
        welcome("Amit", "Pune");
    }
    Output
        Name: Rahul
        City: Unknown

        Name: Amit
        City: Pune



Collections

    Often, we need to store multiple values.

    Instead of creating many variables, Dart provides Collections.

    There are three main collections:

        List
        Set
        Map


SECTION 7: List

    A List stores multiple values in order.

    Duplicates are allowed.

    Example
        void main() {
            List<String> students = [
                "Rahul",
                "Amit",
                "Priya",
                "Rahul"
            ];

            print(students);
            print(students[2]);
        }
    Output
    [Rahul, Amit, Priya]




SECTION 8: Set

    A Set stores unique values.
    Duplicates are automatically removed.

    Example
    void main() {
        Set<String> cities = {
            "Pune",
            "Mumbai",
            "Pune",
            "Delhi"
        };

        print(cities);
    }
    Output
    {Pune, Mumbai, Delhi}


SECTION 9: Map
    A Map stores data as Key → Value pairs.
    Example
        void main() {
            Map<String, String> student = {
                "Name": "Rahul",
                "Course": "Flutter",
                "City": "Nagpur"
            };

            print(student);
        }
    Output
        {Name: Rahul, Course: Flutter, City: Nagpur}

    Access a value:

    print(student["Name"]);

    Output

    Rahul
