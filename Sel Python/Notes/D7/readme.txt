Dropdown Handling
    Locators
    XPath + CSS
    Login Automation
    Waits (Most Important Topic)

Dropdown Handling in Selenium
    Where do we see dropdowns in real applications?
        Country selection
        Payment method
        Date selection
        Role selection (Admin/User)
        Filter options

    Dropdowns exist in almost every real application

    Banking app → Account Type dropdown
    E-commerce → Sort By dropdown
    HR Portal → Department dropdown

    If dropdown automation fails → Test case fails → Release delayed.

Select Class
Multi-Select Dropdown

Dropdown Selection Automation

What is Select Class?
    Selenium provides Select class to handle dropdown elements

    <select>  HTML tag

    <select id="country">
        <option>India</option>
        <option>USA</option>
        <option>UK</option>
    </select>


    from selenium.webdriver.support.ui import Select

    Create Select Object
        dropdown = Select( driver.find_element(By.ID, "country"))

    Dropdown Selection Methods
        dropdown.select_by_visible_text("India")

        Most human readable

    Select by Value
        dropdown.select_by_value("IN")

        Used when value attribute exists

    Select by Index
        dropdown.select_by_index(1)

        Not preferred (Index can change) 

Multi-Select Dropdown
        <select id="skills" multiple>
            <option>Python</option>
            <option>Java</option>
            <option>Selenium</option>
        </select>

    Selecting
        dropdown.select_by_visible_text("Python")
        dropdown.select_by_visible_text("Java")

    Deselect
        dropdown.select_by_visible_text("Python")
        dropdown.select_by_visible_text("Java")


HTML
dropdown.html
<html>
    <body>
        <h2>Course Selection</h2>

        <select id="course">
            <option value="py">Python</option>
            <option value="java">Java</option>
            <option value="sel">Selenium</option>
        </select>

        <br><br>

        <select id="skills" multiple>
            <option>Automation</option>
            <option>Testing</option>
            <option>Framework</option>
        </select>

    </body>
</html>


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time
import os

driver = webdriver.Chrome()

file_path = "file:///" + os.path.abspath("dropdown_demo.html")
driver.get(file_path)

time.sleep(2)

course_dropdown = Select(driver.find_element(By.ID, "course"))

course_dropdown.select_by_visible_text("Python")
time.sleep(1)

course_dropdown.select_by_value("java")
time.sleep(1)

course_dropdown.select_by_index(2)
time.sleep(1)


# MultiSelect

skills_dropdown = Select(driver.find_element(By.ID, "skills"))
skills_dropdown.select_by_visible_text("Automation")
skills_dropdown.select_by_visible_text("Framework")

time.sleep(2)

skills_dropdown.deselect_by_visible_text("Automation")

time.sleep(3)

driver.quit()



