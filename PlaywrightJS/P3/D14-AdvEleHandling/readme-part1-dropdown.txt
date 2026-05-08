Part 1 - Learning Objectives
    Interact with dropdowns and select options
    Check and uncheck checkboxes dynamically
    Handle browser alerts, confirms, and prompts
    Upload and download files

Part 2: Drowdowns
    HTML Dropdown
        <select id="colors">
            <option value="red">RED</option>
            <option value="green">GREEN</option>
            <option value="blue">BLUE</option>
        </select>

    Code:
        await page.selectOption('#colors','green'); 

        supports: value, label, or index
        await page.selectOption('#colors',{label:'RED'});
        await page.selectOption('#colors',{index:1});       
    
    PS C:\dropdown> npm init -y
    PS C:\dropdown> npm install -D @playwright/test
    PS C:\dropdown> npx playwright install       
    PS C:\dropdown> npx playwright test
    
    Example:
        1. dropdown/mdrop.html
            <!DOCTYPE html>
            <html>

                <head>
                    <title>Native Dropdown Test</title>
                </head>

                <body>
                    <label for="colors">Choose a color:</label>
                    <select id="colors">
                        <option value="red">Red</option>
                        <option value="blue">Blue</option>
                        <option value="green">Green</option>
                    </select>
                </body>

            </html>        

        2. tests/nativeDropdown.spec.js
            const {test, expect} = require('@playwright/test')

            test('Select options in HTML dropdown', async({page})=>{
                await page.goto('http://127.0.0.1:5500/D14-AdvEleHandling/dropdown/mdrop.html');
                await page.waitForTimeout(2000);

                await page.selectOption('#colors','blue');
                let selected = await page.$eval('#colors',el => el.value);
                expect(selected).toBe('blue');
                await page.waitForTimeout(2000);
            });

        PS dropdown> npx playwright test


Note:
    1. page.selectOption() is flexible
        Playwright allows selecting options using multiple matching rules.
        When you pass a string like 'Blue', Playwright tries to match it in this order:
            Option value
            Option label (visible text)
            Option index (if number is provided)



    2. $eval
        HTML:
            <h1 id="title">Welcome to Playwright</h1>

        We want to:
            Read the text inside the <h1>
            Verify that it is correct

        Testcase:
            test('Read text using $eval', async ({ page }) => {
                await page.goto('');

                const headingText = await page.$eval('#title', el => el.textContent);

                expect(headingText).toBe('Welcome to Playwright');
            });

