const { test, expect } = require('@playwright/test');

test( 'Open google and verify title' , async ({page})=>{
    // Open Google
    await page.goto("https://www.google.com");

    const title = await page.title();

    console.log("Page Title is ",title);

    await expect(page).toHaveTitle('Google');
});