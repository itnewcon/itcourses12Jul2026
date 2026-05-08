Assertions & Validations

Goal: Learn how to verify test results

Till now,
    we learned how to open browser, click, type, and locate elements.
    But real testing question is: How do we know test PASSED or FAILED? Answer = Assertions

Learning Objectives
    What is Assertion
    Hard vs Soft Assertion
    Title, Text, URL Validation
    Visibility & Enable Validation

Today we move from Automation → Testing Automation.

What is Assertion?
    Assertion means VERIFYING expected result vs actual result

    Expected → Login Successful
    Actual → What website shows

    If match → PASS
    If not match → FAIL

    Automation without assertion = Just browser control


Hard vs Soft Assertions
    Hard Assertions : Stops test immediately if fails
    assert "Login" in page.title()

    Soft Assertion
        Collects multiple failures and shows at end
    
    “In Playwright basic scripts → Mostly Hard Assertions used."



Types of Assertions

    Title Assertion
        Check page title

    URL Assertion
        Check correct page opened

    Text Assertion
        Check message text

    Visibility Assertion
        Check element visible

    Enable Assertion
        Check button enabled


Hands On

Practical 1 - Verify Page Title
    assertion.py

        from playwright.sync_api import sync_playwright

        def title_assertion_demo():
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=False)
                page = browser.new_page()

                page.goto("https://google.com")

                assert "Google" in page.title()

                print("Title validation passed")

                page.wait_for_timeout(3000)
                browser.close()

        if __name__ == "__main__":
            title_assertion_demo()

        “If assertion fails → Script stops → Test Failed.”



Practical 2 - Verify Login Success Message
    login.py

    from playwright.sync_api import sync_playwright

    def login_assertion():
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()

            page.goto("https://the-internet.herokuapp.com/login")

            page.fill("#username", "tomsmith")
            page.fill("#password", "SuperSecretPassword!")
            page.click("button[type='submit']")

            success_text = page.locator("#flash").inner_text()
            assert "You logged into a secure area!" in success_text

            print("Login assertion PASSED")
            page.wait_for_timeout(4000)
            browser.close()

    if __name__ == "__main__":
        login_assertion()

Practical 3 - URL Assertion        
    assert "secure" in page.url

    Very useful after login or navigation

Practical 4 – Element Visibility Assertion
    assert page.locator("#flash").is_visible()    

    Used to check popup, messages, buttons, etc


Practical 5 – Element Enabled Assertion
    assert page.locator("button[type='submit']").is_enabled()

Real Login Test Flow:
    Step 1 → Open Login Page
    Step 2 → Enter Username
    Step 3 → Enter Password
    Step 4 → Click Login
    Step 5 → Assert URL
    Step 6 → Assert Success Message
    Step 7 → Assert Logout Button Visible


    