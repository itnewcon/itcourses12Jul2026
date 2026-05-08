import {test, expect} from '@playwright/test';

test.setTimeout(15000);

test('timeout+assertions test', async({page})=>{
    await page.goto('http://127.0.0.1:5500/D13-AssertionsTestHooks/assertions/timeout.html');
    await expect(page.locator('#heading')).toHaveText('Welcome to Timeout Testing');
    await expect(page.locator('#username')).toHaveValue('playwright_user');
    await expect(page.locator('#hiddenPara')).toBeHidden();
    await expect(page.locator('#agree')).toBeChecked();
    const delayedButton = page.locator('#delayedButton');
    await expect(delayedButton).toBeVisible({timeout:8000});
    await delayedButton.click({timeout:3000});

    const status = page.locator('#status');
    await expect(status).toHaveText('Done',{timeout: 8000});
    
});