from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

try:
    driver.get("https://the-internet.herokuapp.com/iframe")
    
    wait = WebDriverWait(driver, 10)

    # Wait for iframe and switch
    wait.until(EC.frame_to_be_available_and_switch_to_it((By.CSS_SELECTOR, "iframe")))

    # Wait until editor body is present
    wait.until(EC.presence_of_element_located((By.ID, "tinymce")))

    # Use JavaScript to clear and set content (BEST WAY)
    driver.execute_script(
        "document.getElementById('tinymce').innerHTML = 'Hello Students! This is Frame Handling Demo.';"
    )

    # Switch back to main page
    driver.switch_to.default_content()

    wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Elemental Selenium"))
    ).click()
    time.sleep(10)
finally:
    driver.quit()