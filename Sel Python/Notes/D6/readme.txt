Types of Waits in Selenium

Implicit Wait
    Global wait
    Applies to ALL elements
    Simple but less control

    Wait up to 10 seconds for element.
        If element loads in 2 sec → Selenium continues
        If element loads in 8 sec → Selenium waits
        If element not found in 10 sec → Error

        driver.implicitly_wait(10)   


    Explicit Wait (Most Important)
        Wait for specific element
        Wait for specific condition
        Corporate favourite

        Example Conditions:
            Element Visible
            Element Clickable
            Text Present
            Element Present

        WebDriverWait(driver, 10).until(condition)

    Fluent Wait (Advanced Corporate)    
        Polling frequency control 
        Ignore exceptions

# imports sel webdriver and it controls browser
from selenium import webdriver   

from selenium.webdriver.common.by import By   # By is used to locate elements on a webpage.
from selenium.webdriver.chrome.service import Service  # Used to configure and start the ChromeDriver service properly
from webdriver_manager.chrome import ChromeDriverManager  # Automatically downloads and manages the correct ChromeDriver version.

from selenium.webdriver.support.ui import WebDriverWait  # Used for explicit waits (wait until a condition is true).
from selenium.webdriver.support import expected_conditions as EC   
'''
Contains predefined conditions like:
    element is visible
    element is clickable
    element exists
'''

import time

service = Service(ChromeDriverManager().install())   # Downloads ChromeDriver (if not already) and sets up the service
driver = webdriver.Chrome(service=service)  # Launches a new Chrome browser window

driver.implicitly_wait(10)

driver.get("https://the-internet.herokuapp.com/login")
driver.maximize_window()    # Maximizes the browser window.

wait = WebDriverWait(driver, 10)

# if visible store in username
username = wait.until(
    EC.visibility_of_element_located((By.ID, "username"))
)

# will wait until password is visible
password = wait.until(
    EC.visibility_of_element_located((By.ID, "password"))
)

# A <button> element is clickable then it will store
login_btn = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//button"))
)

username.send_keys("tomsmith")
password.send_keys("SuperSecretPassword!")
login_btn.click()

# After login, wait until the success message appears.
flash_msg = wait.until(
    EC.visibility_of_element_located((By.ID, "flash"))
)

print("Flash Message:", flash_msg.text)
time.sleep(3)

driver.quit()





























