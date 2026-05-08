Learning Objectives:
    Understand basic JavaScript syntax
    Work with variables, data types, and operators
    Use conditions in real programs
    Run JavaScript inside browser and Node.js
    Build your own mini calculator using functions


What is JavaScript?
    High-level, interpreted language - line by line execution
    Makes web pages interactive
    Runs in browser and outside browser using Node.js

Where JS is Used?
    Websites (validations, buttons, forms)
    Automation testing
    Backend (Node.js)
    Chatbots, APIs, tools

Compiler vs Interpreter
    Compiler → whole code → machine code
    Interpreter → line by line execution

JavaScript Engine
    V8 engine (Google Chrome)
    Converts JS → machine code

Node.js
    Run JS outside browser
    Built on V8

Browser Console:
    Open Chrome
    Press F12 → Console
    Type:
        console.log("Hello everyone");  

Node.js REPL: [ read evaluate print loop ]
    node
    > console.log("Hello JS!");              

VS Code Execution:
    // hello.js
        console.log("Hello everyone");

    Run:
        node hello.js

Core JS Concepts
    Data Types
        let age = 30;   // NUMBER variable
        let name = "John"; // String
        let isActive = true; // Boolean
        let x = null;
        let y;

Type Checking
    console.log(typeof age);        

Type Coercion (Important)
    console.log("5" + 3); // 53
    console.log("5" - 3); // 2
    console.log(true + 1); // 2    

    JavaScript automatically converts types → loosely typed language

== vs ===
    console.log("5" == 5);   // true
    console.log("5" === 5);  // false    

Conditionals
    Example:
        let marks = 75;

        if(marks > 90){
            console.log("Excellent");
        }
        else if(marks > 60){
            console.log("Good");
        }
        else{
            console.log("Needs Improvement");
        }    

Logical Operators
    console.log(10 > 5 && 3 < 5); // true        


PART 4: Variables + Operators
    Variables
        var x = 10;
        let y = 20;
        const z = 30;

    Example
        let num = 10;
        num = 20; // allowed
        let num = "Twenty"; // not allowed redeclare


        const pi = 3.14;
        // pi = 5;

Operators
    Arithmetic:
        let a = 10, b = 5;

        console.log(a + b);
        console.log(a - b);
        console.log(a * b);
        console.log(a / b);

    Comparison:
        console.log(a > b);
        console.log(a == b);

    Logical:
        console.log(true && false);   // false
        console.log(true || false);   // true





