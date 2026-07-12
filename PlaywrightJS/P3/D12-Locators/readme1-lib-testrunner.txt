Topic: Locators & Element Interaction
Learning Objectives
    1. Select elements using CSS, XPath, and Playwrights advanced locators
    2. Interact with elements using click, type, hover, and drag-and-drop
    3. Understand and debug common locator-related issues

What is a Locator?
    locator is how PW finds and interacts with a specific DOM element in page

Locator Strategies
    CSS Selectors
        await page.fill('input[name="email"]', 'abc@gmail.com');   // <input type="email" name="email"
        await page.fill( input[name="password"],'abc123')
        await page.click('button#login');       // <button id="login"

Create index.html
    <!DOCTYPE html>
    <html>
        <head>
            <title>Login Page</title>
        </head>
        <body>
            <h1>Login</h1>
            <form>
                <label>Email:
                    <input type="email" name="email" />
                </label>
                <br>
                <label>Password:
                    <input type="password" name="password" />
                </label>
                <br>
                <button id="login" type="submit">Login</button>
            </form>

        </body>
    </html>

example.js
    const { chromium } = require('playwright');

    (async () => {
        const browser = await chromium.launch({ headless: false });
        const page = await browser.newPage();

        await page.goto('http://127.0.0.1:5500/Day12-Locators/project/ind.html');

        await page.waitForTimeout(2000);

        await page.fill('input[name="email"]',"abc@gmail.com");
        await page.waitForTimeout(2000);

    
        await page.fill('input[name="password"]',"secure123");
        await page.waitForTimeout(2000);

        await page.click('button#login');

        //<input type="email" name="email" />
        //<input type="password" name="password" />
        //<button id="login" type="submit">Login</button>
        await browser.close();
    })();


    In Terminal:
        PS C:\vat\> cd .\Day12-Locators\code
        PS C:\vat\Day12-Locators\code>
        npm init -y
        npm install playwright 
        npx playwright install
        node test.js


Change to your project directory...

    PS C:\vat\StudentsWorkspace\ALL - Playwright JS\Day12-Locators\code> npm init -y
        Wrote to C:\vat\StudentsWorkspace\ALL - Playwright JS\Day12-Locators\code\package.json:

        {
        "name": "code",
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


    Install Playwright library
    PS C:\vat\StudentsWorkspace\ALL - Playwright JS\Day12-Locators\code> npm install playwright
        added 2 packages, and audited 3 packages in 11s
        found 0 vulnerabilities
        Install Browsers
    PS C:\vat\StudentsWorkspace\ALL - Playwright JS\Day12-Locators\code> npx playwright install

    Run
    PS C:\vat\StudentsWorkspace\ALL - Playwright JS\Day12-Locators\code> node .\test.js
            



make sure you are in a project folder
    Project Structure
        project
            index.html
            login.spec.js
            playwright.config.js


Goal:
    Opens a simple login page
    Fills in email and password
    Clicks the login button
    Asserts that the form was submitted

    Project
        html/
            index.html
        tests/
            login.spec.js
        playwright.config.js

    
    npm init -y
    npm install -D @playwright/test
    npx playwright install
    

    index.html
        <!DOCTYPE html>
        <html>
            <head>
                <title>Login Page</title>
            </head>
            <body>
                <h2>Login Form</h2>

                <form id="login-form" onsubmit="handleLogin(event)">
                    <label>Email:
                    <input type="email" name="email" />
                    </label><br><br>
                    <label>Password:
                    <input type="password" name="password" />
                    </label><br><br>
                    <button id="login" type="submit">Login</button>
                </form>

                <p id="message"></p>

                <script>
                    function handleLogin(event) {
                        event.preventDefault(); // prevent actual form submission
                        const messageEl = document.getElementById('message');
                        messageEl.textContent = 'Login successful';
                    }
                </script>
            </body>
        </html>

    login.spec.js
        const {test, expect} = require('@playwright/test');

        test( 'login form test selectors ' , async ({page})=>{
        
        await page.goto('http://127.0.0.1:5500/Day12-Locators/project-testrunner/index.html');
        await page.waitForSelector('form#login-form');

        await page.fill('input[name="email"]','Abc@gmail.com');
        await page.waitForTimeout(500);


        await page.fill('input[name="password"]','abc123');
        await page.waitForTimeout(500);

        await page.click('#login');
        await page.waitForTimeout(1000);

        const message = await page.locator('#message');
        await expect(message).toHaveText("Login Successful");

        await page.waitForTimeout(1000);

        } );        







        npm install -D @playwright/test [install playwright and setup test runner ]
        npx playwright install 
        npx playwright test
