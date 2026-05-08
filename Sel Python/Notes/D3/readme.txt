Selenium Locators
    we learned Open browser, Open Website, Navigate pages.

Learning Objective
    Understand what locators are
    Use ID, Name, Class
    Introduction to XPath
    Locate buttons, inputs, links

What is Locator?
    If Selenium opens website,
    How will it know where username box is?

    Locator = Way to find element on web page.

    Username textbox
    Password textbox
    Login button
    Search box

    Aadhaar Number, Roll Number, Employee ID


Types of Locators
    ID
    Name
    Class Name
    Basic XPath



from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("login.html")
time.sleep(2)

# <input type="text" id="username" name="username" class="input-box"></input>
driver.find_element(By.ID,"username").send_keys("admin")      <input type="text" id="username" name = "username" >
# driver.find_element(By.NAME,"username").send_keys("admin")  <input type="text" name = "username" >
# driver.find_element(By.CLASS_NAME, "input-box").send_keys("admin")   <input type="text" class="input-box" >

# <input type="text" id="password" name="password" class="input-box"></input>
driver.find_element(By.XPATH,"//input[@id='password']").send_keys("admin")  <input id="password" type="password" 
time.sleep(2)

driver.find_element(By.ID,"loginBtn").click()

time.sleep(3)
driver.quit()







