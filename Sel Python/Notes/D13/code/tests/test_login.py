import pytest
import pandas as pd
from pages.login_page import LoginPage

# Read test data
data = pd.read_csv("testdata/login_data.csv")

# Run this test multiple times using values from the CSV file
# [
# ["tom","123"],
# ["admin","admin123"],
# ["user","test123"]
# ]
@pytest.mark.parametrize("username,password", data.values)
def test_login_ddt(setup, username, password):

    driver = setup
    driver.get("https://the-internet.herokuapp.com/login")

    login = LoginPage(driver)

    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    message = login.get_message()

    print(f"Testing with: {username}")

    assert message is not None