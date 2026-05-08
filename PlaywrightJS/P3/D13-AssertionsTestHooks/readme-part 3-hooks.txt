Test Hooks
    Run code before / after tests to set up and tear down environment

    beforeAll / afterAll
        Run once for the entire test file
        Good for setup like launching the app, logging in once

    // will launch browser and open a page
        let browser;
        
        test.beforeAll( async()={
            browser = await chromium.launch();
        });

    // close the browser
        test.afterAll( async()={
            await browser.close();
        });



Project/
    hooks.html
    tests/
        hooks.spec.js
    playwright.config.js
    package.json


    // hooks.html
    <!DOCTYPE html>
    <html>
        <head>
            <title></title>
        </head>
        <body>
            <h1 id="title">Welcome to PW</h1>
            <input type="text" id="nameInput" value="test_user">
            <p id="footer">This is a footer</p>
        </body>        
    </html>

    tests/beforeAll.spec.js
        import {test, expect, chromium} from '@playwright/test';

        let browser;
        let page;
        let context;

        test.beforeAll(async ()=>{
            console.log("Launching browser...");
            browser = await chromium.launch();
            context = await browser.newContext();
            page = await context.newPage();
            await page.goto('');
        });

        test.afterAll(async ()=>{
            console.logt('Closing the browser...');
            await browser.close();
        });

        test('Check heading text', async ()=>{
            const title = page.locator('#title');
            await expect(title).toHaveText('Welcome to PW');
        });

        test('Check input values', async ()=>{
            const title = page.locator('#nameInput');
            await expect(title).toHaveValue('test_user');
        });

Run it:
    npx playwright test tests\hooks.spec.js
