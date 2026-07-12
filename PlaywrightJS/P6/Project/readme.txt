Project Topic:
    E-Commerce Website testing Automation

    Project Name: Automated Testing Framework for Online shopping website
    https://automationexercise.com (signup, login, cart, products and checkout flows)
    https://www.demoblaze.com


An e-commerce company manually test their shopping websites before every release
    User Registration
    Login
    Product Search
    Add Prodcut to Cart
    Checkout Process
    Logout
    Validation of UI elements

The framework should generate reports and screenshots for failed cases

Learning Objectives
    Create PW from scratch
    Organize automation framework structure
    Use locators effectively
    Implement assertions
    Handle waits and synchronization
    Capture screenshots
    Generate HTML reports
    Execute multiple test files
    Automate end-to-end business flow

Software Requirements
    Node.js
    Create project: pwecommerceproject
    Initialize Project: npm init -y
    Install Playwright: npm init playwright@latest
        JavaScript
        tests - yes
        GitHub - now
        Install Browsers - yes

    Project Structure
        PlaywrightEcommerceProject
        |
        |-- tests
        |     |-- login.spec.js
        |     |-- registration.spec.js
        |     |-- cart.spec.js
        |     |-- checkout.spec.js
        |
        |-- playwright.config.js
        |
        |-- package.json
        |
        |-- screenshots
        |
        |-- test-results

    Create First Test
        login.spec.js
            const {test, expect } = require('@playwright/test');
            test('', async({page})=>{

                page.locator("").fill("sample@gmail.com")
                page.locator("").fill("password123") 

                page.click("");

                await expect(page).toHaveURL(//);
            });


        npx playwright test

    Login Testing
        TC ID	Scenario	        Expected
        TC05	Valid login	        User logged in
        TC06	Invalid password	Error shown
        TC07	Blank login	        Validation        

    Registration Testing
        TC ID	Scenario	        Expected
        TC01	Open signup page	Page loads
        TC02	Enter valid details	Account created
        TC03	Missing email	    Validation shown
        TC04	Existing email	    Error displayed

    Product Testing
        TC ID	Scenario	        Expected
        TC08	Search product	    Results shown
        TC09	Open product page	Product displayed
        TC10	Add product	        Cart updated

    Cart Testing
        TC ID	Scenario	        Expected
        TC11	Add multiple items	Cart count updated
        TC12	Remove product	    Product removed

    Checkout Testing
        TC ID	Scenario	        Expected
        TC13	Proceed checkout	Success
        TC14	Verify total	    Correct amount

Create Cart Test
    cart.spec.js

    const { test, expet } = require('@playwright/test');
    test('', async({page}) => {
        await page.goto('https://automationexercise.com');
        await page.click("");
        await page.locator('').first().hover();

        await page.locator('').first().click();

        await expect( page.locator('')).toBeVisible();
    });


    playwright.config.js
        use:{
            screenshot:'only-on-failure',
            trace:'on-first-retry'
        }



Mini Challenge
    automate:
        Login
        Search Product
        Add 2 Products
        Open Cart
        Validate Total
        Logout




Included Modules
    User Management
    User Registration
    User Login
    Logout
    Account Validation
    Product Management
    Search Products
    View Product Details
    Product Category Navigation
    Product Verification
    Shopping Cart
    Add Product to Cart
    Remove Product
    Update Quantity
    Verify Cart Values
    Checkout
    Proceed to Checkout
    Address Verification
    Payment Simulation
    Order Placement
    UI Validation
    Navigation Validation
    Footer Validation
    Menu Validation
    Responsive Components
    Reporting
    HTML Reports
    Screenshots
    Logs

4. Out of Scope
These functionalities are NOT required:
    Database Validation
    Performance Testing
    Security Testing
    API Testing
    Mobile Automation
    Load Testing

5. Functional Requirements
FR-01 User Registration

System should allow users to create new accounts.

Requirements:
    Enter Name
    Enter Email
    Create Password
    Fill Address Information
    Submit Registration
    Validate Successful Registration
    FR-02 Login Functionality

System should authenticate registered users.

Requirements:
    Valid Login
    Invalid Login
    Empty Credentials
    Error Message Validation
    FR-03 Product Search

System should allow product searching.

Requirements:
    Search by Product Name
    Display Matching Results
    Product Visibility Validation
    FR-04 Cart Operations

Requirements:
    Add Single Product
    Add Multiple Products
    Remove Product
    Verify Cart Count
    Verify Total Price
    FR-05 Checkout Flow

Requirements:
    Open Cart
    Proceed Checkout
    Verify Address
    Place Order
    Verify Confirmation

6. Non Functional Requirements
    Framework should support:
        Cross Browser Execution
        Reusability
        Maintainability
        Faster Execution
        Reporting
        Screenshots
        Parallel Execution

7. Assumptions
    Internet connection available
    Website accessible
    Test data available
    Browser installed
    Playwright installed
8. Constraints
    Public demo website
    Dynamic content may change
    Payment flow is simulated
    No backend access
9. Test Data Requirements
    Registration Data
    Name: Test User
    Email: testuser123@gmail.com
    Password: Password123
    Invalid Login
    Email: wrong@gmail.com
    Password: abc123
    Search Data
    Men Tshirt
    Blue Top
    Winter Top


10. Automation Deliverables

Students should submit:

Source Code
Playwright Framework
Test Cases
Documented Test Cases
Reports
HTML Reports
Screenshots
Failure Screenshots
Execution Proof
Demo Execution Video