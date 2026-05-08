Advanced CSS Selectors

Till now — we learned:
    Setup
    Navigation
    Locators (ID,Name,XPath)
    Advanced Xpath for dynamic elements.

    Today — we learn CSS Selectors — Corporate Favourite Locator Strategy

Why CSS Selectors Are Important
    Faster than XPath
    Cleaner syntax
    Preferred in many automation frameworks
    Very stable when used correctly

    Many companies use CSS first → XPath fallback


    Which is faster — XPath or CSS? CSS Selectors are usually faster

What is CSS Selector?
    CSS Selector is a pattern used to locate HTML elements using style selector logic


    Same concept used in:
        Web Design
        JavaScript
        Automation Testing


Core CSS Selectors

1. ID Selector :  #id
    driver.find_element(By.CSS_SELECTOR, "#username")

2. Class Selector
   .classname     

    driver.find_element(By.CSS_SELECTOR, ".login-btn")   <button class=".login-btn"

3. Tag + Class
    tag.class

    driver.find_element(By.CSS_SELECTOR, "button.login-btn")

4. Attribute Selector
    tag[attribute="value"]

    driver.find_element(By.CSS_SELECTOR, "input[type='text']")   <input type="text" 


5. starts with
   tag[attribute^='value'] 
    driver.find_element(By.CSS_SELECTOR, "input[id^='user']")    <input id="user123"

6. Ends With
    tag[attribute$='value']
    Example:

    driver.find_element(By.CSS_SELECTOR, "input[id$='123']")

7. Contains
    tag[attribute*='value']
    driver.find_element(By.CSS_SELECTOR, "input[id*='user']")



Most used combination    
    tag.class[attribute='value']

    button.login-btn[type='submit']



practice.html

    <html>
        <head>
            <title>CSS Practice</title>
            <style>
                .input_field{
                    color:red;
                }
            </style>
        </head>
        
        <body>

            <h2>Corporate Login</h2>

            <input type="text" id="user_123" class="input-field" placeholder="Username">

            <input type="password" id="pass_456" class="input-field" placeholder="Password">

            <button class="login-btn primary-btn" type="submit">Login</button>

        </body>
    </html>


test.py
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    import time
    import os

    driver = webdriver.Chrome()

    file_path = "file:///" + os.path.abspath("css_practice.html")
    driver.get(file_path)

    time.sleep(2)

    driver.find_element(By.CSS_SELECTOR, "#user_123").send_keys("admin")
    driver.find_element(By.CSS_SELECTOR, ".input-field").send_keys("extra test")
    driver.find_element(By.CSS_SELECTOR, "input[type='password']").send_keys("123456")
    driver.find_element(By.CSS_SELECTOR, "input[id*='user']").clear()
    driver.find_element(By.CSS_SELECTOR, "input[id^='user']").send_keys("new user")
    driver.find_element(By.CSS_SELECTOR, "button.login-btn").click()

    time.sleep(3)
    driver.quit()



Assignment:
    test on: https://the-internet.herokuapp.com/login






