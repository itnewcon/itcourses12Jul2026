Debugging and Reporting

Learning Objectives:
    Screenshots, videos, and logs Allure reports HTML reports


    Create Project
    Open Terminal

    Initialize project
        npm init -y

    Install 
        npm install -D @playwright/test

    Install Allure Reporter
        npm install --save-dev allure-playwright
        [ this is used for beautiful reports]

    Create HTML File
        index.html

    Run it on Web Server
        http://localhost:5500

        Verify page works

    Create test file
        Create folder : tests
        Inside it: Create login.spec.js

    Create Config File
        playwright.config.js

        screenshot: 'on',
        video: 'on',
        trace: 'retain-on-failure'


     reporter: [
            ['list'],
            ['html'],
            ['allure-playwright']
        ]
        console reports
        html report
        allure report
        

    Run Tests
        npx playwright test




1. Project Structure
    playwright-debug-demo/
    │
    ├── tests/
    │   └── login.spec.js
    ├── index.html
    ├── playwright.config.js
    ├── package.json
    ├── screenshots/
    ├── test-results/
    ├── allure-results/
    └── html-report/


2. package.json

    Create `package.json` (or run `npm init -y` and replace):
    {
        "name": "playwright-debug-demo",
        "version": "1.0.0",
        "scripts": {
            "test": "playwright test",
            "report": "playwright show-report",
            "allure:generate": "allure generate ./allure-results --clean -o ./allure-report",
            "allure:open": "allure open ./allure-report"
        },
        "devDependencies": {
            "@playwright/test": "^1.42.0",
            "allure-playwright": "^2.0.0",
            "playwright": "^1.42.0"
        }
    }


3. index.html (Test Application)
    <!DOCTYPE html>
    <html>
    <head>
    <title>Login Test</title>
    </head>
    <body>
            <h1>Login Form</h1>
            <form>
                <label>Username:</label>
                <input type="text" id="username"><br><br>
                
                <label>Password:</label>
                <input type="password" id="password"><br><br>
                
                <button id="loginBtn" type="button">Login</button>
                <p id="message"></p>
            </form>

            <script>
                document.getElementById('loginBtn').onclick = function () {
                const user = document.getElementById('username').value;
                const pass = document.getElementById('password').value;
                const message = document.getElementById('message');

                    if (user === 'admin' && pass === 'admin') {
                        message.innerText = 'Login successful!';
                    } else {
                        message.innerText = 'Invalid credentials';
                    }
                };
            </script>
        </body>
    </html>




4. Test File → `tests/login.spec.js`
    const { test, expect } = require('@playwright/test');

    test.describe('Login Form Tests', () => {

        test('Valid Login Test', async ({ page }) => {
            await page.goto('http://localhost:3000');

            console.log("Entering valid credentials");

            await page.fill('#username', 'admin');
            await page.fill('#password', 'admin');
            await page.click('#loginBtn');

            await expect(page.locator('#message')).toHaveText('Login successful!');

            // Screenshot
            await page.screenshot({ path: 'screenshots/success.png' });
        });

        test('Invalid Login Test', async ({ page }) => {
            await page.goto('http://localhost:3000');

            console.log("Entering invalid credentials");

            await page.fill('#username', 'wrong');
            await page.fill('#password', 'user');
            await page.click('#loginBtn');

            await expect(page.locator('#message')).toHaveText('Invalid credentials');

            // Screenshot
            await page.screenshot({ path: 'screenshots/failure.png' });
        });

    });




5. Config File → `playwright.config.js`
    const { defineConfig } = require('@playwright/test');

    module.exports = defineConfig({
    use: {
        headless: false, // change to true if needed
        screenshot: 'on',
        video: 'on',
        trace: 'retain-on-failure'
    },

    reporter: [
        ['list'],
        ['html', { outputFolder: 'html-report', open: 'never' }],
        ['allure-playwright']
    ],

    outputDir: 'test-results/',
    });


6. Step-by-Step Run

    Step 1: Install dependencies
        npm install
        npx playwright install

    Step 2: Start server
        npx serve .

        Keep this running
        App runs on:
            http://localhost:3000


 Step 3: Run tests

    Open new terminal:
        npm test

7. What You Will See
    test-results/
        * Videos
        * Traces
        * Screenshots

    screenshots/
        * success.png
        * failure.png

8. HTML Report

    npm run report


    Opens browser with:
        * Test results
        * Steps
        * Errors
        * Screenshots



9. Allure Report Setup
    Install Allure
        Set-ExecutionPolicy RemoteSigned -scope CurrentUser
        iwr -useb get.scoop.sh | iex
        scoop install allure

    Generate Report        
        allure generate ./allure-results --clean -o ./allure-report

    Open Report
        allure open ./allure-report


10. Debugging Features Included
    | Feature       | How                 |
    | Screenshot    | `page.screenshot()` |
    | Video         | config              |
    | Trace         | config              |
    | Logs          | `console.log()`     |
    | HTML Report   | built-in            |
    | Allure Report | plugin              |



Common Issues
    Port not working

    Make sure:
        npx serve .

    Module error
        npm install @playwright/test

    Allure not found
        Install via Scoop


Bonus Commands
    Run with UI visible:
        npx playwright test --headed

    Debug mode:
        npx playwright test --debug



