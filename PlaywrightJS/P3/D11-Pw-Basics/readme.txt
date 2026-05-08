Learning Objectives
    Browser Contexts
    Multiple Pages
    Handling Chromium, Firefox and Webkit

    Understand and implement browser contexts for isolated sessions.
    Work with multiple pages/tabs in a single browser instance
    Run Playwright test across Chromium, Firefox, and Webkit


Part 1 - Browser Contexts ? [ new incognito window ]
    What is Browser Context?
        isolated session within same browser instance   
            different users to be logged in at the same time
            tests run faster and in parallel
            avoiding launching a new browser for each test

    Creating a Browser Context : 
    standalone Node.js script uses Playwright to open a Chrome, navigate to a website, 
    and then close the browser

Problem Statement 1: Playwright Browser Context Automation
    Create a Node.js application using the Playwright library to automate a Chromium browser. The application should launch the browser in headless mode, create an isolated browser context, open a new page, navigate to a specified website (https://google.com
    ), and then properly close the browser instance.

    Requirements:
        Use Node.js and Playwright.
        Launch the Chromium browser in headless mode.
        Create a new browser context to ensure session isolation.
        Open a new page within the context.
        Navigate to https://google.com
        Close the browser after the page loads.

    Expected Outcome:
        The script runs without errors.
        The browser navigates to Google successfully.
        The browser closes automatically after execution.


        Create a new project folder
            mkdir playwright-demo
            cd playwright-demo

        Initialize a Node.js project
            In VS Code terminal:

            npm init -y
            This creates a package.json.

        Install Playwright
            npm install playwright
            
            [This installs...]
                Playwright library
                
        Install browsers:
            npx playwright install
            
            This installs:
 
                Chromium, Firefox, WebKit browsers
                No extra browser install needed.

            Create your script file
                Create a new file:browsercontext.js
                    const { chromium } = require('playwright');

                    (async () => {
                        const browser = await chromium.launch({
                            headless: false,
                            slowMo: 1000
                        });

                        const context = await browser.newContext();
                        const page = await context.newPage();

                        await page.goto('https://google.com');
                        await page.waitForTimeout(3000);

                        await browser.close();
                    })();

                Run in Terminal:
                    node browsercontext.js
                    [ will open UI ]

    Difference Between Playwright Node Script and Playwright Test Runner
        Playwright Node Script (node file.js)
            What it is
                A plain Node.js script
                You directly control browser actions
                No built-in test framework

            Example
                node browsercontext.js

            Characteristics
                Uses require('playwright')
                Manual control of browser lifecycle
                No assertions unless you write them
                No automatic reports
                No retries, no parallel execution

            Output
                Console logs only
                Exit code 0 = success
                Exit code 1 = failure

            Use cases
                Learning Playwright basics
                Browser automation scripts
                Web scraping
                Proof-of-concept
                One-off tasks

        Playwright Test Runner (npx playwright test)
            What it is
                Full-featured testing framework
                Built-in test runner by Playwright
                Similar to Jest / Mocha but faster

            Example
                npx playwright test

            Characteristics
                Uses @playwright/test
                Automatic browser handling
                Built-in assertions
                Generates HTML reports
                Supports retries, parallel runs, CI

            Output
                Terminal test summary
                HTML report
                Screenshots, videos, traces (on failure)     

            Code:

            const { test, expect } = require('@playwright/test');

            test('Open Google', async ({ page }) => {
                await page.goto('https://google.com');
                await expect(page).toHaveTitle(/Google/);
            });
           
           npm init -y

           npm install -D @playwright/test
           npx playwright install

           npx playwright test
