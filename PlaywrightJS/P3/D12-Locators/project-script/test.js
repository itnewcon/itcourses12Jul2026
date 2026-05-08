const { chromium } = require('playwright');

(async () => {
    const browser = await chromium.launch({ headless: false });
    const page = await browser.newPage();

    await page.goto('http://127.0.0.1:5500/Day12-Locators/project/ind.html');

    await page.waitForTimeout(2000);

    await page.fill('input[name="email"]',"abc@gmail.com");
    await page.waitForTimeout(2000);

 
    await page.fill('input[name="password"]',"secure123");
    await page.waitForTimeout(2000);

    await page.click('button#login');

    //<input type="email" name="email" />
    //<input type="password" name="password" />
    //<button id="login" type="submit">Login</button>
    await browser.close();
})();
