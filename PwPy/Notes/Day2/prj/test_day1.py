from playwright.sync_api import sync_playwright  

def test_open_website():
    with sync_playwright() as p:     # sync_playwright ? it starts playwright engine
            
            # Launch a browser
            browser = p.chromium.launch(headless=False)  # opens Chrome browser

            # Create a new page
            page = browser.new_page()  # opens a new tab

            # Navigate to page
            page.goto("https://google.com")

            # Get the page title
            print("Page title is : ", page.title())

            # wait for 3 seconds
            page.wait_for_timeout(3000)

            # close browser
            browser.close()

if __name__ == "__main__":
      test_open_website()            

# This is REAL automation.
# Browser + code + validation