const {test, expect} = require('@playwright/test');

test( 'login form test selectors ' , async ({page})=>{
   
   await page.goto('http://127.0.0.1:5500/Day12-Locators/project-testrunner/index.html');
   await page.waitForSelector('form#login-form');

   await page.fill('input[name="email"]','Abc@gmail.com');
   await page.waitForTimeout(500);


   await page.fill('input[name="password"]','abc123');
   await page.waitForTimeout(500);

   await page.click('#login');
   await page.waitForTimeout(1000);

   const message = await page.locator('#message');
   await expect(message).toHaveText("Login Successful");

   await page.waitForTimeout(1000);

} );