Step 1: Create Project Folder
Step 2: Initialize Node Project
        npm init -y
Step 3: Install Playwright
        npm init playwright@latest                
        JavaScript
        tests folder = yes
        GitHub actions = no
        Install browsers = yes

Step 4: Open Project in VSCode
Step 5: Create Folder Structure
        Create manually:

        AutomationExerciseProject
        |-- pages
        |      |-- LoginPage.js
        |      |-- ProductPage.js
        |      |-- CartPage.js
        |
        |-- tests
        |      |-- login.spec.js
        |      |-- search.spec.js
        |      |-- cart.spec.js
        |      |-- checkout.spec.js
        |
        |-- playwright.config.js
        |
        |-- package.json

Step 6: Configure Playwright
    import { defineConfig } from '@playwright/test';

    export default defineConfig({

    testDir: './tests',

    timeout: 60000,

    use: {

        baseURL: 'https://automationexercise.com',
        headless: false,
        screenshot: 'only-on-failure',
        trace: 'on-first-retry'

    },
        reporter: [['html']]
    });        

Step 7: Create Login Page Object    
    pages/LoginPage.js

    exports.LoginPage = class LoginPage{
        constructor(page){
            this.page = page;
            this.signupLogin = page.locator("");
            this.email = page.locator("");
            this.password = page.locator("");
            this.loginBtn = page.locator("[data-qa='login-button']");
        }

        async openLogin(){
            await this.signupLogin.click();
        }

        async login(email,password){
            await this.email.fill(email);
            await this.password.fill(password);
            await this.loginBtn.click();
        }


    }

Step 8: Create Product Page
    pages/ProductPage.js
       exports.ProductPage = class ProductPage {     
            async searchProduct(product){ }
       }

Step 9: Create Cart Page
    Create: pages/CartPage.js

       exports.CartPage = class CartPage {
            ??    


            async addFirstProduct(){ }
                await this.firstProduct.hover();
                await this.addCart.click();
       }    

Step 10: Login test
    const { test, expect } = require('@playwright/test');

    const { LoginPage } = require('../pages/LoginPage');

    test('User Login', async ({ page }) => {

    await page.goto('/');

    const login =  new LoginPage(page);

    await login.openLogin();

    await login.login(
        'test123@gmail.com',
        'password123'
    );

    await expect(page).toHaveURL(/login/);

    });


Step 11: Search Product Test
    tests\search.spec.js

Step 12: Cart Test
    Create: tests\cart.spec.js



Step 13: Checkout Flow
    tests/checkout.spec.js

Step 14: Run Tests    
    npx playwright test --headed
    npx playwright test login.spec.js

Step 15: Generate Report
    npx playwright show-report

    login passed



This project teaches POM + reusable framework + reporting + assertions + end-to-end testing
