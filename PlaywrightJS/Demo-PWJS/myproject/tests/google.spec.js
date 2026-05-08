const { test, expect } = require('@playwright/test');

test('Open google and verify title', async ({page}) => {
        await page.goto('https://www.google.com');

        const title = await page.title();

        console.log('Page title is :',  title);
        await expect(page).toHaveTitle('Google');   // <title>Google</title>   <h1>Hello</h1>
            
});