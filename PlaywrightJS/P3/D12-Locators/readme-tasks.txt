Step 1: Create Project Folder
    playwright-demo
    Open in VS Code

Step 2: Initialize Node Project
    npm init -y

Step 3: Install Playwright
    npm init playwright@latest
    Select:
        JavaScript
        Yes (tests folder)
        Install browsers ✔
Step 4: Replace Test File
    Replace default test with your:
        tests/login-role.spec.js

Step 5: Add HTML File
    Place index.html in root folder:

    playwright-demo/
    │
    ├── index.html
    ├── tests/
    │   └── login-role.spec.js

4. Run Test
    Run all tests:
        npx playwright test

Run in UI mode:
    npx playwright test --ui
Run with browser visible:
    npx playwright test --headed    

What You Are Learning Here

    This example covers:
        getByRole
            heading
            button
            radio
            checkbox

        getByLabel
            Email
            Password

        getByPlaceholder
            Search field    

1. Final Working HTML (index.html)
    Save this as index.html

    <!DOCTYPE html>
    <html>
    <head>
        <title>Role Based</title>
    </head>
    <body>

        <h1>Login Page</h1>

        <form id="login-form" onsubmit="handleLogin(event)">
            <label for="email">Email</label>
            <input id="email" type="email" name="email" />
            <br><br>

            <label for="password">Password</label>
            <input id="password" type="password" name="password" />
            <br><br>

            <p>Select Role:</p>

            <input type="radio" id="user" name="role" value="user" />
            <label for="user">User</label>

            <input type="radio" id="admin" name="role" value="admin" />
            <label for="admin">Admin</label>

            <br><br>

            <input type="checkbox" id="remember" />
            <label for="remember">Remember Me</label>

            <br><br>

            <button type="submit">Login</button>
        </form>

        <br>

        <input
            type="text"
            placeholder="Search"
            aria-label="Search field"
        />

        <p id="message"></p>

        <script>
            function handleLogin(event) {
                event.preventDefault();
                document.getElementById('message').textContent =
                    'Login successful!';
            }
        </script>

    </body>
    </html>

2. Playwright Test File

    Create folder: tests
    Create file: tests/login-role.spec.js

    import { test, expect } from '@playwright/test';
    import path from 'path';

    test('Role based UI test', async ({ page }) => {

        // Open local HTML file
        // const filePath = 'file://' + path.resolve('./index.html');
        // await page.goto(filePath);
        await page.goto("");

        // Heading
        await expect(
            page.getByRole('heading', { name: 'Login Page' })
        ).toBeVisible();

        await page.waitForTimeout(1000);

        // Fill email & password
        await page.getByLabel('Email').fill('test@test.com');
        await page.waitForTimeout(1000);

        await page.getByLabel('Password').fill('12345');
        await page.waitForTimeout(1000);

        // Select radio
        await page.getByRole('radio', { name: 'Admin' }).check();
        await page.waitForTimeout(1000);

        // Checkbox
        await page.getByRole('checkbox', { name: 'Remember Me' }).check();
        await page.waitForTimeout(1000);

        // Click Login
        await page.getByRole('button', { name: 'Login' }).click();
        await page.waitForTimeout(1000);

        // Validate message
        await expect(
            page.getByText('Login successful!')
        ).toBeVisible();

        await page.waitForTimeout(1000);

        // Placeholder
        await page.getByPlaceholder('Search').fill('Playwright');
        await page.waitForTimeout(1000);
    });