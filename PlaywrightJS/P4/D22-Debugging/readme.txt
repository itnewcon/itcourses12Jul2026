Script: CI/CD integration with Playwright

Today we are integrating Playwright automation into CI/CD pipelines

We will learn:
    Run tests in GitHub Actions
    Run tests in Jenkins
    Attach HTML and Allure reports in CI

    Goal: Every code push should automatically run tests.

Concept:
    What is CI/CD?”
        CI = Continuous Integration → Run tests on every code change
        CD = Continuous Delivery → Deploy after testing
    
    So today: Code push → Tests run automatically → Report generated


Project structure:
    Our project should look like this:
    your-project/
    ├── tests/
    ├── playwright.config.js
    ├── package.json
    ├── index.html
    └── .github/workflows/playwright.yml

    This YAML file is the brain of GitHub CI
    
Part 1: GitHub Actions (Easiest CI)

Step 1: Create workflow file
    We create a YAML file inside .github/workflows
        playwright.yml
        on:
            push:
                branches: [ main ]
            pull_request:
                branches: [ main ]
    
    Machine Setup:
        runs-on: ubuntu-latest

        GitHub gives us a Linux Machine

    Step 1: Checkout Code
        uses: actions/checkout@v3

        Downloads your repo into CI machine

    Step 2: Setup Node.js

        uses: actions/setup-node@v3
        with:
            node-version: 20        

        Installs Node.js environment

    Step 3: Install Dependencies
        npm ci

        Installs exact dependencies (faster than npm install)

    Step 4: Install Browsers
        npx playwright install --with-deps

        Installs Chrome, Firefox, WebKit + OS dependencies

    Step 5: Run Tests
        npx playwright test

        Executes all automation tests

    Step 6: Upload HTML Report
        if: always()

        run even if tests fail

        uploads report to GitHub
        uses: actions/upload-artifact@v3

    Step 7: Generate Allure Report
        npx allure generate ./allure-results --clean -o ./allure-report

        Creates advanced report

    Step 8: Upload Allure Report
        Now both reports are downloadable from GitHub UI

    
How to View Report
    After pipeline runs:
    Go to GitHub → Actions tab
    Click latest run
    Scroll to Artifacts
    Download:
        playwright-report
        allure-report  

    Open index.html  