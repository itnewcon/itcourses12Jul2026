Day 1 – Introduction to TypeScript

Learning Objectives
    Understand What TS is
    Know why PW prefers TS
    Create TS Project
    Write and run first TS program

Part 1: What is TS ?
    TS is JS with rules
    JS lets anything run. TS checks mistakes before running.

    let age = "ten";

    TS says NO - age should be a number

    Why Corporate use TS with PW ?
        Compile-time error checking
        Auto-suggestions in IDE
        Safer automation frameworks
        Easy mantainance in large projects

Part 2: Environment Setup
    Step 1: 
        1. Install Required Software
            node -v
            npm -v
    
        2. Install VSCode
            Install Extensions:
                TypeScript
                ESLint
                Prettier

    Step 2: Create Project Folder
        press ctr + `  will open terminal

        make sure you are in project workspace there you create a new project folder

        cd Day1
        mkdir code
        cd code

Part 3: Create TS Project
        PS C:\vat\StudentsWorkspace\courses\PW TS> cd .\Notes\Day1\prj\
        PS C:\vat\StudentsWorkspace\courses\PW TS\Notes\Day1\prj> 
        
        Step 3:make sure this is project directory in terminal

            initialize node project
            npm init -y  [ creates  package.json ]

        Step 4: Install TS
            npm install typescript --save-dev

            check version:
                npx tsc --version
        
        Step 5: Create TS Configurations
            npx tsc --init  [ creates tsconfig.json ]
                Example: 
                    PS C:\vat\StudentsWorkspace\courses\PW TS\Notes\Day1\prj> npx tsc --version
                    Version 5.9.3

                Example: 
                    PS C:\vat\StudentsWorkspace\courses\PW TS\Notes\Day1\prj> npx tsc --init
                    Created a new tsconfig.json

            TS uses this file to compile
            controls strictness and output

        Step 6: Project Structure
            prj/
                src/
                    index.ts
                dist   [ final version of code goes here ]
                package.json
                tsconfig.json

            create folders manually - src and dist


Part 4: First TS Program
        Step 7: Write Code src/index.ts
            let username: string = "vishal";
            let age: number = 10;
            let isTrainer: boolean = true;

            console.log("Name: ", username);
            console.log("Age:",age);
            console.log("Trainer: ",isTrainer);

        Step 8: Compile TS -> JS

            npx tsc [ output generated in dist/index.js ]
                Example:
                    PS C:\vat\StudentsWorkspace\courses\PW TS\Notes\Day1\prj> npx tsc

            Browser and Node Understand JS
            TS must be compiled


            if it doesn't create dist/index.js
                then open tsconfig.json
                        "rootDir": "./src",
                        "outDir": "./dist",

        Step 9: Run the program
            node dist/index.js

            Example:
                PS C:\vat\StudentsWorkspace\courses\PW TS\Notes\Day1\prj> node .\dist\index.js      
                Name:  vishal
                Age: 10
                Trainer:  true
                            
