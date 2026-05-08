Problem Statement
    Design and test a simple web-based login system using HTML and JavaScript, and automate its verification using Playwright.

The system consists of:
    A Login page (login.html) that accepts a username and password.
        The login page must contain input fields for username and password, and a Login button.
        When the user clicks the Login button:
            If the credentials are username: admin and password: admin123, the user should be redirected to dashboard.html.
            If the credentials are incorrect, an error message should be displayed.

    A Dashboard page (dashboard.html) that is accessible only after successful login.
        The dashboard page must display the text “Welcome Admin” after successful login.

    Testing Requirements
        The test should:
            Navigate to the login page.
            Enter valid credentials.
            Trigger the login functionality programmatically.
            Verify that the browser navigates to dashboard.html.
            Confirm that the dashboard content (“Welcome Admin”) is visible.
            The test should handle navigation explicitly without relying solely on automatic URL waiting.     

    Project Structure:
        login-dashboard-project/
        │
        ├── html/
        │   ├── login.html
        │   └── dashboard.html
        │
        ├── tests/
        │   └── login.spec.js
        │
        ├── playwright.config.js
        │
        ├── package.json
        │
        └── README.md


    1. html/login.html
        <!DOCTYPE html>
        <html>
            <head>
                <title>Login Page</title>
            </head>
            <body>
                <h1>Login</h1>

                <input id="username" placeholder="Username"><br><br>
                <input id="password" type="password" placeholder="Password"><br><br>

                <!-- Button must NOT submit a form -->
                <button type="button" onclick="login()">Login</button>

                <script>
                    function login() {
                        const user = document.getElementById("username").value;
                        const pass = document.getElementById("password").value;

                        if (user === "admin" && pass === "admin123") {
                            console.log("Login success. Redirecting...");
                            window.location.href = "dashboard.html";
                        } else {
                            alert("Login failed");
                        }
                    }
                </script>

            </body>
        </html>
        
    2.  html/dashboard.html
        <!DOCTYPE html>
        <html>
            <head>
                <title>Dashboard</title>
            </head>
        <body>
            <h1>Welcome Admin</h1>
        </body>
        </html>

    3. tests/login.spec.js
       const { test, expect } = require('@playwright/test');

        test('Login with valid credentials and navigate to dashboard', 
                async ({ page }) => { 
                    await page.goto('http://127.0.0.1:5500/html/login.html');
                    await page.fill('#username', 'admin');
                    await page.fill('#password', 'admin123');

                    await page.evaluate(() => {
                        login();
                    });

                    await page.waitForTimeout(2000);
                    const currentUrl = page.url();
                    console.log('Current URL:', currentUrl);
                    expect(currentUrl).toContain('dashboard.html');

                    await expect(page.locator('text=Welcome Admin')).toBeVisible();

                } 
        );


    4. playwright.config.js
        const { defineConfig } = require('@playwright/test');

        module.exports = defineConfig({
            testDir: './tests',
            timeout: 30000,
            use: {
                headless: false,
                browserName: 'chromium',
            },
        });
        


    This project demonstrates
        Client-side authentication logic
        Page redirection using JS
        Playwright automation without auto-wait navigation
        Simple UI validation
