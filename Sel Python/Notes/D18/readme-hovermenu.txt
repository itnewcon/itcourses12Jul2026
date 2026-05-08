Mouse hovering on menus and sub menus and windows handle.

Login Forms
Locators
Waits
Alerts
Frames

But in real applications like:
    Amazon, Flipkart, Banking apps

    You will see: Menus that open on mouse hover
    Links that open in new winsows or tabs

    Today we will learn:
        Mouse Hover (Actions class)
        Windows Handling (Switch between tabs)

    These are very important real-time interview topics:

    Have you seen when you move mouse on menu and dropdown appears?
    Flipkart -> Electronics
    Amazon -> Account & Lists

    That is called Mouse Hover Action

Part 1 - Mouse Hover
    What is Mouse Hover ?

    Mouse Hover means:
        Move mouse pointer over an element
        Without clicking

    This triggers:
        Dropdown menus
        Hidden options

    Which class we use ?
        In selenium:
            ActionChains

        Flipkart menu:
            Electronics → Mobiles → iPhone                    
            To access submenu, first we must: Hover on Electronics

Hands-On
    Hover on menu and print submenu text.
        from selenium import webdriver
        # This is used to control the browser (Chrome, Edge, etc.)

        from selenium.webdriver.common.by import By
        # Used to locate elements on a webpage (like XPATH, ID, NAME)

        from selenium.webdriver.common.action_chains import ActionChains
        # Used for advanced actions like: mouse hover, drag & drop, right click

        import time
        # Used to pause execution using sleep()

        def test_mouse_hover():
        # This function contains all automation steps

            driver = webdriver.Chrome()  # Selenium creates a new browser instance
            driver.get("https://www.flipkart.com/")

            driver.maximize_window() 
            time.sleep(3)

            actions = ActionChains(driver)  # Creates an object to perform mouse/keyboard actions

            # Locate Electronics menu
            # find <span> element
            # whose text is "Electronics"
            electronics = driver.find_element(By.XPATH, "//span[text()='Electronics']")

            # Hover on Electronics
            # Moves mouse cursor to the Electronics element
            actions.move_to_element(electronics).perform()

            time.sleep(3)

            print("Mouse Hover Done")

            driver.quit()

Final Flow: 
    Open Chrome
    Go to Flipkart
    Wait for load
    Find "Electronics" menu
    Hover mouse on it
    Wait
    Print message
    Close browser

Interview:
    Flipkart shows login popup, so this may fail sometimes. Closes popup before hover
        driver.find_element(By.XPATH, "//button[text()='✕']").click()

    Why do we use ActionChains?
        To perform advanced user actions like hover, drag-drop, right click