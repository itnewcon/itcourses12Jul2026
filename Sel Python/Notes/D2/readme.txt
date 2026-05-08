Selenium Navigation Commands (Back, Forward, Refresh)

Learning Obectives
    Navigate Back
    Navigate Forward
    Refresh Page
    Handle multi-page navigation


What Are Navigation Commands?
    Clicking browser back button
    Clicking browser Forward button
    Clicking Refresh button


    Users go back from payment page
    Users refresh dashboard
    Users navigate between product pages

    Automation must verify all this behavior.


    from selenium import webdriver
    import time

    # Step 1: Launch Browser
    driver = webdriver.Chrome()

    # Step 2 Maximize Window
    driver.maximize_windo()

    driver.get("")
    print("Opened Google")
    time.sleep(2)

    driver.get("")
    print("Opened Wikipedia")
    time.sleep(2)

    driver.back()
    print("Navigate Back")
    time.sleep(2)

    driver.forward()
    print("Navigate Forward")
    time.sleep(2)

    driver.refresh()
    print("Page refreshed")
    time.sleep(2)

    driver.quit()


