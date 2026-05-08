const { test, expect } = require('@playwright/test');


test.describe('Login Form', () => {
  test('should show success on correct credentials', async ({ page }) => {
    await page.goto('http://127.0.0.1:5500/P4/D21-A/prj/index.html');

    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin');
    await page.click('#loginBtn');

    await expect(page.locator('#message')).toHaveText('Login successful!');

    // Take screenshot
    await page.screenshot({ path: 'screenshots/success.png' });
  });


  test('should show error on wrong credentials', async ({ page }) => {
    await page.goto('http://127.0.0.1:5500/P4/D21-A/prj/index.html');

    await page.fill('#username', 'wrong');
    await page.fill('#password', 'user');
    await page.click('#loginBtn');

    await expect(page.locator('#message')).toHaveText('Invalid credentials');

    // Take screenshot
    await page.screenshot({ path: 'screenshots/failure.png' });
  });
});
