What is Window Handling?
   Sometimes when you click: Login, Help, Buy Now

   It opens: New tab, New browser window

   We must switch control to that window

Concept:
    Selenium controls only one window at a time
    We use: driver.window_handles    

    Term	Meaning
    Main Window	Original window
    Child Window	New tab/window

Hands-On (Window Handling)
Open site - click link -> Switch to new window
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    import time

    def test_window_handling():

        driver = webdriver.Chrome()
        driver.get("https://the-internet.herokuapp.com/windows")

        driver.maximize_window()

        # Click link to open new window
        driver.find_element(By.LINK_TEXT, "Click Here").click()

        time.sleep(2)

        # Get all windows
        windows = driver.window_handles

        # Switch to new window
        driver.switch_to.window(windows[1])

        print("New Window Title:", driver.title)

        time.sleep(2)

        # Switch back to main window
        driver.switch_to.window(windows[0])

        print("Main Window Title:", driver.title)

        driver.quit()

    Why do we need window handling?        
        To control multiple browser tabs/windows during automation.


Mini Assignment
    Task 1
        Hover on Flipkart menu

    Task 2
        Open new window and print title

    Task 3
        Switch back to main window        

Summary:
    Today you learned two very important real-time automation concepts:
            Mouse Hover (used in menus)
            Window Handling (used in tabs & popups)

    These are used in almost every real web application.
    Mastering these makes your automation skills industry-ready