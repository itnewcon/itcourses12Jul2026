const { test, expect } = require('@playwright/test');
const loginData = require('../utils/loginData');


test.describe('Data-Driven Login Tests', () => {
        for (const data of loginData) {
                test(`Login test: ${data.username} / ${data.password}`, async ({ page }) => {
                    await page.goto('http://127.0.0.1:5500/P3/D17-DD/proj/html/login.html');

                    await page.fill('#username', data.username);
                    await page.fill('#password', data.password);
                    await page.click('button');
                    await page.waitForTimeout(2000);


                    if (data.expected === 'success') {
                        await expect(page).toHaveURL(/dashboard\.html/);
                        await expect(page.locator('text=Welcome Admin')).toBeVisible();
                    } else {
                        await expect(page.locator('#error')).toHaveText('Invalid credentials');
                    }
                        await page.waitForTimeout(2000);
                });
        }
});
