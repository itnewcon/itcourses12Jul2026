
Complete Playwright project example covering:
    * Checkbox
    * Login
    * Dropdown
    * Assertions
    * Clean structure


Pages We Will Automate

From the site:
[https://the-internet.herokuapp.com]
(https://the-internet.herokuapp.com)

We’ll cover:
    1. Checkboxes
    2. Login (Form Authentication)
    3. Dropdown
    4. Radiobutton


Project Structure

    playwright-internet/
    │
    ├── tests/
    │   ├── checkbox.spec.js
    │   ├── login.spec.js
    │   └── dropdown.spec.js
    │
    ├── package.json
    └── playwright.config.js




Step 1: Setup Project
    npm init -y
    npm init playwright@latest

    Choose:
        * JavaScript 
        * Install browsers 


    1. Checkbox Test

    `tests/checkbox.spec.js`

    import { test, expect } from '@playwright/test';

    test('Checkbox test', async ({ page }) => {

        await page.goto('https://the-internet.herokuapp.com/checkboxes');

        const checkboxes = page.locator('input[type="checkbox"]');

        // Check first checkbox
        await checkboxes.nth(0).check();
        await expect(checkboxes.nth(0)).toBeChecked();

        // Uncheck second checkbox
        await checkboxes.nth(1).uncheck();
        await expect(checkboxes.nth(1)).not.toBeChecked();
    });



    2. Login Test 

        `tests/login.spec.js`

        javascript
        import { test, expect } from '@playwright/test';

        test('Login test', async ({ page }) => {

            await page.goto('https://the-internet.herokuapp.com/login');

            // Fill credentials            
            await page.locator('#username').fill('tomsmith');
            await page.locator('#password').fill('SuperSecretPassword!');

            // Click login
            await page.getByRole('button', { name: 'Login' }).click();

            // Validate success
            await expect(page.locator('#flash'))
                .toContainText('You logged into a secure area!');

            // Logout
            await page.getByRole('link', { name: 'Logout' }).click();

            await expect(page.locator('#flash'))
                .toContainText('You logged out');
        });


    3. Dropdown Test

        `tests/dropdown.spec.js`
            import { test, expect } from '@playwright/test';

            test('Dropdown test', async ({ page }) => {

                await page.goto('https://the-internet.herokuapp.com/dropdown');

                // Select option
                await page.locator('#dropdown').selectOption('1');

                // Validate
                await expect(page.locator('#dropdown'))
                    .toHaveValue('1');
            });

    4. Dropdown check empty string

    import { test, expect } from '@playwright/test';

    test('Dropdown test', async ({ page }) => {

        await page.goto('https://the-internet.herokuapp.com/dropdown');

        const dropdown = page.locator('#dropdown');

        // Get default selected value
        const defaultValue = await dropdown.inputValue();
        console.log('Default selected value:', defaultValue);

        // Validate default value empty string
        await expect(dropdown).toHaveValue('');

        // Select option
        await dropdown.selectOption('2');

        // Validate selected value
        await expect(dropdown).toHaveValue('2');
    });

Step 2: Run Tests
    Run all:
        npx playwright test

    UI Mode (Best):
        npx playwright test --ui

    Headed mode:
        npx playwright test --headed

    What You Learn Here

    Real UI automation concepts:
        * `locator()` vs `getByRole()`
        * Assertions (`toBeChecked`, `toContainText`)
        * Form handling
        * Dropdown handling


    If you want to impress in interviews, next steps:

    Add Page Object Model (POM)

    * loginPage.js
    * checkboxPage.js

    Add CI/CD

    * Run tests in Jenkins
    * GitHub Actions pipeline

    Add Reports


    npx playwright show-report




Interview Tip

    If interviewer asks:
        “Have you worked on real websites?”

    You can say:
        ✔ Yes, I automated The Internet Herokuapp
        ✔ Covered login, checkbox, dropdown
        ✔ Used Playwright with assertions
        ✔ Can integrate with CI/CD



