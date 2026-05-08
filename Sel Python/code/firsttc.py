from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Opened Google..")

time.sleep(2)

driver.get("https://www.bing.com")
print("Opened bing")
time.sleep(2)

driver.back()
print("Navigated back to Google")
time.sleep(2)

driver.forward()
print("Navigated Forward to Bing")
time.sleep(2)

driver.refresh()
print("Page refreshed")
time.sleep(2)

driver.quit()



