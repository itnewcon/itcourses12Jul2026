const { chromium } = require('playwright');

(async () => {
  // Launch browser (headed + slow motion)
  const browser = await chromium.launch({ headless: false, slowMo: 500 });

  // Create isolated browser context
  const context = await browser.newContext();

  const page = await context.newPage(); // Create a new page

  // Open website
  await page.goto('https://www.google.com');

  // Wait 3 seconds so you can see it
  await page.waitForTimeout(3000);
  // Close browser
  await browser.close();
})();
