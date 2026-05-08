Assertions and Test Hooks

A test without assertion is not a test - it is just a script.

Today we focus on:
    Assertions  (validation)
    Timeouts and Retries (Stability)
    Hooks (Setup and Cleanup)

    These are ctritical robust automation frameworks.


Learning Objectives
    Use built-in assertions correctly
    Understand timeout handling
    Use retry mechanism
    Implement hooks (beforeEach, afterEach)
    Write stable test flows

Built-in Assertions in PW
    What is an Assertion ?
        Assertion = Validation of expected result

    Without assertion -> test is meaningles

    Common Assertions
        URL Assertion
            await expect(page).toHaveURL(/dashboard/);

        Title Assertion
            await expect(page).toHaveTitle(/Google/);

        Element Visibility - <h1 id='welcome'>Welcome Admin</h1>
            await expect(page.locator('#welcome')).toBeVisible();

        Text Assertion - <p id='message'>Login Successful</p>
            await expect(page.locator('#message')).toHaveText("Login Successful");

        Attributee Assertion - <input type="text" id="username" ></input>
            await expect(page.locator("#username")).toHaveAttribute('type','text');


    Key Feature
        Playwright assertions are:
            Auto-waiting
            Retry until timeout
            Less flaky

Timeouts in Playwright
    Default Behavior
        Playwright waits automatically for elements
        Default timeout approx 5 seconds (can vary via config)

    Custom Timeout
        await expect(page.locator('#welcome')).toBeVisible({timeout:10000});

        waits up to 10 seconds

    Global Timeout (Config)
        use: {
            actionTimeout: 10000
        }

Retries
    What is Retry ?
        if test fails -> rerun automatically

    Enable Retry    
        In playwright.config.ts
            retries: 3

        When useful ?
            Network issues
            Temporary UI delays
            Flaky tests
        
        Retry should not hide real bugs

Hooks in Playwright    
    Hooks control execution flow

    beforeEach()
        Runs before every test

        test.beforeEach( async ({page}) =>{
            await page.goto('login.html');
        });



    afterEach()
        Runs after every test
            test.afterEach( async ()=>{
                console.log("test completed")
            });



    beforeAll()
        runs once before all tests

        test.beforeAll( async ()=> {
            console.log("Starting tests...");
        });


    afterAll()
        Runs once after all tests
        test.afterAll( async ()=> {
            console.log("All tests finished...");
        });


Execution Flow
    beforeAll
            ↓
        beforeEach
            ↓
        Test 1
            ↓
        afterEach
            ↓
        beforeEach
            ↓
        Test 2
            ↓
        afterEach
            ↓
    afterAll    


Hands-on Example
    login.html
        <!DOCTYPE html>
        <html>
        <head>
        <title>Login Page</title>
        <style>
            body {
            font-family: Arial;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            background: #f0f0f0;
            }
            .box {
            background: white;
            padding: 30px;
            border-radius: 10px;
            width: 300px;
            text-align: center;
            }
            input {
            width: 100%;
            padding: 10px;
            margin: 10px 0;
            }
            button {
            padding: 10px;
            width: 100%;
            background: green;
            color: white;
            border: none;
            }
            #message {
            margin-top: 10px;
            font-weight: bold;
            }
        </style>
        </head>
        <body>    

        <div class="box">
            <h2>Login</h2>

            <input type="text" placeholder="Username" id="username">
            <input type="password" placeholder="Password" id="password">

            <button onclick="login()">Login</button>

            <p id="message"></p>
        </div>

        <script>
            function login() {
                const u = document.getElementById('username').value;
                const p = document.getElementById('password').value;

                document.getElementById('message').innerText = "Loading...";

                setTimeout(() => {
                    if (u === "admin" && p === "admin123") {
                    document.getElementById('message').innerText = "Login Successful";
                    } else {
                    document.getElementById('message').innerText = "Invalid Credentials";
                    }
                }, 2000); // delay to test timeout
            }
        </script>

        </body>
        </html>

    login.spec.ts
        import { test, expect } from '@playwright/test';

        test.beforeEach(async ({ page }) => {
        await page.goto('file:///C:/Users/YourName/project/login.html');
        });

        test('Valid Login with Assertion & Timeout', async ({ page }) => {
            await page.getByPlaceholder('Username').fill('admin');
            await page.getByPlaceholder('Password').fill('admin123');

            await page.getByRole('button', { name: 'Login' }).click();

            const ptag = page.locator('#message');
            await expect(ptag).toHaveText('Login Successful', {timeout: 5000});

        });    


    login-live.spec.ts
        import { test, expect } from '@playwright/test';

        test.describe('Heroku Login Tests', () => {

            test.beforeEach(async ({ page }) => {
                await page.goto('https://the-internet.herokuapp.com/login');
            });

            // Positive Test
            test('Valid Login', async ({ page }) => {

                await page.locator('#username').fill('tomsmith');
                await page.locator('#password').fill('SuperSecretPassword!');

                await page.locator('button[type="submit"]').click();

                await expect(page).toHaveURL(/secure/);

                await expect(page.locator('#flash'))
                .toContainText('You logged into a secure area!');

            });

            // Negative Test
            test('Invalid Login', async ({ page }) => {

                await page.locator('#username').fill('wrong');
                await page.locator('#password').fill('wrong');

                await page.locator('button[type="submit"]').click();

                await expect(page.locator('#flash'))
                .toContainText('Your username is invalid!');

            });

        });