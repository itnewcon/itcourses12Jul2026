Title: Handle Alerts, Confirm, and Prompt Dialogs using Playwright

Objective:
    Automate a web page containing JavaScript dialog boxes (alert, confirm, prompt) 
    and handle them using Playwright.

Scenario
    You are testing a web application (dialogs.html) that contains:

    Alert box → shows message
    Confirm box → user accepts or cancels
    Prompt box → user enters text

Your task is to:
    Capture dialog message
    Accept dialogs
    Provide input for prompt
    Verify result displayed on page

HTML File (dialogs.html)

Save this file:

    <html>
    <head>
        <title>Dialogs Example</title>    
    </head>
    <body>
        <h2>Dialog Boxes</h2>

        <button id="alertBtn">Show Alert</button>
        <button id="confirmBtn">Show Confirm</button>
        <button id="promptBtn">Show Prompt</button>

        <p id="result"></p>

        <script>
            const result = document.getElementById('result');

            document.getElementById('alertBtn').onclick = () => {
                alert('This is an alert!');
                result.textContent = 'Alert was shown';
            };

            document.getElementById('confirmBtn').onclick = () => {
                const confirmed = confirm('Do you confirm?');
                result.textContent = confirmed ? 'Confirmed!' : 'Cancelled!';
            };

            document.getElementById('promptBtn').onclick = () => {
                const answer = prompt('Please enter your name:', 'Guest');
                result.textContent = answer ? `Hello, ${answer}!` : 'Prompt cancelled';
            };
        </script>
    </body>
    </html>

Important Concept

By default, Playwright auto-dismisses dialogs
    So you MUST handle them using:
        page.on('dialog', ...)

Playwright Test (Fixed & Complete): Test and RUN
    import { test, expect } from '@playwright/test';

    test('Handle Alert, Confirm, Prompt dialogs with page.once', async ({ page }) => {

        // Open local HTML file
        // await page.goto('file:///C:/Users/YourName/Desktop/dialogs.html');
        await page.goto('http://127.0.0.1:5500/P3/D14-AdvEleHandling/alert/dialogs.html');

        // ALERT 
        page.once('dialog', async dialog => {
            console.log('Alert Message:', dialog.message());
            await dialog.accept();
        });
        await page.click('#alertBtn');
        await expect(page.locator('#result')).toHaveText('Alert was shown');


        // CONFIRM 
        page.once('dialog', async dialog => {
            console.log('Confirm Message:', dialog.message());
            await dialog.accept();   // or dialog.dismiss() to cancel
        });
        await page.click('#confirmBtn');
        await expect(page.locator('#result')).toHaveText('Confirmed!');


        // PROMPT 
        page.once('dialog', async dialog => {
            console.log('Prompt Message:', dialog.message());
            await dialog.accept('Yuvan');   // input value
        });
        await page.click('#promptBtn');
        await expect(page.locator('#result')).toHaveText('Hello, Yuvan!');

    });

Step-by-Step Execution
    Step 1 — Save HTML file

    Save as:
        dialogs.html

    Step 2 — Get file path

    Example:
        file:///C:/Users/YourName/Desktop/dialogs.html

    Step 3 — Run test
        npx playwright test

    Expected Output

    Console:
        Alert message: This is an alert!
        Confirm message: Do you confirm?
        Prompt message: Please enter your name:

    UI Result:
        Alert → "Alert was shown"
        Confirm → "Confirmed!"
        Prompt → "Hello, Yuvan!"

Common Mistakes (IMPORTANT)
    Wrong:
        page.on('dialog', ...)

        (Triggers multiple times → issues)

    Correct:
        page.once('dialog', ...)

    Typo in your code:
        async dialgo =>

    Correct:
        async dialog =>

Interview Explanation (Simple)
    You can say:
        "Playwright auto-dismisses dialogs, so I handled them using page.once('dialog'). I captured messages, accepted alerts, handled confirm dialogs, and passed input to prompt. Then I validated UI results using assertions."

    Bonus (if interviewer asks)
        Reject confirm:
            await dialog.dismiss();

        Cancel prompt:
            await dialog.dismiss();

