Data Driven Testing (DDT)

Till Now:
    Selenium basics
    Page Object Model
    PyTest integration

    Today we learn something companies use DAILY: Data Driven Testing (DDT)

    This is how real automation frameworks work.

    If you want to test login with 10 different users…
    Will you write 10 separate test cases? No

    Correct. We use Data Driven Testing.

What is Data Driven Testing?
    one test logic
    multiple test data
    data stored ouside test file
    test rusn multiple times with different data

Real Example

Login Testing:

Username	Password	            Expected Result
user1	    pass1	                Fail
user2	    pass2	                Fail
tomsmith	SuperSecretPassword!	Pass

Instead of writing 3 tests,
we write ONE test and read data from file.


Where Can We Store Test Data?
    Excel .xlsx
    CSV .csv
    JSON 
    Database
    YAML

    We focus on
    Excel
    CSV

Why Store Data in File?
    Non-technical people can edit
    Cleaner test code
    Easy maintenance
    Scalable


Craete CSV File
    login_data.csv
    username,password
    tomsmith,SuperSecretPassword!
    wronguser,wrongpass
    admin,admin123

Read CSV in PyTest
    python -m pip install pandas  

Update Test File

import pytest
import pandas as pd
from pages.login_page import LoginPage

def test_login_ddt(setup):

    driver = setup
    driver.get("https://the-internet.herokuapp.com/login")

    # Read CSV file
    data = pd.read_csv("login_data.csv")

    for index,row in data.iterrows():
        login = LoginPage(driver)
        login.enter_username(row["username"])
        login.enter_password(row["password"])
        login.click_login()

        message = login.get_flash_message()

        print("Testing with:",row["username"])

        driver.refresh()

        assert message is not NONE

    pandas reads CSV
    Loop through each row
    Test runs multiple times in loop
    One test logic — multiple data