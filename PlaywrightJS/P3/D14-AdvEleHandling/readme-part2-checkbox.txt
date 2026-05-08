Checkboxes & Radio Buttons
    <input type="checkbox" id="subscribe" />
    <input type="radio" name="gender" value="male" />
    <input type="radio" name="gender" value="female" />


    await page.check('#subscribe');
    await page.uncheck('#subscribe');

    await page.check('input[value="female"]');


    Assert Checked State
        
        expect(await page.isChecked('#subscribe')).toBe(true);

    PS C:\dropdown> npm init -y
    PS C:\dropdown> npm install -D @playwright/test
    PS C:\dropdown> npx playwright install       
    PS C:\dropdown> npx playwright test

    checkbox-radio.html
    <html>
        <head>  
            <title>Checkbox Application</title>
        </head>
        <body>
            <h2>Newsletter Subscription</h2>
            <label>
                <input type="checkbox" id="subscribe" />
                Subscribe to newsletter
            </label>

            <h2>Gender</h2>
            <label>
                <input type="radio" name="gender" value="male" />
                Male
            </label>
            <label>
                <input type="radio" name="gender" value="female" />
                Female
            </label>

            <p id='result'></p>
        </body>
    </html>


    checkBoxRadio.spec.js
        const {test, expect} = require('@playwright/test')

        test('Checkbox and Radio Button interaction', async ({ page }) => {
            await page.goto('http://127.0.0.1:5500/D14-AdvEleHandling/checkbox/checkbox.html');
            await page.check('#subscribe');
            await expect(page.locator('#subscribe')).toBeChecked();
            await page.waitForTimeout(2000);

            await page.uncheck('#subscribe');
            await page.waitForTimeout(2000);

            await expect(page.locator('#subscribe')).not.toBeChecked();
            await page.waitForTimeout(2000);

            await page.check('input[value="female"]');
            await expect(page.locator('input[value="female"]')).toBeChecked();
            await page.waitForTimeout(2000);

            await expect(page.locator('input[value="male"]')).not.toBeChecked();
            await page.waitForTimeout(2000);

        });



Print Checkbox Text
    const { test, expect } = require('@playwright/test');

    test('Checkbox Test - Live Site with Value & Text', async ({ page }) => {
        await page.goto('https://the-internet.herokuapp.com/checkboxes');

        const checkbox1 = page.locator('input[type="checkbox"]').nth(0);
        const checkbox2 = page.locator('input[type="checkbox"]').nth(1);

        // CHECKBOX 1
        await checkbox1.check();

        // Assert checked
        await expect(checkbox1).toBeChecked();

        // Get checked state
        const isChecked1 = await checkbox1.isChecked();
        console.log('Checkbox 1 Checked:', isChecked1);

        // Get value attribute (may be null)
        const value1 = await checkbox1.getAttribute('value');
        console.log('Checkbox 1 Value:', value1);

        // Get surrounding text (parent)
        const text1 = await checkbox1.evaluate(el => el.parentElement.textContent.trim());
        console.log('Checkbox 1 Text:', text1);

        await page.waitForTimeout(2000);

        // CHECKBOX 2
        await checkbox2.uncheck();

        // Assert unchecked
        await expect(checkbox2).not.toBeChecked();

        const isChecked2 = await checkbox2.isChecked();
        console.log('Checkbox 2 Checked:', isChecked2);

        const value2 = await checkbox2.getAttribute('value');
        console.log('Checkbox 2 Value:', value2);

        const text2 = await checkbox2.evaluate(el => el.parentElement.textContent.trim());
        console.log('Checkbox 2 Text:', text2);

        await page.waitForTimeout(2000);
    });