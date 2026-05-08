const {test, expect} = require('@playwright/test');

test.use({headless:false});

test('Login form test using XPath selectors', async ({page})=>{
    await page.goto('http://127.0.0.1:5500/Day12-Locators/project-testrunner/index.html');

    await page.locator('//input[@name="email"]').fill('Abc@gmail.com');
    await page.waitForTimeout(2000);

    // for password

    await page.locator('//button[@id="login"]').click();
    await page.waitForTimeout(2000);

    const msg = page.locator('//p[@id="message"]');
    await expect(msg).toHaveText('Login successful');

    await page.waitForTimeout(2000);

})

/*
PS C:\Locators\project-testrunner> npx playwright test tests/login-
xpath.spec.js

Running 1 test using 1 worker

  ✓  1 tests\login-xpath.spec.js:5:1 › Login form test using XPath selectors (7.7s)

  1 passed (12.1s)
*/