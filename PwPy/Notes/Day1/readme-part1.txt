Introduction to Automation & Playwright

Learning Goals
    Understand what automation testing is
    Know what Playwright does
    Set up Playwright with Python
    Create your FIRST automation script
    Run it successfully in VS Code


PART 1: What is Automation Testing?
    Open browser
    Go to website
    Check title
    Login

    Automation Testing means:
        We write code
        Code opens browser
        Code checks website
        Code gives result

    Human tests ONCE.
    Automation tests FOREVER  - POM - modular, reusable APIs [ interfaces - hide complexities ]  

PART 2: What is Playwright?
    Playwright is a modern automation tool by Microsoft

    Why Playwright ?
        Faster than Selenium
        Automatic waiting
        Supports modern web apps
        Very stable

    Playwright supports Python and Python is simple.
    That’s why this combination is powerful

PART 3: Tools Required
    Python
    VSCode

PART 4: HANDS-ON PRACTICAL
    Step 1- Install Python

        OPEN CMD
        $ python --version

        Add python to PATH while installing

        Google python download
        after installing verify.

    Step 2 - Install VSCode
        Download and Install VS Code
        Open VS Code

        Extensions -> Install Python (Microsoft) 

    Step 3 - Create Project Folder
        Every automation project should have its own folder.
        create folder:   pw_day1
        open folder in vscode

    Step 4 - Open Terminal in VSCode ctrl + `
        We will run commands inside VS Code itself.


        PS C:\vat\StudentsWorkspace\courses\PwPy> cd .\Notes\Day1\prj
        PS C:\vat\StudentsWorkspace\courses\PwPy\Notes\Day1\prj> 
        
    Step 5 - Create VENV
        Virtual environment keeps project dependencies separate

        > python -m venv venv

        Activate venv

        >venv\Scripts\activate

    STEP 6: Install Playwright
        >  python -m pip install playwright                

        Install browsers
        > playwright install

        This installs Playwright + Chrome, Firefox, Safari engines

Practical 2 : Create First Playwright Script
    Create a new file test_day1.py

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

    (venv) PS C:\vat\StudentsWorkspace\courses\PwPy\Notes\Day2\prj> python .\test_day1.py
    Page title is :  Google    

    