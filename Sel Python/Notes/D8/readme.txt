Alerts Handling
    Locators
    XPath + CSS
    Waits
    Dropdown Handling

    Alert Handling in Selenium

    Have you seen popup messages like:
        Are you sure?
        Delete confirmation?

    These are ALERT POPUPS.
        And Selenium cannot click anything behind an alert unless we handle it.


    In real applications alerts are used for:
        Delete, Payment, Security Verification, OTP Entry, session timeout warning

    Accept Alert
    Dismiss Alert
    Send Text to Alert

    What is Alert in Selenium?
        Alert is a popup controlled by browser JavaScript
            OK button alert
            OK / Cancel alert
            Text input alert


    Switch to Alert Syntax
        alert = driver.switch_to.alert


    ACCEPT ALERT
        alert.accept()

        Confirm Delete
        Confirm Payment
        Confirm Action


    DISMISS ALERT (Click Cancel)
        alert.dismiss()

        Cancel Operation
        Reject confirmation

    SEND TEXT TO ALERT
        alert.send_keys("Text Here")

        Name input popup
        OTP popup
        Reason popup

    

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.maximize_window()

time.sleep(2)

driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()

alert = driver.switch_to.alert
print("Alert Text:", alert.text)

alert.accept()

time.sleep(2)


driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()

alert = driver.switch_to.alert
print("Alert Text:", alert.text)

alert.dismiss()

time.sleep(2)


driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()

alert = driver.switch_to.alert
alert.send_keys("Hello Automation")

alert.accept()

time.sleep(3)

driver.quit()







