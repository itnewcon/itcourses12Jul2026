const {test, expect} = require('@playwright/test')

test('', async ({page})=>{ 
    await page.goto('http://127.0.0.1:5500/Day%2010%20-%20Playwright%20Introduction/project/html/index.html');

    const heading = page.locator('#main-heading');

    await expect(heading).toHaveText('Hello Playwright!');


});

/*
PS C:\vat\StudentsWorkspace\ALL - Playwright JS\Day 10 - Playwright Introduction\project> npx playwright test

Running 1 test using 1 worker

  ✓  1 tests\h1-text.spec.js:3:1 ›  (1.3s)

  1 passed (6.0s)
*/