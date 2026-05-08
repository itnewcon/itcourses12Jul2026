const { test, expect } = require('@playwright/test');
const { loginViaApi } = require('../utils/auth');
const path = require('path');

test('', async ({page}) => {
    const token = await loginViaApi();
    await page.goto('about:blank');
    await page.waitForTimeout(2000);

    await page.addInitScript( (token) => {
        localStorage.setItem('auth_token',token);
    },token);

    const fileURL = 'file://'+path.resolve(__dirname, '../pages/dashboard.html');
    await page.goto(fileURL);
    await page.waitForTimeout(3000);
    
    await expect(page.locator('#username')).toHaveText('Hari Prasad');
    await expect(page.locator('#email')).toHaveText('hariprasad@gmail.com');

    await page.waitForTimeout(10000);
    await page.close();
});