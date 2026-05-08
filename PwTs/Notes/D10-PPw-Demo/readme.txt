Preparing for Playwright

Before becoming confident in Pw automation, we must understand the environment

Today we will:
    Recap Node and NPM
    Create Pw + Ts Project
    Understand folder structure
    Run our first test

Learning Objectives
    Understand Node.js basics
    Understand npm and package.json
    Install Playwright properly
    Understand project structure
    Run first automation test

Node + NPM
    What is Node.js ?
        Node.js is a JS runtime that allows us to run JS outside the browser.
        Playwright runs on Node.js

        Check  Node Installation
            node -v
            npm -v

            if not installed -> download from official website.

    What is NPM ?
        NPM = Node Package Manager
            Used to:
                Install libraries
                manage dependencies
                run scripts

            Example:
                npm init -y   [package.json]   
                npm install typescript ts-node @type/node --save-dev

    What is package.json ?
        It stores:  
            project name
            dependencies
            scripts
            version info

            {
                "name":"playwright-project",
                "dependencies":{
                    "@playwright/test:"^1.0.0"
                }
            }

Creating Playwright + TypeScript Project
    > npm init playwrightt@latest

        this installs
            Playwright with TypeScript

Create Folder
    VSCode -> Create New Folder = pw-training
    Open folder in VSCode

Open Terminal
    if you are not in your project folder then change to project folder

    Example:
        PS C:\vat\SW\CO\PwTs> cd .\Notes\D10-PPw\pwtraining\
        PS C:\vat\SW\CO\PwTs\Notes\D10-PPw\pwtraining> 

S3 - Initialize Playwright
    > npm init playwright@latest

    Choose:
        TypeScript
        tests folder default
        GitHub Actions -> No
        Install browsers -> Yes

    Example:
        PS C:\vat\SW\CO\PwTs\Notes\D10-PPw\pwtraining> npm init playwright@latest

        > pwtraining@1.0.0 npx
        > create-playwright

        Getting started with writing end-to-end tests with Playwright:
        Initializing project in '.'
        √ Do you want to use TypeScript or JavaScript? · TypeScript
        √ Where to put your end-to-end tests? · tests
        √ Add a GitHub Actions workflow? (Y/n) · false
        √ Install Playwright browsers (can be done manually via 'npx playwright install')? (Y/n) · true


What Gets Installed ?
    After Setup :
        project/
            tests/
                example.spec.ts
            playwright.config.ts
            package.json
            node_modules/

    playwright.config.ts
        Controls:
            Base URL
            Browser
            Headless mode
            Parallel execution
            Reporter

    
    tests/example.spec.ts
        sample test file
    

Understanding Playwright Folder Structure
    Basic Structure
        project-root/
        │
        ├── tests/
        ├── playwright.config.ts
        ├── package.json        

    Professional Structure
        project-root/
        │
        ├── tests/
        │     login.spec.ts
        │
        ├── pages/
        │     LoginPage.ts
        │     BasePage.ts
        │
        ├── utils/
        │     testData.ts
        │
        ├── playwright.config.ts
        ├── package.json

    Why Separate Folders ?
        tests -> only test casese
        pages -> page object model
        utils -> helpers and test data
        config-> environment settings

        clean structure = Scalable framework
    
Running First Test
    Run All Tests
        npx playwright test

    Run Specific File
        npx playwright test tests\example.spec.ts

    Run in Headed Mode
        npx playwright test --headed

        Browser opens visibly

    Open Report
        npx playwright show-report


Create Your Own First Test
    tests/google.spec.ts

    import {test, expect} from '@playwright/test'

    test('Open Google page and Check Title', async ({page})=>{  
       await page.goto("https://www.google.com");
       await expect(page).toHaveTitle(/Google/);
    });

    Run:
        PS C:\vat\SW\CO\PwTs\Notes\D10-PPw\pwtraining> npx playwright test tests/google.spec.ts
            Running 3 tests using 2 workers
            3 passed (28.6s)

            To open last HTML report run:

            npx playwright show-report

        PS C:\vat\SW\CO\PwTs\Notes\D10-PPw\pwtraining> npx playwright test tests/google.spec.ts --headed

What Happens When You Run a Test?
    Execution flow:
        Playwright reads config
        Launches browser
        Creates new context
        Opens page
        Executes test
        Generates report    

Interview Questions
    Why is Node required for Playwright?
    What is package.json?
    What is playwright.config.ts used for?
    How do you run tests in headed mode?
    How do you run specific test file?        