UI Automation with Playwright

Today we will learn how machines can perform repetitive testing tasks automatically 
and how Playwright helps us automate browsers just like a real user

Part 1: Introduction to Automation
    Every day
        Login
        Search Product
        Add to Cart
        Checkout
        Logout

    It takes approximately 5 mins per test case

    What if you have 200 test case.
        15+ hours

    can a tester do this every day manually ?
    very difficult

    This is where automation becomes valuable.


What is Automation Testing ?
    Automation Testing means using software 
    tools to automatically execute test cases and verify expected results.

    Instead of:
        Tester Opens Browser
        Tester Enters Username
        Tester Clicks Login
        Tester Verifies Dashboard

    Automation Script does:

        Open Browser
        Enter Username
        Enter Password
        Click Login
        Verify Dashboard
        Generate Report

        Automatically.

    Why Automation?
        Why do companies spend millions on automation?
        Because software changes constantly.
        New features are released frequently
        Manual testing alone cannot keep up.

    Benefits of Automation
        1. Faster Execution
        2. Reusable
        3. Better Coverage
        4. More Accurate
        5. CI/CD Integration

    Limitations of Automation
        it is not replacement for human intelligence.

        Automation Cannot Judge User Experience
        Maintenance Cost
        Initial Investment
            Tools
            Frameworks
            Training
            Development effort

    Regression Testing
    Smoke Testing
    repetitive work
    CI/CD


Part 2 - Playwright Fundamentals
    Playwright is a modern automation framework developed by Microsoft.

    It allows us to automate browsers and test web applications

What Can Playwright Do?

    Playwright can:
        ✓ Open browsers
        ✓ Click buttons
        ✓ Enter text
        ✓ Select dropdowns
        ✓ Upload files
        ✓ Download files
        ✓ Handle popups
        ✓ Take screenshots
        ✓ Execute API tests
        ✓ Generate reports

    Suppose you want to automate:

        Login
        Search Product
        Add to Cart
        Checkout
        Logout

    Playwright can perform all these actions automatically.        


Why Playwright Became Popular
    Auto Waiting
    Fast Execution
    Modern Framework

Built-in Features
    Assertions
    Reporting
    screenshots and videos

Playwright Architecture
    Tester
        Playwright Script
            Playwright Engine
                Browser
                    Application


    Tester Writes: Click Login Button
        Playwright understands command
        Browser perfoms click
        Application responds
        Playwright validates result

    Chrome Firefox Edge

    Cross Browser Testing
        Write one script and run it across all major browsers

Headed vs Headless Execution
    Headed Mode
        Browser Visible

        headles:false

    Headless Mode
        Browser hidden
        used CI/CD
        headles:true     

Playwright Test Runner
    Playwright comes with its own test runner

    Responsibilities:
        Execute tests
        Generate reports
        Retry failed tests
        Run parallel tests

    test('', async ({page}) => {

    });


Part 3 - Core Concepts
    Locators ? Locators help identify elements

    By Role
        page.getByRole('button')

    By text 
        page.getByText('Login')

    By Label
        page.getByLabel('Username')

    CSS Selector
        page.Locator('#username')
    
    XPath
        page.locator('//button')

Best Practice
    Recommended Order:
        getByRole()
        getByLabel()
        getByText()
        CSS
        XPath    

Actions:
    Click
        await page.click()

    Fill
        await page.fill()

    Select Dropdown
        await page.selectOption()

    Check Checkbox
        await page.check()

    Upload File
        await page.setInputFiles()


Assertions
    Assertions verify expected behavior
    Automation performs actions only
    With Assertions: Automation validates outcome

Verify text
    await expect(element).toHaveText()
    await expect(page).toHaveTitle()
    await expect(page).toHaveURL()

Verify visibility
    await expect(element).toBeVisible()





Part 4: Live Demo
    Build Login Automation Script
    Create Project - npm init playwright@latest
    Live Website
    reporter: [['json']]