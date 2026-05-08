const {test, expect} = require('@playwright/test')

test('Checkbox and Radio Button interaction', async ({ page }) => {
    await page.goto('http://127.0.0.1:5500/D14-AdvEleHandling/checkbox/checkbox.html');
    await page.check('#subscribe');
    await expect(page.locator('#subscribe')).toBeChecked();
    await page.waitForTimeout(2000);

    await page.uncheck('#subscribe');
    await page.waitForTimeout(2000);

    await expect(page.locator('#subscribe')).not.toBeChecked();
    await page.waitForTimeout(2000);

    await page.check('input[value="female"]');
    await expect(page.locator('input[value="female"]')).toBeChecked();
    await page.waitForTimeout(2000);

    await expect(page.locator('input[value="male"]')).not.toBeChecked();
    await page.waitForTimeout(2000);

});