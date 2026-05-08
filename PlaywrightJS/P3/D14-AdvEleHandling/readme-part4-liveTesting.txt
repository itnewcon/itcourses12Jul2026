Convert your local practice → real-world testing using a live site.

We’ll use:
The Internet Herokuapp
URL: [https://the-internet.herokuapp.com](https://the-internet.herokuapp.com)

PART 1 – Problem Statement (REAL-TIME TESTING)
    You are an Automation Engineer working on a demo web app.
    #Your Tasks
    Automate the following scenarios using Playwright:

    Scenario 1 – Dropdown Handling
        * Navigate to `/dropdown`
        * Select:
            * Option 1
            * Option 2
            * Verify selected value

    Scenario 2 – Checkboxes
        * Navigate to `/checkboxes`
        * Check checkbox 1
        * Uncheck checkbox 2
        * Verify states

    Scenario 3 – JavaScript Alerts
        * Navigate to `/javascript_alerts`
        * Handle:
            * Alert (OK)
            * Confirm (Cancel)
            * Prompt (Enter text)
            * Verify result text

    Scenario 4 – File Upload
        * Navigate to `/upload`
        * Upload a file
        * Verify uploaded filename

    Scenario 5 – File Download
        * Navigate to `/download`
        * Click a file
        * Verify download success

PART 2 – Setup (Same as yours)
    mkdir playwright-live
    cd playwright-live

    npm init -y
    npm install -D @playwright/test
    npx playwright install

    Project Structure
        playwright-live/
        │
        ├── tests/
        │   ├── dropdown.spec.js
        │   ├── checkbox.spec.js
        │   ├── alerts.spec.js
        │   ├── upload.spec.js
        │   ├── download.spec.js
        │
        └── uploads/
            └── testfile.txt


PART 3 – Complete Solutions
    1. Dropdown Test (LIVE)

    const { test, expect } = require('@playwright/test');

    test('Dropdown Test - Live Site', async ({ page }) => {
        await page.goto('https://the-internet.herokuapp.com/dropdown');

        /* <select id="dropdown">
            <option>1</option>
            <option>2</option>
        </select> */

        await page.selectOption('#dropdown', '1');
        let val1 = await page.$eval('#dropdown', el => el.value);
        expect(val1).toBe('1');

        await page.waitForTimeout(2000);

        await page.selectOption('#dropdown', '2');
        let val2 = await page.$eval('#dropdown', el => el.value);
        expect(val2).toBe('2');
    });


    2. Checkbox Test (LIVE)

        const { test, expect } = require('@playwright/test');

        test('Checkbox Test - Live Site', async ({ page }) => {
            await page.goto('https://the-internet.herokuapp.com/checkboxes');

            /*
                <input type="checkbox">
                <input type="checkbox">
            */
            const checkbox1 = page.locator('input[type="checkbox"]').nth(0);  // CB 1
            const checkbox2 = page.locator('input[type="checkbox"]').nth(1);  // CB 2

            await checkbox1.check();
            await expect(checkbox1).toBeChecked();

            await page.waitForTimeout(2000);

            await checkbox2.uncheck();
            await expect(checkbox2).not.toBeChecked();
        });


    3. Alerts Handling
        const { test, expect } = require('@playwright/test');

        test('Alerts Handling - Live Site', async ({ page }) => {
            await page.goto('https://the-internet.herokuapp.com/javascript_alerts');

            // Alert
            page.once('dialog', async dialog => {
                expect(dialog.message()).toContain('I am a JS Alert');
                await dialog.accept();
            });
            await page.click('text=Click for JS Alert');

            await page.waitForTimeout(2000);

            // Confirm
            page.once('dialog', async dialog => {
                await dialog.dismiss();
            });
            await page.click('text=Click for JS Confirm');

            await page.waitForTimeout(2000);

            // Prompt
            page.once('dialog', async dialog => {
                await dialog.accept('Hello Playwright');
            });
            await page.click('text=Click for JS Prompt');

            const result = await page.locator('#result').textContent();
            expect(result).toContain('Hello Playwright');
        });


    4. File Upload
        Create file: `uploads/testfile.txt`
            This is test file

        const { test, expect } = require('@playwright/test');
        const path = require('path');

        test('File Upload - Live Site', async ({ page }) => {
            await page.goto('https://the-internet.herokuapp.com/upload');

            const filePath = path.join(__dirname, '../uploads/testfile.txt');

            await page.setInputFiles('#file-upload', filePath);
            await page.click('#file-submit');

            await expect(page.locator('#uploaded-files')).toHaveText('testfile.txt');
        });




    5. File Download
        const { test, expect } = require('@playwright/test');
        const fs = require('fs');

        test('File Download - Live Site', async ({ page }) => {
            await page.goto('https://the-internet.herokuapp.com/download');

            const [ download ] = await Promise.all([
                page.waitForEvent('download'),
                page.click('a[href*="some-file"]')  // any file
            ]);

            const path = await download.path();
            expect(path).not.toBeNull();
        });

        Run Tests
            npx playwright test




Important Points
    Real vs Local Difference
    | Local HTML      | Live Website     |
    | Full control    | Dynamic content  |
    | Simple locators | Complex locators |
    | No delay        | Network delay    |

Best Practices
    * Always use `locator()` instead of `$eval` (modern approach)
    * Avoid `waitForTimeout()` in real projects
    * Use assertions instead of manual checks


Final Outcome
    After this lab, you will be able to:
        * Handlereal-world UI elements
        * Work withalerts, uploads, downloads
        * Writeproduction-level Playwright tests