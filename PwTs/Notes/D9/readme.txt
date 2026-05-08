Day 8(11): Test Structure & Assertions
        Test cases vs test scripts
        Assertions explained
        Good vs bad test design


Writing automation is easy
Wring Good Automation is skill


Anyone can write a test that works once.
But a good automation engineer writes tests that are readable, maintainable, and reliable.

Today we learn:
    Test cases vs Test scripts
    Assertions
    Good vs Bad test design


Learning Objectives
    Understand difference between test case and test script
    Understand what assertions are 
    Use assertions correctly
    Identify bad test design
    Write clean and maintainable tests

Test Case vs Test Script
    Test Case (Manual Perspective)

    A documented set of steps to verify a feature.

    It inlcudes:
        Test ID
        Precondition
        Steps
        Expected result

    Test Case: Login Functionality

        Steps:
            1. Open application
            2. Enter valid username
            3. Enter valid password
            4. Click login

        Expected Result:
            User should navigate to dashboard

    Test Script (Automation Perspective)
        A test script is:
            Code implementation of a test case.

            test('Valid login', ({page}) => { 
                // 1. Open application
                page.goto("https://www.google.com");

                // 2. Enter valid username - <input type="text" id="username"
                page.fill("#username",'admin');

                // 3. Enter valid password - <input type="text" id="password"
                page.fill("#password",'admin123');

                // 4. Click login - <input type="submit" id="loginBtn"> Login </input>
                page.click("#loginBtn")

            }
            );


    Key Difference
    Test Case	                Test Script
    Written in document	        Written in code
    Manual execution	        Automated execution
    Describes behavior	        Executes behavior


Assertions
    What is an Assertion ?
        An assertion verifies expected outcome.
        Without assertion:
            Test only performs actions
            It does not verify correctness

    Bad Example:
        test('Login test', async ({ page }) => {
            await page.goto('https://example.com/login');
            await page.fill('#username', 'admin');
            await page.fill('#password', 'admin123');
            await page.click('#loginBtn');
        });

        This test never checks if login succeeded.


    Good Example (With Assertion):
        import { test, expect } from '@playwright/test';

        test('Login test', async ({ page }) => {
            await page.goto('https://example.com/login');
            await page.fill('#username', 'admin');
            await page.fill('#password', 'admin123');
            await page.click('#loginBtn');

            await expect(page).toHaveURL(/dashboard/);
        });

        URL Check
            await expect(page).toHaveURL('https://example.com/dashboard');

        Title Check
            await expect(page).toHaveTitle(/Dashboard/);    // <title>Dashboard</title>

        Element Visibility
            // the element has welcome id, locate it
            const welcome = page.locator('#welcome');  // <h1 id="welcome"></h1>
            await expect(welcome).toBeVisible();

        Text validation 
            const message = page.locator('#message');  // <p id="message"></p>
            await expect(message).toHaveText("Login Successful!");

    Types of Assertions
        Hard Assertion
            If it fails → test stops immediately.
            Playwright default assertions are hard.            

        Soft Assertion
            Allows test to continue even if assertion fails.
            Used in some frameworks when multiple validations required.            


    Good vs Bad Test Design

        Bad Test Design
            1. Multiple validations in one test
                test('Full application flow', async ({ page }) => {
                // login
                // add product
                // delete product
                // update profile
                // logout
                });

                If it fails → difficult to debug.          

            2. Hard-coded data everywhere
                await page.fill('#username', 'admin123456789');

                Not reusable.

            3. No Page Object Model
                Direct selectors inside test.

        Good Test Design
            1. One Test = One Responsibility
                test('Valid login', async () => {});
                test('Invalid login', async () => {});                

            2. Use Page Object Model
                Separate logic from test.

            3. Clear Test Names

                Bad:

                test('Test1', async () => {});

                Good:

                test('User should login with valid credentials', async () => {});


            4. Avoid Dependency Between Tests

                Each test should run independently.

            5. Use Meaningful Assertions
                Bad:
                expect(true).toBe(true);

                Good:
                await expect(page.locator('#error')).toHaveText('Invalid password');

import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/LoginPage';

test('User should login with valid credentials', async ({ page }) => {

  const loginPage = new LoginPage(page);

  await loginPage.navigate('https://example.com/login');
  await loginPage.enterUsername('admin');
  await loginPage.enterPassword('admin123');
  await loginPage.clickLogin();

  await expect(page).toHaveURL(/dashboard/);
});                

Interview Questions
    Difference between test case and test script?
    Why are assertions important?
    What happens if no assertion is used?
    What is good test design?
    Why should tests be independent?