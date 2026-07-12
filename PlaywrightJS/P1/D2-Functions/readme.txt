Functions, Arrays and Object - real building blocks in JS
    Write reusable Functions
    Store multiple values in Arrays
    organize data in objects

Functions - help us write clean, reusable, and maintainable code

    Example 1 - function prints Hello...
        function greet(name)
        {
            return "Hello, "+name;
        }
        console.log( greet("Sujeet") );

    Example 2 - addition function
        function add(a,b)
        {
            return a+b;
        }

        console.log( add(5,3) );

        Run in Terminal:
        PS C:\vat\StudentsWorkspace\ALL - Playwright JS> cd .\D2-Functions\code\
        PS C:\vat\StudentsWorkspace\ALL - Playwright JS\D2-Functions\code> node .\fun.js
        8


Function Expression - we store a function inside a variable
It’s useful when passing functions around as values

    const add = function(a,b){
        return a+b;
    }

    console.log( add(5,3) );

    Task: Write a program which gives us the following output
    Output:
        Addition of 5 and 3 is 8
        Subtractions of 5 and 3 is 2
        Multiplication of 5 and 3 is 15
        Division of 5 and 3 is 1.6



Arrow Function
     Arrow functions are short-hand syntax.
     Arrow functions are great for simple, one-liner tasks

    Example 1: Simple Math Operation


        const mul = (a,b) => a * b
        console.log(mul(5,3)); // output 15


        const add = (a,b) => a + b
        console.log( add(2,3) )  // output 5

    Example 2: Arrow Function with Array map()
        const numbers = [1,2,3,4];
     2,4,6,8   const dbl = numbers.map( x => x * 2 );
        console.log(dbl);
        const tpl = numbers.map( x => x * 3 );
        const add10 = numbers.map( x => x + 10 );

    Example 3: No Parameters
        const greet = () => console.log("Hello World");
        greet();

    Task:
        Write a function isEven(number)  that returns true if the number is even, false otherwise.
        Regular Function
        Convert it into Function Expression
        Convert it into an arrow function.











