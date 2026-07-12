Data-Driven Testing with Playwright Test Runner

We rarely test a feature with just one set of inputs.

valid users, invalid users, wrong passwords, edge cases, and more

DD solves this problem:
    separating test logic from test data
    running the same test multiple time with different input
    making tests scalable, reusable, and easier to maintain

We use Playwright Test Runner for DD testing.

    1. Parameterization
            Run the same test with multiple inputs

    2. Fixtures
            Reuse setup logic like browser/page

    3. Test Utils
            keep data and helpers outside test files
    
What you built:
    HTML app -> Simple login [html/login.html ] + dashboard [ html/dashboard.html ]
    Local server -> Serve the app like a real website
    Playwright setup -> Test runner configuration
    External test data -> Multiple login credentials
    Parameterized tests -> One test, many scenarios
    Assertions -> validate success and failure paths

    This how actual automation frameworks are structured in companies.

Project Structure
    project/
        html/
            index.html
            dashboard.html
        tests/
            login.spec.js
        utils/
            loginDdata.js
        playwright.config.js

    Clean seperation = easier maintainance + team collaboration

login.html
    Takes username & password
    Uses simple JavaScript validation
    Redirects to dashboard.html on success
    Shows an error message on failure


    <!DOCTYPE html>
    <html>
        <head>
        <title>Login Page</title>
        <script>
                function login() {
                    const username = document.getElementById("username").value;
                    const password = document.getElementById("password").value;
                    if (username === "admin" && password === "admin123") {
                        window.location.href = "dashboard.html";
                    } else {
                        document.getElementById("error").innerText = "Invalid credentials";
                    }
                }
        </script>
        </head>
        <body>
            <h1>Login Page</h1>
            <input id="username" placeholder="Username" />
            <input id="password" type="password" placeholder="Password" />
            <button onclick="login()">Login</button>
            <p id="error" style="color: red;"></p>
        </body>
    </html>

dashboard.html 
    represents a successful login state
    used for URL and content validation in tests

    <!DOCTYPE html>
    <html>
        <head>
            <title>Dashboard</title>
        </head>
        <body>
            <h1>Welcome Admin</h1>
        </body>
    </html>

Serving it locally : RIght click on the html file -> run as server
    http://localhost:3000/login.html

playwright setup
    module.exports = {
        use: {
            baseURL: 'http://localhost:3000',
            headless: false,
        },
        testDir: './tests',
    };


    Consistent base URL
    Headed mode

Test Data
    utils/dloginData.js
        module.exports = [
                {username:'admin', password:'admin123', expected:'success'},
                {username:'admin', password:'wrongpass', expected:'fail'},
                {username:'wronguser', password:'admin123', expected:'fail'},
        ]

    Tests don’t care what data they get — they just run
    This is the heart of data-driven testing.

tests/login.spec.js
    const { test, expect } = require('@playwright/test');
    const loginData = require('../utils/loginData');


    test.describe('Data-Driven Login Tests', () => {
            for (const data of loginData) {
                    test(`Login test: ${data.username} / ${data.password}`, async ({ page }) => {
                        await page.goto('http://127.0.0.1:5500/P3/D17-DD/proj/html/login.html');

                        await page.fill('#username', data.username);
                        await page.fill('#password', data.password);
                        await page.click('button');
                        await page.waitForTimeout(2000);


                        if (data.expected === 'success') {
                            await expect(page).toHaveURL(/dashboard\.html/);
                            await expect(page.locator('text=Welcome Admin')).toBeVisible();
                        } else {
                            await expect(page.locator('#error')).toHaveText('Invalid credentials');
                        }
                            await page.waitForTimeout(2000);
                    });
            }
    });

    PS C:\vat\SW\CO\PlaywrightJS\P3\D17-DD\proj> npx playwright test

    Running 3 tests using 1 worker

    ✓  1 tests\login.spec.js:7:17 › Data-Driven Login Tests › Login test: admin / admin123 (19.4s)
    ✓  2 tests\login.spec.js:7:17 › Data-Driven Login Tests › Login test: admin / wrongpass (5.3s)
    ✓  3 tests\login.spec.js:7:17 › Data-Driven Login Tests › Login test: wronguser / admin123 (4.8s)

    3 passed (35.6s)