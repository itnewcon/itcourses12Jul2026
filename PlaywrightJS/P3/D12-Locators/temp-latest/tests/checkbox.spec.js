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
