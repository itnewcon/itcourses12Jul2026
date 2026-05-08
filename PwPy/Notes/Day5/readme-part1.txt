Locators Deep Dive
    we clicked and typed on websites
    How does automation know WHERE to click? Locators

Learning Objectives
    What locators are
    CSS selectors
    XPath
    Playwright smart locators (text, role, label)
    How to choose BEST locator

What Are Locators?
    Locator = Address of element on webpage

    Example:
        Login Button
        Username Input
        Password Input

        Without locator -> Automation is blind
        With locator -> Automation is accurate

    

Types of Locators in Playwright
    CSS Selector
        page.locator("#username")

    XPath
        page.locator("//input[@id='username']")     <input id="username" 

    Text Locator
        page.get_by_text("Login")

    Role Locator 
        page.get_by_role("button", name="Login")               <input type=button name="Login"

    Label Locator
        page.get_by_label("Username")
        <label for="username" >
        <input type="text" id="username"

    Modern automation prefers:
        Role
        Label
        Text

        Instead of only CSS or XPath

PART 2 – Inspect DOM
    Open Chrome
    Open Login Page
        https://the-internet.herokuapp.com/login
    RC -> Inspect
        <input id="username" name="username">

        CSS:
            #username
        
        XPath:
            '//*input[@id="username"]'


        
HANDS-ON PRACTICALS
    locators.py
        from playwright.sync_api import sync_playwright

        def locator_demo():
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=False)
                page = browser.new_page()

                page.goto("https://the-internet.herokuapp.com/login")

                # CSS Locator
                page.locator("#username").fill("tomsmith")   # <input type='text' id='username'></input>

                # XPath Locator
                page.locator("//input[@id='password']").fill("SuperSecretPassword!")    # <input type='password' id='password'></input>

                # Button click
                page.locator("button[type='submit']").click()   <button type="submit">Login</input>

                page.wait_for_timeout(4000)
                browser.close()

        if __name__ == "__main__":
                locator_demo()




Playwright Smart Locators
    smart_locators.py


from playwright.sync_api import sync_playwright

def smart_locator_demo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/login")

        # Label locator
        page.get_by_label("Username").fill("tomsmith")

        page.get_by_label("Password").fill("SuperSecretPassword!")

        # Role locator
        page.get_by_role("button", name="Login").click()
        page.wait_for_timeout(4000)
        browser.close()

if __name__ == "__main__":
    smart_locator_demo()