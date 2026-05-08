Till now, we learned
    Selenium Basics
    Locators and XPath
    Waits
    DropDowns
    Alerts
    Frames
    File Upload and Download

Page Object Model (POM)
    This is how automation is done in real companies.

If login button ID changes, how many test cases fail ? all test case will fail using that Locators

That is why we use Page Object Model.

WHat is Page Object Model ?
    POM is a design pattern
    Each web page = One separate class
    Locators + Methods are stored inside that class
    Test case only calls methods

Without POM:
    Test1 → has locators  
    Test2 → has same locators  
    Test3 → same locators

With POM:
    LoginPage.py → contains locators  
    Test file → calls login() method  

    Locator change ?
        Update in ONE file only

POM Structure
    prj/
        pages/
            login_page.py

        tests/
            test_login.py
        
        main.py

    Page Class = Elements + Actions
    Test Class = Test Logic

username: tomsmith
password: SuperSecretPassword!

Create Login Page Class
    pages/login_page.py
        from selenium.webdriver.common.by import By

        class LoginPage:
            def __init__(self, driver):
                self.driver = driver

            username_id = (By.ID, "username")
            password_id = (By.ID, "password")
            login_button = (By.XPATH,"//button")
            flass_message = (By.ID, "flash")

        def enter_username(self, username):
            self.driver.find_element(*self.username_id).send_keys(username)

        def enter_password(self, password):
            self.driver.find_element(*self.password_id).send_keys(password) 

        def click_login(self):
             self.driver.find_element(*self.login_button).click()

        def get_flash_message(self):
            return self.driver.find_element(*self.flash_message).text      


    tests/test_login.py
        from selenium import webdriver
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        import time

        from pages.login_page import LoginPage

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service = service)

        driver.get("/login")
        driver.maximize_window()

        login = LoginPage(driver)

        login.enter_username("tosmith")
        login.enter_password("SuperSecretPassword")
        login.click_login()

        time.sleep(2)

        message = login.get_flash_message()

        if "secure area" in message.lower():
            print(" Login Test Passed")
        else:
            print(" Login Test Failed")

        time.sleep(3)
        driver.quit()
    
We created class LoginPage.
Stored locators inside class
Created methods for actions.
Test file only calls methods.

Code Reusability
Easy Maintenance
Cleaner Test Files
Team Collaboration Friendly
Framework Ready
