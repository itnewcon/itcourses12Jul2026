Writing Maintainable and Scalable Scripts
Optimizing Execution Time,
Handling Flaky Tests,
Managing Test Artifacts

Write reusable Playwright automation
Follow framework design standards
Reduce Execution Time
Identify Flaky Tests
Generate Reports, Screenshots, Videos, traces
Build enterprise-level automation frameworks

Part 1
    Writing Maintainable and Scalable Scripts

    Imagine project has :
        10 test cases

    after 1 year:
        1000 test cases

    if code is not organized:
        Huge maintenance problem

    Every UI change breaks many scripts

That is why we follow Best Practices

Example:
    const { test } = require('@playwright/test');

    test('Login Test', async ({ page }) => {

        await page.goto('https://example.com');

        await page.fill('#username','admin');

        await page.fill('#password','admin123');

        await page.click('#login');

    });

Problem:
    Locators are hardcoded
    No reusability
    Difficult maintenance


    const {test} = require('@playwright/test')
    const LoginPage = require('../pages/LoginPage');

    test(
        'Login Test', async ({ page }) => {

        const login = new LoginPage(page);

        await login.openApplication();

        await login.login(
            'admin',
            'admin123'
        );
    }
    );

Advantages:
    Reusable
    Easy maintenance
    Scalable
    Industry standard


Page Object Model (POM)
    What is POM ?
        One Page = One Class

    Example:
        Login Page
        Search Page
        Cart Page
        Checkout Page

    Each page has locators
    methods
    actions

Folder Structure
    project
    │
    ├── pages
    │   ├── LoginPage.js
    │   ├── HomePage.js
    │
    ├── tests
    │   ├── login.spec.js
    │
    ├── playwright.config.js    


LoginPage.js
class LoginPage {

    constructor(page){

        this.page = page;

        this.username =  page.locator('#username');

        this.password = page.locator('#password');

        this.loginButton =  page.locator('#login');
    }

    async login(user, pass){

        await this.username.fill(user);

        await this.password.fill(pass);

        await this.loginButton.click();
    }
}

module.exports = LoginPage;



