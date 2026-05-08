const {test, expect} = require('@playwright/test');

test.use({headless:false});

test('', async ({page})=>{
    await page.goto('');

    await page.getByLabel('Email').fill('abc@gmail.com');
    await page.waitForTimeout(2000);

    await page.getByLabel('Password').fill('abc123');
    await page.waitForTimeout(2000);

    await page.getByRole('button',{name:'Login'}).click();
    await page.waitForTimeout(1000);

    const msg = page.getByText('Login successful!');
    await expect(msg).toBeVisible();
    await page.waitForTimeout(1000);


    await page.getByPlaceholder('Search').type('Playwright');
    await page.waitForTimeout(1000);

});