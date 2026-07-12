Parallel & Cross-Browser Testing

Parallel Execution: Run multiple tests simultaneously to save time
Cross-Browser Testing: Ensure your application behaves consistently across 
                        many browsers

We will:
    Create Playwright project
    Add parallel execution
    Add cross-browser config
    Run tests locally
    Generate HTML report
    Push to GitHub
    Add GitHub Actions (CI)

Part 0 - What you need installed
    Install Node.js
        node -v
        npm -v

    Install Git - download git for windows [ next keep default ]
        PS C:\vat\SW\CO\PlaywrightJS> git --version
        git version 2.51.0.windows.1

    Install VSCode
        Open VSCode after installing

    
STEP 1 — Create Project in VS Code
    1. Open VS Code
        Click: File → Open Folder
        Create a new folder:
            prj
        Open it in VS Code.

        We are now inside our project folder

STEP 2 — Initialize Node Project
    Open Terminal inside VS Code:
        Terminal → New Terminal
    Run:
        npm init -y
    This creates:
        package.json        

STEP 3 — Install Playwright
    Run:
        npm i -D @playwright/test  OR   npm init playwright@latest

    Then install browsers:
        npx playwright install    [ installs Chromium, Firefox, WebKit ]

    Now Playwright is ready.        

STEP 4 — Create Folder Structure
    Inside your project create:
        prj/
        │
        ├── tests/
        ├── html/
                login.html
        ├── playwright.config.js
        └── package.json


    You can right-click in VS Code → New Folder / New File.

STEP 5 — Add Sample HTML Files
    Inside html/ folder create:
        login.html
            <!DOCTYPE html>
            <html>
            <head>
            <title>Login</title>
            </head>

            <body>

            <h1>Login Form</h1>

                <input id="username" placeholder="Username">
                <br><br>

                <input id="password" type="password" placeholder="Password">
                <br><br>

                <button onclick="login()">Login</button>

                <p id="message"></p>

            <script>
                function login() {

                    const username = document.getElementById("username").value;
                    const password = document.getElementById("password").value;

                    if(username === "admin" && password === "password"){
                        document.getElementById("message").innerText = "Login successful!";
                    }
                    else{
                        document.getElementById("message").innerText = "Login failed";
                    }

                }
            </script>

            </body>
            </html>

        contact.html
            <!DOCTYPE html>
            <html>
                <head>
                <title>Contact Us</title>
                </head>

            <body>

                <h1>Contact Form</h1>

                <input id="name" placeholder="Name" />
                <br><br>

                <input id="email" placeholder="Email" />
                <br><br>

                <button onclick="submitForm()">Submit</button>

                <p id="result"></p>

            <script>
                function submitForm() {
                    const name = document.getElementById("name").value;
                    const email = document.getElementById("email").value;

                    if(name && email){
                        document.getElementById("result").innerText = "Submitted";
                    } else {
                        document.getElementById("result").innerText = "Fill all fields";
                    }
                }
            </script>

            </body>
            </html>
    Save both files.


    Create Test Files
        tests/login.spec.js
            const { test, expect } = require('@playwright/test');
            const path = require('path');
            const fs = require('fs');

            test('custom login form - success scenario', async ({ page }) => {
            //const filePath = path.join(__dirname, '..', 'html/login.html');
            //const fileUrl = 'file://' + filePath;
            
            const filePath = path.resolve(__dirname, '../html/login.html');
            const fileUrl = 'file://' + filePath;
            await page.goto(fileUrl);

            await page.fill('#username', 'admin');
            await page.fill('#password', 'password');
            await page.click('button');

            await expect(page.locator('#message')).toBeVisible();
            await expect(page.locator('#message')).toHaveText('Login successful!');
            });

        tests/contact.spec.js
            const { test, expect } = require('@playwright/test');
            const path = require('path');

            test('Contact form submission', async ({ page }) => {

            const filePath = path.resolve(__dirname, '../html/contact.html');
            const fileUrl = 'file://' + filePath;

            await page.goto(fileUrl);

            await page.fill('#name', 'John');
            await page.fill('#email', 'john@example.com');
            await page.click('text=Submit');

            const result = page.locator('#result');

            await expect(result).toHaveText('Submitted');
            });

STEP 6 — Configure Parallel & Cross-Browser
    Open:


        FOR CI:
        playwright.config.js
            const { defineConfig } = require('@playwright/test');

            module.exports = defineConfig({
            testDir: './tests',
            timeout: 30000,
            retries: 1,

            workers: 3, // parallel execution in CI

            reporter: [
                ['html', { open: 'never' }]
            ],

            use: {
                headless: true
            },

            projects: [
                {
                    name: 'Chromium',
                    use: { browserName: 'chromium' }
                },
                {
                    name: 'Firefox',
                    use: { browserName: 'firefox' }
                }
            ]
            });


       
        What This Does
            workers: 3 → Runs tests in parallel
            projects → Runs tests in 2 browsers
            reporter → Generates HTML report    

        Run:
            npx playwright test

Part 8 - View HTML report
    After test finishes,
        npx playwright show-report

        http://localhost:9323 [ ctr+click ]


Part 9 - Make it CI Ready
    Now we connect to GitHub

    Git Account - github.com -> Login with gmail
        username - raviachievers
        email - remember the email

    Create GitHub Repository
        Do NOT initialize with README.

    Initialize 
        git init
        git add .
        git commit -m "Initial Playwright setup"

        Only Once -
            git config --global user.name "Your Name"
            git config --global user.email "your@email.com"

    Connect Local to GitHub
        git remote add origin https://github.com/YOUR_USERNAME/playwright-day17.git
        git branch -M main
        git push -u origin main

        [ Authenticate from browser only once ]

Part 10 - Add GitHub Actions (CI)     
    Inside project root create:
        .github/workflows
            playwright.yml

        name: Pw Tests

        on:
        push:
            branches: [ main ]
        pull_request:
            branches: [ main ]

        jobs:
        test:
            runs-on: ubuntu-latest

            steps:
            - name: Checkout code
                uses: actions/checkout@v3

            - name: Setup Node.js
                uses: actions/setup-node@v3
                with:
                node-version: 20

            - name: Install dependencies
                run: npm ci

            - name: Install Playwright browsers
                run: npx playwright install --with-deps

            - name: Run Playwright tests
                run: npx playwright test

            - name: Upload Playwright HTML Report
                if: always()
                uses: actions/upload-artifact@v4
                with:
                name: playwright-report
                path: playwright-report


                    
Push again:
    git add .
    git commit -m "Add CI workflow"
    git push

Go to GitHub -> Click Actions
    Tests running automatically  
    HTML report as artifact

    Now your project is:
        Parallel
        Cross-browser
        CI automated
        Production ready.  

Parallel Execution: workers 3
Cross-Browser Testing: projects: [ {browserName: 'Chromium'}, {} ]
    Each test runs once per browser.

CI - Continuous Integration
    Git
    GitHub
    GitHub Actions

    Now every push runs test automatically.



2. What playwright.yml Does
    name: Playwright Tests

    This is just the name shown in the GitHub Actions tab.

    When Does It Run?
    on:
    push:
        branches: [main]

    This means:

    Every time you git push to the main branch
    GitHub will automatically run this workflow

3. The Job Definition
    jobs:
        test:
            runs-on: ubuntu-latest

    This tells GitHub:
        Create a virtual machine
        Use Ubuntu Linux
        Run the job inside that machine

    Small typo in your file:
    It should be ubuntu-latest, not ubuntu-lates

4. The Steps Explained

    Each step runs in order:

    1 Checkout the code
        - uses: actions/checkout@v3

        Downloads your repository code into the virtual machine.

        Without this, GitHub wouldn’t have your project files.

    2 Setup Node.js
        - uses: actions/setup-node@v3
        with:
            node-version: 20

        Installs Node.js version 20 so npm and Playwright can run.

    3 Install dependencies
        - run: npm install

        Installs everything from package.json.

    4 Install Playwright browsers
        - run: npx playwright install --with-deps

        Installs:
            Chromium
            Firefox
            WebKit
            System dependencies required for Linux

        This is required in CI.

    5 Run the tests
        - run: npx playwright test

        This runs all your Playwright tests.

        If any test fails → the CI job fails 
        If all pass → CI is green 

    6 Upload HTML Report
        - uses: actions/upload-artifact@v3
        if: always()
        with:
            name: playwright-report
            path: playwright-report/

        This uploads the Playwright HTML report as a downloadable artifact.

        if: always() means:
        Even if tests fail, upload the report.

        So you can inspect failures.









5. What Happens After You Push

You run:
    git add .
    git commit -m "Add CI workflow"
    git push

Then:

    GitHub detects a push to main
    It starts a virtual machine
    Installs Node
    Installs dependencies
    Runs Playwright tests
    Uploads report

You can view this under:

    GitHub → Actions tab    