Create Simple Login Test Script Project
Push to GitHub
See CI running
Download reports

Topic 22 – VSCode → GitHub → CI RUN


STEP 0: What We Are Building
   We will build a 
   Playwright project → run locally → push to GitHub 
                    → CI runs automatically → download reports. 


STEP 1: Create Project in VSCode
  Open  Visual Studio Code 
  Create Project Folder
        mkdir playwright-ci-cd-demo
        cd playwright-ci-cd-demo
        code .
 
    This opens project in VSCode. 
    # Initialize Project
        npm init -y
 
    # Install Dependencies
        npm install -D playwright @playwright/test allure-playwright
        npx playwright install
 
    Now Playwright + browsers installed. 

STEP 2: Create Folder Structure
    Inside VSCode create:
    
    playwright-ci-cd-demo/
    ├── tests/
    ├── .github/workflows/
    
STEP 3: Create login.html
    Create file: `login.html`
    This is our test application. 
    (Use your same HTML — already correct  )

        <!DOCTYPE html>
        <html lang="en">
        <head>
        <meta charset="UTF-8">
        <title>Custom Login Page</title>
        <style>
            body {
            font-family: Arial, sans-serif;
            padding: 2rem;
            background-color: #f2f2f2;
            }
            .container {
            max-width: 400px;
            margin: auto;
            padding: 2rem;
            background-color: #fff;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            }
            input[type="text"], input[type="password"] {
            width: 100%;
            padding: 0.5rem;
            margin: 0.5rem 0;
            }
            button {
            width: 100%;
            padding: 0.5rem;
            background-color: #28a745;
            color: white;
            border: none;
            }
            .message {
            margin-top: 1rem;
            color: green;
            }
        </style>
        </head>
        <body>
        <div class="container">
            <h2>Login</h2>
            <form id="loginForm">
            <input type="text" id="username" placeholder="Username" required />
            <input type="password" id="password" placeholder="Password" required />
            <button type="submit">Login</button>
            </form>
            <div id="message" class="message" style="display: none;">Login successful!</div>
        </div>


        <script>
            document.getElementById('loginForm').addEventListener('submit', function(e) {
            e.preventDefault();
            const user = document.getElementById('username').value;
            const pass = document.getElementById('password').value;
            if (user === 'admin' && pass === 'password') {
                document.getElementById('message').style.display = 'block';
            } else {
                alert('Invalid credentials');
            }
            });
        </script>
        </body>
        </html>

STEP 4: Create Test File
    File: `tests/login.spec.js`
    const { test, expect } = require('@playwright/test');
    const path = require('path');

    test('login success test', async ({ page }) =>  {
        // Open local HTML file
        const filePath = path.join(__dirname, '..', 'login.html');
        await page.goto('file://' + filePath);

        // Perform actions
        await page.fill('#username', 'admin');
        await page.fill('#password', 'password');
        await page.click('button');

        // Assertion
        await expect(page.locator('#message')).toBeVisible();
    });
    

    This test runs without server — directly using file:// 
    
STEP 5: Create Config File

    File: `playwright.config.js`

        const { defineConfig } = require('@playwright/test');
        module.exports = defineConfig({
        use: {
            headless: true,
            screenshot: 'on',
            video: 'on',
            trace:'on'
        },
        reporter: [
            ['list'],
            ['junit', { outputFile: 'results.xml' }],
            ['html', { outputFolder: 'playwright-report', open: 'never' }],
            ['allure-playwright', { outputFolder: 'allure-results' }]
        ],
        });
    

  STEP 6: RUN LOCALLY
        npx playwright test
        If this fails → CI will also fail 

        View Reports Locally
            npx playwright show-report

    Allure Report - Tested
        npx allure generate ./allure-results --clean -o ./allure-report
        npx allure open ./allure-report
 

    Try: if --clean is not supported
        npx allure generate allure-results -o allure-report
        
        Then Open Report
            npx allure open ./allure-report
    PS C:\vat\SW\CO\PlaywrightJS\P4\D22-Debugging\prj> npx playwright test
        Running 1 test using 1 worker
        ✓  1 tests\login.spec.js:4:1 › login success test (2.6s)
        1 passed (6.3s)

        To open last HTML report run:
        npx playwright show-report
`
STEP 7: Push Code to GitHub

    Part 1
        git download for windows - google it
        download installer and install with default options
        select gitbash also if shown

    Part 2
        login to github.com with gmail - for online repositories
        username - remember that username - it should be one word, no space
        email - remember the one which you used for github.com

        Configure git - VSCode Terminal
            > git --version
            > git config --list   
            > git config --global user.name "Your Name"
            > git config --global user.email "your@email.com"

            Verify Username and Email ?
                > git config --global user.name
                > git config --global user.email



    Go to  GitHub 
    Initialize Git  
    

        git init
        git add .
        git commit -m "Initial Playwright CI setup"
        
    # Connect Repo        
        git remote add origin https://github.com/itnewcon/A4CiCd.git
        git branch -M main
        git push -u origin main
 

 
    Example:
        git init
        git add .
        git commit -m "first commit"
        git branch -M main
        git remote add origin https://github.com/itnewcon/A4CiCd.git
        git push -u origin main

  STEP 8: Create GitHub Actions Workflow
    File:
        .github/workflows/playwright.yml
    
    Add This Code

name: Playwright Tests CI

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      # Checkout latest code
      - name: Checkout code
        uses: actions/checkout@v4

      # Setup Node.js (latest stable)
      - name: Setup Node.js
        uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: 'npm'

      # Install dependencies
      - name: Install dependencies
        run: npm ci

      # Install Playwright browsers + OS deps
      - name: Install Playwright Browsers
        run: npx playwright install --with-deps

      # Run tests
      - name: Run Playwright tests
        run: npx playwright test

      # Upload Playwright HTML Report
      - name: Upload Playwright HTML Report
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: playwright-html-report
          path: playwright-report
          retention-days: 7

      # Generate Allure Report
      - name: Generate Allure Report
        if: always()
        run: |
          npx allure generate ./allure-results --clean -o ./allure-report

      # Upload Allure Report
      - name: Upload Allure Report
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: allure-report
          path: allure-report
          retention-days: 7

      # Upload raw test results (screenshots, videos, traces)
      - name: Upload Test Results (Debugging)
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: test-results
          path: test-results
          retention-days: 7
        

----
Add this if you want to share it to someone allure reports.

- name: Deploy Allure Report to GitHub Pages
  if: always()
  uses: peaceiris/actions-gh-pages@v4
  with:
    github_token: ${{ secrets.GITHUB_TOKEN }}
    publish_dir: ./allure-report

Takes allure-report/
Pushes it to a special branch → gh-pages
GitHub hosts it as a website

git add .
git commit -m "Add Allure GitHub Pages deployment"
git push

Go to your repo on GitHub
    Click:
        Settings → Pages

    Under “Source”:
        Select:
            Deploy from branch
            Branch: gh-pages
            Folder: / (root)

    Click Save

    Push new code
    OR
    Re-run workflow from Actions tab

    After pipeline completes:

        Your report will be live at:
            https://YOUR_USERNAME.github.io/YOUR_REPO/
-----


 

Push Again    
    git add .
    git commit -m "Add GitHub Actions CI"
    git push
    

 

STEP 9: CI RUNS AUTOMATICALLY
    Now magic happens… 
    Go to GitHub
        1. Open repo
        2. Click  Actions tab 
        3. Click latest run


  You will see:
    *   Install dependencies
    *   Run tests
    *   Generate reports

 
  STEP 10: DOWNLOAD REPORTS
    Scroll down →  Artifacts 

    Download:
        * `playwright-report.zip`
        * `allure-report.zip`
 

    Open Report
        Extract → open:
            index.html
 
        Now you see full UI report 
 
















    STEP 11: Jenkins
        Install  Jenkins 

        Add Jenkinsfile

        In root folder:

        pipeline {
            agent any

            tools {
                nodejs "NodeJS_20"
            }

            stages {
                stage('Checkout') {
                steps {
                    git 'https://github.com/YOUR_USERNAME/playwright-ci-cd-demo.git'
                }
                }

                stage('Install') {
                steps {
                    sh 'npm ci'
                    sh 'npx playwright install --with-deps'
                }
                }

                stage('Test') {
                steps {
                    sh 'npx playwright test'
                }
                }

                stage('Report') {
                steps {
                    sh 'npx allure generate ./allure-results --clean -o ./allure-report'
                }
                }
            }
            }
 

 

  FINAL INTERVIEW FLOW (Say this confidently)

   First I test locally in VSCode. 
   Then I push code to GitHub. 
   GitHub Actions automatically runs Playwright tests. 
   Reports (HTML + Allure) are generated and uploaded as artifacts. 
   Team downloads and analyzes failures. 

 

  FINAL SUMMARY

  VSCode → Write test
  GitHub → Push code
  CI → Runs automatically
  Reports → Download & analyze

 

  PRO TIP (VERY IMPORTANT)

  Always ensure:

* Tests pass locally  
* No hardcoded paths  
* Use `file://` or deployed URL

 

If you want next level 
I can give you:

  Ready  GitHub repo (you just fork & run) 
   Common CI failures + solutions  (very important for interviews)
   Jenkins full UI setup step-by-step 
