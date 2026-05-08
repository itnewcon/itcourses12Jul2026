Playwright Test Structure (Framework Design)

we learned TypeScript fundamentals and OOP
Today we connect everything and build a real Playwright automation structure.

Today you will understand:

    How Playwright test files work
    How folder structure should look
    How Page Objects are used
    How base classes are connected

    This is where you become an Automation Engineer.

Learning Objectives
    Understand Playwright test file structure
    Understand test() and expect()
    Understand fixtures
    Understand folder structure
    Connect Page Object classes with tests
    Run Playwright tests properly

What is Playwright?
    Playwright is a modern end-to-end browser automation framework.
    It supports:
        Chromium
        Firefox
        WebKit

        API Testing
        Parallel execution
        Built-in reporting

Part 2 - Default Playwright Project Structure
    npm init playwright@latest

    it creates:
    prj/
        tests/
            owntest.spec.ts
        playwright.config.ts
        pakcage.json
        node_modules/

    Professional Framework Structure
    project-root/
    │
    ├── tests/
    │     login.spec.ts
    │
    ├── pages/
    │     BasePage.ts
    │     LoginPage.ts
    │     DashboardPage.ts
    │
    ├── utils/
    │     testData.ts
    │
    ├── playwright.config.ts
    ├── package.json


Part 3 - Why This Structure?
    Folder	Purpose
    tests	Test cases only
    pages	Page Object classes
    utils	Test data / helpers
    config	Global settings

    Clean separation = maintainable framework.


Part 4 - How to Create Project in VSCode
    Step 1- Create Project Folder
    Step 2- Open terminal and switch to project directory

            PS C:\vat\SW\CO\PwTs> cd .\Notes\D6\prj\
            PS C:\vat\SW\CO\PwTs\Notes\D6\prj> npm init playwright@latest

            > npx
            > create-playwright

            Getting started with writing end-to-end tests with Playwright:
            Initializing project in '.'
            √ Do you want to use TypeScript or JavaScript? · TypeScript
            √ Where to put your end-to-end tests? · tests
            √ Add a GitHub Actions workflow? (Y/n) · false
            √ Install Playwright browsers (can be done manually via 'npx playwright install')? (Y/n) · true
            Initializing NPM project (npm init -y)…
            Wrote to C:\vat\SW\CO\PwTs\Notes\D6\prj\package.json:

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

    Step 3 - Project Structure Created

        You will now see:

            playwright-demo/
            │
            ├── tests/
            │     example.spec.ts
            │     login.spec.ts
            ├── playwright.config.ts
            ├── package.json
            └── node_modules/

            Your project is ready

    Step 4 - Run First Test

        In terminal:
            npx playwright test

        It will:
            Launch browser
            Run sample test
            Generate report

        Example:
            PS C:\vat\SW\CO\PwTs\Notes\D6\prj> npx playwright test
                Running 6 tests using 2 workers
                6 passed (1.2m)

                To open last HTML report run:

                npx playwright show-report

    Step 5 - Run in Headed Mode (See Browser)
            npx playwright test --headed

        Now browser will open visibly.

        Example:
            PS C:\vat\SW\CO\PwTs\Notes\D6\prj> npx playwright test --headed
                    Running 6 tests using 2 workers
                    6 passed (1.3m)

                    To open last HTML report run:

                    npx playwright show-report            


google.spec.js
import { test, expect } from '@playwright/test';

test('My First Test', async ({ page }) => {
  await page.goto('https://www.google.com');
  await expect(page).toHaveTitle(/Google/);
});                    