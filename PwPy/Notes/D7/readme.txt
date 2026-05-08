Waits & Synchronization

Learning Objectives
    Understand why waits are needed
    Use Playwright auto-wait feature
    Use explicit waits
    Handle slow loading elements
    Avoid flaky test failures

Why Waits Are Needed?
    Websites are dynamic
    Elements don’t load instantly
    If script runs faster → Test fails

Login button loads after 2 seconds
Script clicks immediately → Element not found → FAIL


Good News – Playwright Auto Wait
    Playwright (developed by Microsoft) automatically waits for:
        Element visible
        Element clickable
        Page loaded
        Navigation finished

    This is why Playwright is better than Selenium in many cases.

Types of Waits in Playwright
    Auto Wait (Default – Best)
        page.click("button")

        Playwright automatically waits until:
            Button is visible
            Button is enabled
            Button is stable

    Explicit Wait
        API response slow
        Animation delay
        Custom condition needed

Important Wait Methods
    wait_for_selector()
        Wait until element appears
            page.wait_for_selector("#login")

    wait_for_timeout()
        Hard wait (Not recommended usually)
            page.wait_for_timeout(3000)

    wait_for_load_state()
        page.wait_for_load_state("networkidle")

        Waits until network is idle.            

    wait_for_url()
        page.wait_for_url("**/dashboard")

Practical 1
test.py

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/login")
    page.wait_for_load_state("networkidle")

    print("Page Loaded Successfully")

    page.wait_for_timeout(3000)

    browser.close()


Practical 2 - wait for Element



from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/login")

    page.wait_for_selector("#username")

    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")


    page.click("button[type='submit']")

    page.wait_for_selector(".flash.success")

    print("Login Success Message Found")

    page.wait_for_timeout(3000)

    browser.close()

Practical 3 - Complete Operations
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://the-internet.herokuapp.com/login")

    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")

    page.click("button[type='submit']")

    page.wait_for_url("**/secure")

    success_msg = page.locator(".flash.success")

    expect(success_msg).to_be_visible()

    page.wait_for_timeout(3000)

    browser.close()