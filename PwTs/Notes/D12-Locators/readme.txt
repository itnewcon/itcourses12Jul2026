Day 12 - Locators and Element Interaction

In automation the biggest challenge is not writing code -
it is identifying elements correctly.

It locator is wrong - test fails
if locator is unstable - flaky test

Today we learn:
    CSS and XPath locators
    Playwright smart locators
    Element actions (click, type, hover )
    Best locator strategies.

    This is the heart of automation

Learning Objectives:
    You will:
        Understand different locator types
        Use Playwright recommended locators
        Perform user actions
        Avoid flaky locators
        Write stable automation

What is a Locator ?
    A locator is a way to identify an element on the web page

    Example:
        Button
        Input field
        Link
        Text

Type of Locators
    CSS Selector
        page.locator("#username")     // <h1 id="username">
        page.locator(".login-btn")    // <h1 class="login-btn">


Common CSS Patterns
    Selector	            Meaning
    #id	                    Select by ID
    .class	                Select by class
    input[type="text"]	    Attribute

XPath
    page.locator('//input[@id="username"]')       // <input type=text id="username"

CSS vs XPath
CSS	            XPath
Faster	        Flexible
Cleaner	        Powerful
Recommended	    Use only if needed  

Playwright Recommended Locators
    In Playwright we prefer user-facing locators

getByRole()
    Best and most stable

    page.getByRole('button',{name: 'Login'});    // <button>Login</button>
                                                // <input type="submit">Login</input>

getByText()
    page.getByText('Submit')  // <button>Submit</button>

getByLabel()
    page.getByLabel('Username')    // <label for="username"> Username
                                        <input type="text" id="username" />
                                      </label>

getByPlaceholder()
    page.getByPlaceholder('Enter username')   // <input placeholder="Enter username"

getByTestId()
    page.getByTestId('login-btn')



Why these are best ?
    based on user behavior
    more stable
    less affected by UI changes


Element Interaction
    Click
        await page.click("#loginBtn");

    Type/ Fill        
        await page.fill("#username","admin")
        await page.type("#username","user")

    Hover
        await page.hover("#menu");

    Drag and Drop
        await page.dragAndDrop("#source","#target");

    Clear Input
        await page.fill("#username",""); 


Hands-On Example:


    html
        login.html

        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Login Page</title>
            <style>
                body {
                    font-family: Arial;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    background: #f2f2f2;
                }
                .login-box {
                    background: white;
                    padding: 30px;
                    border-radius: 10px;
                    box-shadow: 0 0 10px gray;
                    width: 300px;
                }
                input {
                    width: 100%;
                    padding: 10px;
                    margin: 10px 0;
                }
                button {
                    width: 100%;
                    padding: 10px;
                    background: blue;
                    color: white;
                    border: none;
                    cursor: pointer;
                }
            </style>
        </head>
        <body>

        <div class="login-box">
            <h2>Login</h2>

            <input type="text" placeholder="Username" id="username">
            <input type="password" placeholder="Password" id="password">

            <button onclick="login()">Login</button>

            <p id="error" style="color:red;"></p>
        </div>

        <script>
        function login() {
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;

            if (username === 'admin' && password === 'admin123') {
                window.location.href = 'dashboard.html';
            } else {
                document.getElementById('error').innerText = 'Invalid credentials';
            }
        }
        </script>

        </body>
        </html>


    dashboard.html
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Dashboard</title>
        </head>
        <body>

        <h1>Welcome to Dashboard</h1>

        </body>
        </html>

    login.spec.ts
    import { test, expect } from '@playwright/test';

    test('Login Automation - Valid Credentials', async ({ page }) => {

    // Update this path based on your system
    await page.goto('file:///C:/Users/YourName/project/login.html');

    // Enter username
    await page.getByPlaceholder('Username').fill('admin');

    // Enter password
    await page.getByPlaceholder('Password').fill('admin123');

    // Click login button
    await page.getByRole('button', { name: 'Login' }).click();

    // Validate navigation to dashboard
    await expect(page).toHaveURL(/dashboard/);

    // Validate dashboard text
    await expect(page.locator('h1')).toHaveText('Welcome to Dashboard');

    });



test('Login Automation - Invalid Credentials', async ({ page }) => {

  await page.goto('file:///C:/Users/YourName/project/login.html');

  await page.getByPlaceholder('Username').fill('wrongUser');
  await page.getByPlaceholder('Password').fill('wrongPass');

  await page.getByRole('button', { name: 'Login' }).click();

  // Validate error message
  await expect(page.locator('#error')).toHaveText('Invalid credentials');

});


npx playwright test tests/login.spec.ts



getByPlaceholder()
page.getByPlaceholder('Username')

Matches input field placeholder
Clean and stable

getByRole()
page.getByRole('button', { name: 'Login' })

Finds button by visible text
Best practice

Assertion
await expect(page).toHaveURL(/dashboard/)

Verifies successful navigation

Extra Assertion
await expect(page.locator('h1')).toHaveText('Welcome to Dashboard');

Confirms correct page loaded


Final Result
    After running:
        Browser opens
        Username/password filled
        Login clicked
        Redirect happens
        Assertions pass