const { chromium } = require('playwright');

(async () => {
    const browser = await chromium.launch({
        headless: false,
        slowMo: 1000
    });

    const context = await browser.newContext();
    const page = await context.newPage();

    await page.goto('https://google.com');
    await page.waitForTimeout(3000);

    await browser.close();
})();