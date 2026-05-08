Learning Objective
    Launch browser using Python
    Open any website automatically
    Get page title
    Verify expected vs actual result
    close browser properly


What is WebDriver ?
    Selenium WebDriver is a tool that allows Python code to control the browser.
    Python → gives command → Browser executes

    Open Website
    Click button
    Enter text
    Verify result

    You = Manager
    WebDriver = Employee
    Browser = Work Machine

    You give instruction → WebDriver executes → Browser works.

What is Test Case ?
    Test Case means:
        Step-by-step instructions to verify functionality.

    Open browser
    Open website
    Get title
    Verify title
    Close browser

Step 1 – Open VS Code
Step 2 – Create Project Folder
         Create VENV and activate
Step 3 – Create Python File
Step 4 – Install Selenium
         python -m pip install selenium

Write First Selenium Code
    from selenium import webdriver     // imports sel browser control library
    import time 

    driver = webdriver.chrome()        # launch chrom browser

    driver.get("htps://www.google.com")
    time.sleep(2)

    title = driver.title
    print("Page Title is:",title)

    if title == "Google":
        print("Test Passed") 
    else:
        print("Test Failed")   

    driver.quit()

python name.py




