import { test, expect } from '@playwright/test';

test('Pw built-in assertions', async ({ page }) => {

    // Load the local HTML file
    await page.goto('http://127.0.0.1:5500/PlaywrightJS/D13-AssertionsTestHooks/assertions/sample.html');

        await expect(page.locator('#heading')).toHaveText('Welcome to Playwright!');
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
