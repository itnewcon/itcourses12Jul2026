const { chromium } = require('playwright');

(async () => {

    console.log("Launching browser...");

    const browser = await chromium.launch({ headless: false }); // show browser
    const page = await browser.newPage();

    console.log("Opening Google...");
    await page.goto('https://www.google.com');
    
    await page.waitForTimeout(5000); // wait 5 sec

    const title = await page.title();
    console.log("Page Title: "+title);

    if (title === 'Google') {
        console.log("Test Passed");
    }else{
        console.log("Test Failed");
    }
    
    console.log("Closing browser...");
    await browser.close();

})();