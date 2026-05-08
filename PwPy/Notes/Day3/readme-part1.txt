Playwright Architecture & Browser Handling

Learning Objectives
    How Playwright works internally
    How browsers are controlled
    Headless vs Headed mode
    How to open multiple browsers
    How to open multiple tabs

PART 1: Playwright Architecture
    Python Script -> Playwright Engine -> Browser (Chromium/ Firefox/ Webkit)

    Your Python script does not directly control Chrome.
    It talks to Playwright.
    Playwright talks to the browser engine
        Python → Playwright → Browser

    That’s why we import:
        from playwright.sync_api import sync_playwright

    sync = runs step by step
    async = runs in parallel (advanced)

PART 2: Browser Types
    Playwright supports:
        Chromium (Chrome, Edge)
        Firefox
        WebKit (Safari engine)

    test multiple browsers.
    That is called Cross-Browser Testing

Part 3 : Hands On

    from playwright.sync_api import sync_playwright

    def launch_browser():
        with sync_playwright() as p:
            browser1 = p.chromium.launch(headless=False)
            page1 = browser1.new_page()
            page1.goto("https://www.google.com")
            page1.wait_for_timeout(2000)
            browser1.close()

            browser2 = p.firefox.launch(headless=False)
            page2 = browser2.new_page()
            page2.goto("https://www.google.com")
            page2.wait_for_timeout(2000)
            browser2.close()


    if __name__ == "__main__":
        launch_browser()

    #Run : python browsertypes.py


Practical 2: Headless vs Headed Mode
    What is Headed Mode? Browser visible
        headless=False

    What is Headless Mode? Browser runs in background (no UI)
        headless=True

    browser = p.chromium.launch(headless=True)

    Headless mode is used in:
        CI/CD pipelines
        Servers
        Faster exeuction

    In companies, tests usually run headless.

Practical 3: Open Multiple Tabs
    from playwright.sync_api import sync_playwright

    def launch_browser():
        with sync_playwright() as p:
            browser1 = p.chromium.launch(headless=False)
            page1 = browser1.new_page()
            page1.goto("https://www.google.com")
            
            page2 = browser.new_page()
            page2.goto("https://example.com")

            page1.wait_for_timeout(3000)
            browser.close()

        if __name__ == "__main__":
            multiple_tabs()

    One browser
    Multiple tabs
    Each tab = new_page()

    This is how testers simulate user behavior.
    

Practical 4: Open Multiple Websites Using Loop
     websites = ["https://google.com", "https://example.com"]
     for site in websites:


if browser not installed:
    playwright install        