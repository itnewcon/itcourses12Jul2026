const { test, expect } = require('@playwright/test')

test('Interact with iFrame content', async ({ page }) => {
    await page.goto('iframe-example.html');
    await page.waitForTimeout(2000);

    const frame = await page.frame({name:'myFrame'});
    await expect(frame.locator('text=Inside the iframe')).toBeVisible();

    await page.waitForTimeout(2000);

    await frame.click('#clickMe');
    await page.waitForTimeout(2000);

    const message = frame.locator('#message');
    await expect(message).toBeVisible();
    await expect(message).toHaveText("You clicked the button!");

});