import { test, expect } from '@playwright/test';

    test('verify h1 text using id', async ({ page }) => {                        
        await page.goto('http://127.0.0.1:5500/index.html');

        const heading = page.locator('#main-heading');
        await expect(heading).toHaveText('Hello Playwright!');
});

// npx playwright test