const { test, expect } = require('@playwright/test');


import path from 'path';
import { fileURLToPath } from 'url';


test('Select options in custom dropdown', async ({page, context})=>{
    const filePath = path.resolve('html/popup.html');
    const fileUrl = `file://${filePath}`;


    await page.goto(fileUrl);
    await page.waitForTimeout(2000);


    const [popup] = await Promise.all([
        context.waitForEvent('page'),
        page.click('text=Open Popup'),
    ]);


    await page.waitForTimeout(2000);
    await popup.waitForLoadState();
    await expect(popup.locator('text=This is the popup window')).toBeVisible();
    await popup.click('#confirmBtn');
    await page.waitForTimeout(2000);


    const message = popup.locator('#message');
    await expect(message).toBeVisible();
    await expect(message).toHaveText("You clicked the button!");
    await page.waitForTimeout(2000);


});
