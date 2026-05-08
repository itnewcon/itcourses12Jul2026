We already implemented,
    WebDriver
    POM
    PyTest
    DDT

real projects we implement:
    Logging
    Test Reports

Have you seen when applications show log files like this?
INFO: Test started
INFO: Login entered
ERROR: Login failed    

Why do developer use logs ?
Debugging / tracking errors

Correct! Logs help us understand what happened during test execution

What is Logging?

    Logging means:
        Recording test execution details into a file.

        Example:
            Test Started
            Browser Launched
            Navigated to login page
            Username entered
            Password entered
            Login clicked
            Login Successful
            Test Finished
        
        Instead of remembering everything manually, the framework writes logs automatically.
    

Logging Levels

    Python logging has levels:

    Level	    Meaning
    DEBUG	    Detailed information
    INFO	    General execution
    WARNING	    Potential problem
    ERROR	    Test failure
    CRITICAL	Major issue

    INFO: Test started
    ERROR: Login failed


Create logs folder

Create Logger Utility File
    Create file:
        utils/logger.py


Project structure becomes:

selenium_project
│
├── pages
├── tests
├── testdata
    reports
├── logs
├── utils
│    └── logger.py        

import logging
import os

def setup_logger():
    log_folder = "logs"
    os.makedirs(log_folder, exist_ok=True)
    log_file = os.path.join(log_folder, "test_log.log")

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,    # INFO, WARNING, ERROR, CRITICAL
        format="%(asctime)s - %(levelname)s - %(message)s"    # 2026-03-05 21:40:12 - INFO - Test started
    )
    return logging.getLogger()

Use Logger in Test

Update test file:

tests/test_login.py

Example:

import pytest
import pandas as pd
from pages.login_page import LoginPage
from utils.logger import setup_logger

logger = setup_logger()

data = pd.read_csv("testdata/login_data.csv")

@pytest.mark.parametrize("username,password", data.values)
def test_login_ddt(setup, username, password):

    driver = setup

    logger.info("Test started")

    driver.get("https://the-internet.herokuapp.com/login")

    logger.info("Navigated to login page")

    login = LoginPage(driver)

    login.enter_username(username)
    logger.info(f"Entered username: {username}")

    login.enter_password(password)
    logger.info("Entered password")

    login.click_login()
    logger.info("Clicked login button")

    message = login.get_message()

    logger.info(f"Message displayed: {message}")

    assert message is not None


Run: pytest -v

Now open file:

logs/test_log.log

    You will see logs like:

    2026-03-10 INFO Test started
    2026-03-10 INFO Navigated to login page
    2026-03-10 INFO Entered username
    2026-03-10 INFO Entered password
    2026-03-10 INFO Clicked login button


HTML Report - We use pytest-html plugin.
pip install pytest-html

pytest --html=report.html

Open file: report.html
Professional report like real companies use.

pytest -v --html=reports/report.html --self-contained-html

Output:
    Report shows:

    Test Case	    Status
    Login Valid	    PASS
    Login Invalid	PASS
    Login Empty	    FAIL