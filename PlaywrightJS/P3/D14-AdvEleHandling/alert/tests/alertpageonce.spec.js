import { test, expect } from '@playwright/test';

test('Handle Alert, Confirm, Prompt dialogs with page.once', async ({ page }) => {

    // Open local HTML file
    await page.goto('http://127.0.0.1:5500/P3/D14-AdvEleHandling/alert/dialogs.html');

    // ALERT 
    page.once('dialog', async dialog => {
        console.log('Alert Message:', dialog.message());
        await dialog.accept();
    });
    await page.click('#alertBtn');
    await expect(page.locator('#result')).toHaveText('Alert was shown');


    // CONFIRM 
    page.once('dialog', async dialog => {
        console.log('Confirm Message:', dialog.message());
        await dialog.accept();   // or dialog.dismiss() to cancel
    });
    await page.click('#confirmBtn');
    await expect(page.locator('#result')).toHaveText('Confirmed!');


    // PROMPT 
    page.once('dialog', async dialog => {
        console.log('Prompt Message:', dialog.message());
        await dialog.accept('Yuvan');   // input value
    });
    await page.click('#promptBtn');
    await expect(page.locator('#result')).toHaveText('Hello, Yuvan!');

});