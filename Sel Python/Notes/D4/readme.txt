Learning Objective
    Till now we learned:
        Basic Locators
        Basic XPath
    
    Today we move to advanced XPath which is used in real company automation projects

Write Advanced XPath
Use contains()
Use text()
Use starts-with()
Handle dynamic elements

Part 1 - Why Advanced XPath Needed?
    If element ID changes every time, what will happen? 
        Test will fail
    
    In real websites:
        ID changes
        Class changes
        Dynamic values used

    So we use Advanced XPath.


Part 2 – Types of Advanced XPath
    contains()
    text()
    starts-with()
    AND / OR conditions


xpath.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("practice.html")
time.sleep(2)

// username123
driver.find_element(By.XPATH,"//input[contains(@id,'user')]").send_keys('admin')

#<button id="">Login</button>
# Finds element using visible text.
driver.find_element(By.XPATH,"//button[text()='Login']").click()

# Useful when ID starts same but ends different. - input[starts-with(@id,'user')]
time.sleep(2)

driver.quit()