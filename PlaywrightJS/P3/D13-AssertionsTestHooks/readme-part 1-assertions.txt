Learning Objectives
    1. Understand and apply Playwright's built in assertions
    2. Configure and handle timeouts and retries
    3. Use test hooks effectively for test setup and teardown

Part 1 - Built - in Assertions
    What are assertions ?
        assertions are check in your tests to validate that the state of your 
        applications as expected

        expect(locator).toHaveText();    //  <h1 id="head">Hello Team!</h1>   
                                         //  const heading = page.locator("#head")
                                         //  expect(heading).toHaveText("Hello Team!")

        expect(locator).toBeVisible();   // <form id="myformid"> username password </form>
                                        // const myform = page.locator("#myformid")
                                        // expect(myform).toBeVisible();

        expect(locator).toHaveValue();   // <input type="text" id="username" name="username" > </input>
        expect(locator).toBeHidden();
        expect(locator).toBeEnabled();  
        expect(locator).toBeChecked();   // <input type="checkbox"  checked>
        expect(locator).not.toBeChecked();  // unchecked

    Example ?
        test('button should be visible and have correct text', async({page})=>{
            await page.goto('');

            const button = page.locator('button#submit');  // <button id='submit'>Submit</button>
            await expect(button).toBeVisible();
            await expect(button).toHaveText("Submit");
        });

        Note: Pw assertions are auto-waiting - they retry until a timeout (default 5 seconds)


Project:

    PS C:\vat\D13-AssertionsTestHooks\assertions> npm init -y
    PS C:\vat\D13-AssertionsTestHooks\assertions> npm install -D @playwright/test
    PS C:\vat\D13-AssertionsTestHooks\assertions> npx playwright install       
    PS C:\vat\D13-AssertionsTestHooks\assertions> npx playwright test


   tests/
        sample.spec.js
   sample.html
   playwright.config.js
   package.json

HTML sample.html
    <!DOCTYPE html>
    <html lang="en">
        <head>
            <title>Playwright Assertions</title>
        </head>
        <body>

            <h1 id="heading">Welcome to Playwright!</h1>

            <input type="text" id="username" value="test_user" />
            
            <button id="submitBtn">Submit</button>

            <p id="hiddenPara" style="display: none;">This is hidden</p>

            <input type="checkbox" id="agreeTerms" checked />
            
            <button id="disabledBtn" disabled>Can't Click</button>

        </body>
    </html>

sample.spec.js
    using the @playwright/test  test runner

    import {test, expect} from '@playwright/test';

    test('Pw built-in assertions', async ({page})=>{
        await page.goto('');

        const myh1 = page.locator('#heading');
        await expect(myh1).toHaveText('Welcome to Playwright!');
        await page.waitForTimeout(500);

        await expect(page.locator('#submitBtn')).toBeVisible();
        await page.waitForTimeout(2000);

        await expect(page.locator('#username')).toHaveValue('test_user');
        await page.waitForTimeout(2000);

        await expect(page.locator('#submitBtn')).toBeEnabled();
        await page.waitForTimeout(2000);

        await expect(page.locator('#hiddenPara')).toBeHidden();
        await page.waitForTimeout(2000);

        await expect(page.locator('#disabledBtn')).toBeDisabled();
        await page.waitForTimeout(2000);

        await expect(page.locator('#agreeTerms')).toBeChecked();
        await page.waitForTimeout(2000);

    });



playwright.config.js
    /** @type {import('@playwright/test').PlaywrightTestConfig} */
    const config = {
    testDir: './tests',
    timeout: 30000,
    retries: 0,
    use: {
        headless: false, // so you can SEE the browser

    },
    };

    module.exports = config;

PS C:\vat\D13-AssertionsTestHooks\assertions> npx playwright test

Running 1 test using 1 worker

  ✓  1 tests\sample.spec.js:3:5 › Pw built-in assertions (13.5s)

  1 passed (16.2s)