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