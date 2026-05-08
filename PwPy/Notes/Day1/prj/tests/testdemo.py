from playwright.sync_api import sync_playwright

# sync_playwright() ? starts playwright
# chromium.launch() ? opens browser
# headless = False ? We see browser
# page.goto() ? open website
# page.title() ? it will give use the title  <title> </title>

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://www.google.com")

    print("Page title is: ",page.title())     
    page.wait_for_timeout(3000)
    
    browser.close()


