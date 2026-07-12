import {test,expect} from '@playwright/test';
test( 'Open Google and Check Title', async ({page}) => {
        await page.goto('http://127.0.0.1:5500/P2/D9-PlaywrightPreparing/tauret/index.html');
        await expect(page).toHaveTitle(/My Custom Page/);
    }
);