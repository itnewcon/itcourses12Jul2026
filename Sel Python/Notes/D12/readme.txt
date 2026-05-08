PyTest Introduction

Learning Objectives
    PyTest : We convert everything into a professional testing framework using

    Selenium is for browser automation
    PyTest is for test execution

    No test runner
    No reporting
    No test structure
    No multiple test execution

Selenium is for browser automation.
PyTest is for test execution
    
PyTest is a Python testing framework
    It runs test cases
    provides assertions
    gives reports
    supports fixtures

Why companies use PyTest ?
    Easy syntax
    Auto test discovery
    Detailed failure reports
    Parallel execution
    Plugins support

Basic Rules
    file name must start with :  test_    e.g test_login.py

    test function must start with : test_   eg. test_login():
                                                    pass

    PyTest automatically detects it.
    No need to call main.


Assertions in PyTest
    if condition:
        print("Pass")

    else:
        print("Fail")

    now we use : assert condition
        if condition fails - test fails automatically
        assert 5+5 == 10

        if false - PyTest shows detailed error

    Note:
        PwTs
        locators-><p>
        expect(locators).toHaveText("Login Successful!");



Convert POM login script into PyTest format

Project Structure
    project/
        pages/
            login_page.py
        
        tests/
            test_login.py

        conftest.py


This file:
    Automatically sets up Chrome before each test.
    Provides the WebDriver to the test.
    Cleans up after the test finishes.
    Uses webdriver-manager to avoid manual driver management.


Install PyTest
    Run:
        python -m pip install pytest

        pytest --version

        

[ This file is automatically available to all test files in the directory ]
[ no need to import manually ]
conftest.py
    import pytest
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager

    # Fixture = reusable setup
    @pytest.fixture  # provides setup and teardown logic for tests
    def setup():
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)  # creates a new chrome browser instance
        driver.maximize_window()
        yield driver    # sends the driver to the test
                        # once test finishes

                        # After test completes → driver.quit() runs
        driver.quit()   # yeild executes (teardown phase)


Steps:
    setup() runs.
    Chrome opens.
    driver is passed to the test.
    The test executes.

            After Test

    After the test completes → driver.quit() runs.
    Browser closes automatically.



test_login.py


# This is PyTest version of Login Test
import pytest   # imports pytest testing framework
                # pytest automatically discovers and runs functions start with test_
from pages.login_page import LoginPage
                # LoginPage class import, you are using the POM design pattern
                # LoginPage contains methods to interact with the login page
def test_valid_login(setup):
            # The name starts with test_, so pytest will automatically execute it.
    driver = setup   # assigns webdriver instance returned by the setup
    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)  # Creates an instance of the LoginPage class.

    login.enter_username("tomsmith")
    login.enter_password("SuperSecretPassword!")
    login.click_login()

    message = login.get_flash_message()

    assert "secure area" in message.lower()
    # Verifies the test result.


Overall:
    Opens the login page.
    Enters valid credentials.
    Clicks login.
    Gets the response message.
    Asserts that login was successful.

Test function receives fixture as parameter
No driver setup inside test
Assertion replaces if-else   
If assert fails → test fails 

From project folder
    pytest