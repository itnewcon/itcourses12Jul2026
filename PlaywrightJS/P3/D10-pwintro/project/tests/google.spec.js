const { test, expect } = require('@playwright/test');

test('Playwright page has expected title', async ({ page }) => {
    await page.goto('https://google.com');
    await expect(page).toHaveTitle(/Google/);
});