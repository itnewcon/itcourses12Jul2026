Advanced UI Handling

    Till now we handled simple elements
    Today we handle complex UI elements used in real applications

    We will learn:
        Dropdowns
        Checkboxes and Radio buttons
        Alerts and Dialogs
        File upload and download

    These are very common in interviews and real projects.

Learning Objectives
    Handle dropdowns (Select options)
    Work with Checkboxes and Radio buttons
    Handle browser alerts
    Upload and download files
    Write stable automation for complex UI

Dropdown Handling
    User selects a value from dropdown

    <select id="country">
        <option value="india">India</option>
        <option value="usa">USA</option>
    </select>

Playwright Code
    await page.selectOption('#country','india');

Multiple Ways
    await page.selectOption('#country','india');
    await page.selectOption('#country',{label: 'India'});
    await page.selectOption('#country',{index: 1});

Checkboxes Handling    
    HTML
        <input type="checkbox" id="subscribe"> Subscribe </input>

    Playwright Code
        await page.check("#subscribe");

    Uncheck
        await page.uncheck('#subscribe');

    Verify
        await expect(page.locator('#subscribe')).toBeChecked();
        await expect(page.locator('#subscribe')).not.toBeChecked();

Radio Buttons
    HTML
        <input type="radio" name="gender" value="male"> Male
        <input type="radio" name="gender" value="female"> Female

    Code
        await page.check('input[value="male"]');


Alerts and Dialogs
    Types:
        Alert
        Confirm
        Prompt

    Example:
        page.on( 'dialog', async dialog => {
            console.log(dialog.message());
            await dialog.accept();
        });

    Trigger Action
        await page.click("#alertBtn");

    Dismiss Example:
        await dialog.dismiss();


File Upload
    HTML
        <input type="file" id="fileUpload">

    Code
        await page.setInputFiles("#fileUpload",'test-data/sample.txt');

File Download
    const [download] = await Promise.all([
        page.waitForEvent('download'),
        page.click('#downloadBtn')         // <a href="" id="downloadBtn">Download</a>
    ]);

    await download.saveAs('downloads/file.txt');


Hands-on Example
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Advanced UI Test Page</title>

        <style>
            body {
                font-family: Arial;
                padding: 40px;
                background: #f4f4f4;
            }

            .container {
                background: white;
                padding: 20px;
                border-radius: 10px;
                width: 400px;
            }

            h2 {
                margin-bottom: 20px;
            }

            label {
                display: block;
                margin-top: 15px;
            }

            select, input {
                margin-top: 5px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Advanced UI Handling</h2>

            <!-- Dropdown -->
            <label for="country">Select Country:</label>
            <select id="country">
                <option value="">--Select--</option>
                <option value="india">India</option>
                <option value="usa">USA</option>
                <option value="uk">UK</option>
            </select>

            <!-- Checkbox -->
            <label>
                <input type="checkbox" id="subscribe"> Subscribe to newsletter
            </label>

            <!-- Radio Buttons -->
            <label>Select Gender:</label>

            <label>
                <input type="radio" name="gender" id="male" value="male"> Male
            </label>

            <label>
                <input type="radio" name="gender" id="female" value="female"> Female
            </label>

        </div>

    </body>
    </html>


    import {test, expect} from '@playwright/test';

    test('Advanced UI Handling', async ({page})=>{
        await page.goto();
        await page.selectOption('#country','india');

        await page.check('#subscribe');
        await expect( page.locator('#subscribe') ).toBeChecked();

        await page.check('input[value="male"]');
        await expect( page.locator('#male') ).toBeChecked();

    });    
