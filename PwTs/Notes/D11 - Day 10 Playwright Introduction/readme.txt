
Day 10: Playwright Introduction

Part 0 - Intro
    “Until now we prepared the environment and understood testing concepts.
    Today we officially start working with Playwright."

    Playwright is one of the most powerful modern automation framework used today.

    Playwright architecture
    Why playwright is better than other tools
    Playwright Test Runner
    Writing our first Playwright TypeScript test

    Learning Objectives
        Understand Playwright architecture
        Know why companies prefer Playwright
        Understand Playwright Test Runner
        Write and run first playwright test in TS


    What is Playwright?

    Playwright is a modern end-to-end automation framework developed by Microsoft.

    It supports automation for:
        • Chromium
        • Firefox
        • WebKit

    It allows testing of:
        • Web applications
        • APIs [ server sends you data https://example.com/getusers/ ]
        • Mobile web apps [ Appium ]

    Playwright Architecture
        Understanding architecture helps you know how automation works internally


    High Level Architecture
        Test Script (TypeScript)   -> We write test scripts in TypeScript
                │
                ▼
        Playwright Test Runner      -> Test Runner executes tests
                │
                ▼
        Playwright API              -> Playwright API communicates with browsers
                │
                ▼
        Browser Engines             -> Browser executes actions and results are returned
        (Chromium / Firefox / WebKit)    


    Note:
        Playwright does not use Selenium WebDriver architecture.
        It communicates directly with browser engines.
        This makes it faster and more reliable

Part 1 - Why Playwright over Selenium and Cypress
    Automation engineers must understand tool comparison.

    Comparison
    Feature	            Playwright	    Selenium	    Cypress
    Speed	            Very Fast	    Medium	        Fast
    Browser 	        C, F, W	        Many	        Limited
    ParallelExecution	Built-in	    Needs setup	    Limited
    Auto waiting	    Yes	            No	            Partial
    Multiple tabs	    Yes	            Yes	            Limited
    Mobile testing	    Yes	            Limited 	    No


    Why companies prefer Playwright
        Auto-wait for elements
        Faster execution
        Built-in reporting
        Parallel testing
        Multiple browser support
        
    Playwright Test Runner:
        npm install -D @playwright/test
        
        Playwright includes its own test framework.    

        test( 'Basic Test - Checking Title Google', async ({page}) => {
            await page.goto("https://google.com");
            await expect(page).toHaveTitle(/Google/);
        });

        Components
        Component	    Purpose
        test()	        Defines test case
        page	        Browser tab
        expect()	    Assertion

Part 2 - First Playwright TS Test
    Step 1 : Create File
        first-test.spec.ts

    Step 2 : Write Test
        test( 'Basic Test - Checking Title Google', async ({page}) => {
            // open website
            await page.goto("https://google.com");

            // check title
            await expect(page).toHaveTitle(/Google/);
        });


        Explain:
            test()
                Defines the test case.
                Example:
                    test('Open example website', async () => {})

            page

                Represents the browser tab.

                Examples:
                    page.goto()
                    page.click()
                    page.fill()    

            expect()
                Used to validate expected result.

                Example:
                    await expect(page).toHaveTitle()  

        Run the Test

            Open terminal in VS Code:
                npx playwright test   

                Run specific tests: 
                    npx playwright test tests\first-test.spec.ts

                Run in headed mode
                    npx playwright test --headed
                Browser will open visibly.

                View Report
                    npx playwright show-report


        What Happens During Execution?
            Test Runner starts
            Browser launches
            Page opens
            Actions executed
            Assertions validated
            Report generated

    Real Industry Usage

    Companies use Playwright for:
        • Regression testing
        • UI automation
        • API testing
        • CI/CD pipelines
        • Cross-browser testing

Create a project using following commands:
    npx init -y
    npx install -D @playwright/test
    npx playwright install
    npx playwright test        

What is Playwright?
Who developed Playwright?    
What browsers does Playwright support?
Why is Playwright faster than Selenium?
What is Playwright Test Runner?

Today we officially started Playwright automation.
You learned how playwright works internally and how to write your first TS automation test.

In the next sessions we will move deeper into:
    • Locators
    • Actions (click, fill, select)
    • Waiting strategies
    • Page Object Model