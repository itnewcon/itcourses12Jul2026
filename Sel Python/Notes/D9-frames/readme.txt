Frames & iFrames Handling

Till now we learned:
    Locators
    XPath & CSS
    Dropdown Handling
    Alerts Handling

    Today, we learn Frames and iFrames Handling

If Selenium says ‘NoSuchElementException’ even when locator is correct… what could be the reason?
Another common reason is — ELEMENT IS INSIDE A FRAME.

What is a Frame?
    A frame is like a page inside a page.

    It loads separate HTML inside main page.

    Selenium by default interacts only with:
        Main HTML document

    If element is inside frame →  We must switch control first.

Frames are used in:
    Payment gateways
    Banking applications
    Chat widgets
    Advertisement blocks
    Rich text editors

    If you don’t switch → Script fails.


Today Topics:
    What is Frame/ iFrame
    Switch by Index
    Switch by Name / ID
    Switch by WebElement
    Switch back to Main Page

How to Identify Frame?
    Open DevTools → Inspect → Look for:
        <iframe>

Switching to Frame
    Switch by Index
        driver.switch_to.frame(0)
        First frame on page

    Switch by Name or ID
        driver.switch_to.frame("frameName")
        driver.switch_to.frame("frameID")
    
    Switch by WebElement
        frame_element = driver.find_element(By.ID, "mce_0_ifr")
        driver.switch_to.frame(frame_element)


Switch Back to Main Page
       driver.switch_to.default_content()

       Always return to main page before accessing outer elements.

      
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/iframe")
driver.maximize_window()
time.sleep(2)

frame = driver.find_element(By.ID, "mce_0_ifr")
driver.switch_to.frame(frame)

text_area = driver.find_element(By.ID, "tinymce")
text_area.clear()
text_area.send_keys("Hello Students! This is Frame Handling Demo.")

time.sleep(2)

driver.switch_to.default_content()

driver.find_element(By.LINK_TEXT, "Elemental Selenium").click()

time.sleep(3)

driver.quit()


First we locate frame element
Then switch control to frame
Then interact inside
Then switch back to default content











