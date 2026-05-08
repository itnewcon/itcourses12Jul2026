Part 2 - Timeouts and retries

Timeouts:
    PW waits for assertions and actions to complete before failing

    Default timeout
        test.setTimeout(10000);

    Element wait timeout:
        await page.locator('#item').click({timeout:7000});

    Assertion timeout:
        await expect(locator).toHaveText('Done',{timeout:8000});   <h1></h1>

Learning Objectives
    Delayed visibility
    Hidden Elements
    Input values
    Checkboxes
    Text assertions with timeouts

Project:
    Create folder
    open in vscode
    open terminal

    PS C:\vat\D13-AssertionsTestHooks\assertions> npm init -y
    PS C:\vat\D13-AssertionsTestHooks\assertions> npm install -D @playwright/test
    PS C:\vat\D13-AssertionsTestHooks\assertions> npx playwright install       
    PS C:\vat\D13-AssertionsTestHooks\assertions> npx playwright test

sample.html
    <!DOCTYPE html>
    <html>
        <head>
            <meta charset="UTF-8" />
            <title>Playwright Timeout Demo</title>
            <style>
                #status {
                    display: none;
                    color: green;
                }


                #delayedButton {
                    display: none;
                }

                #hiddenPara {
                    display: none;
                }
            </style>
        </head>
        <body>
            <h1 id="heading">Welcome to Timeout Testing</h1>
            <input type="text" id="username" value="playwright_user" />
            <button id="delayedButton">Click Me</button>
            <p id="status">Done</p>
            <p id="hiddenPara">This is hidden</p>
            <input type="checkbox" id="agree" checked />
            <script>
                // Simulate async behavior
                // Show the button after 5 seconds
                setTimeout(() => {
                    document.getElementById('delayedButton').style.display = 'inline-block';
                }, 5000);
                
                // Show the status message after 6 seconds
                setTimeout(() => {
                    document.getElementById('status').style.display = 'block';
                    document.getElementById('status').textContent = 'Done';
                }, 6000);
            </script>
        </body>
    </html>

tests/timeout.spec.js
    import {test, expect} from '@playwright/test';

    test.setTimeout(15000);

    test('timeout+assertions test', async({page})=>{
        await page.goto('http://127.0.0.1:5500/D13-AssertionsTestHooks/assertions/timeout.html');
        await expect(page.locator('#heading')).toHaveText('Welcome to Timeout Testing');
        await expect(page.locator('#username')).toHaveValue('playwright_user');
        await expect(page.locator('#hiddenPara')).toBeHidden();
        await expect(page.locator('#agree')).toBeChecked();
        const delayedButton = page.locator('#delayedButton');
        await expect(delayedButton).toBeVisible({timeout:8000});
        await delayedButton.click({timeout:3000});

        const status = page.locator('#status');
        await expect(status).toHaveText('Done',{timeout: 8000});
        
    });


project/
    timeout.html
    tests/
        timeout.spec.js
    playwright.config.js
    package.json

Run it:
    npx playwright test tests/timeout.spec.js
