Variables, Types & Operators

Yesterday we learned how to create and run a playwright project.

We will learn backbone of TS - variables and types.

locators-data-assertions - everything uses variables.

Variables in TypeScript
    A variable is a container that stores data

    let variablename: type = value;

Basic Data Types
    string
        let username: string = "admin";

        Used for:
            URLs
            Usernames
            Page titles

    number
        let age: number = 25;
        let price: number = 200.50;

        Used for: counts, prices, timeouts

    boolean
        let isLoggedIn: boolean = true;  <h1>Hello</h1>

        Used for:
            Conditions
            Flags
            Validation results

    any vs unknown
        any (avoid in real projects)
            let data: any = "playwright";
            data = 123;
            data = true;

        No type safety
        errors come at runtime

    unknown (safer)
        let value: unknown;
        value = "Hello";

        if( typeof value === "string"){
            console.log(value.toUpperCase());
        }

        unknown forces type checking before usage




Create Project Folder in VSCode
    Open VS Code → Terminal

        mkdir ts-calculator
        cd ts-calculator

    STEP 2: Initialize Node Project
            npm init -y

        This creates:

            package.json

    STEP 3: Install TypeScript & ts-node
            npm install typescript ts-node @types/node --save-dev

        Why?
            typescript → compile TS
            ts-node → run TS directly
            @types/node → Node support


    STEP 4: Create TypeScript Config
            npx tsc --init
        
        This creates:
            tsconfig.json

        You don’t need to edit it for now (beginner-friendly)

    STEP 5: Create Source File
        example.ts
            // Variables
            let num1: number = 20;
            let num2: number = 10;

            // Output
            console.log("Number 1:", num1);
            console.log("Number 2:", num2);


Example:
    PS C:\vat\StudentsWorkspace\courses\PwTs\Notes\Day2\prj> npm init -y
    Wrote to C:\vat\StudentsWorkspace\courses\PwTs\Notes\Day2\prj\package.json:

    {
    "name": "prj",
    "version": "1.0.0",
    "main": "index.js",
    "scripts": {
        "test": "echo \"Error: no test specified\" && exit 1"
    },
    "keywords": [],
    "author": "",
    "license": "ISC",
    "description": ""
    }



    PS C:\vat\StudentsWorkspace\courses\PwTs\Notes\Day2\prj> npm install typescript ts-node @types/node --save-dev

    added 20 packages, and audited 21 packages in 23s

    found 0 vulnerabilities
    PS C:\vat\StudentsWorkspace\courses\PwTs\Notes\Day2\prj> 
    PS C:\vat\StudentsWorkspace\courses\PwTs\Notes\Day2\prj> npx tsc --init

    Created a new tsconfig.json                                                                   
                                                                                            TS 
    You can learn more at https://aka.ms/tsconfig

Run using ts-node (recommended)
    PS C:\vat\StudentsWorkspace\courses\PwTs\Notes\Day2\prj> npx ts-node src\example.ts
    Number 1: 20
    Number 2: 10    


Run Using TypeScript Compiler
    Compile:
        npx tsc src\example.ts
        PS C:\vat\StudentsWorkspace\courses\PwTs\Notes\Day2\prj> npx tsc src\example.ts

    Run JS:
        node src\example.js


npx ts-node calculator.ts
    runs directly, no separate build step, compiles TS -> JS in memory then executes with Node.js

npx tsc calculator.ts
    compiles TS -> JS  
        calculator.ts → calculator.js

    Doesn't run the Code
    Turn TS into JS files

    node calculator.js













