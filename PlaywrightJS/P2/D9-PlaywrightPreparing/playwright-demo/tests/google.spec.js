import { test, expect } from '@playwright/test';

test('Open google and verify title', async ({page}) => {
    await page.goto('https://www.google.com');

    const title = await page.title();

    console.log('Page title is :',  title);
    await expect(page).toHaveTitle(/Google/);    
}  );



/*
test() → creates test case
page → browser page
goto() -> Open URL
expect() -> validation
*/

