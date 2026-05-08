File Upload & Download Handling
Till now we learned:
    Locators
    XPath and CSS
    Waits
    DropDowns
    Alerts
    Frames

Today we move to another File Upload and File Download Automation.

Where do we see file upload in real applications?
    Resume upload
    Profile picture
    Document submission
    KYC verification
    Invoice upload

    In almost every application file upload exist.

Banking app → Upload ID proof
Job Portal - Upload resume
Insurance - upload document
tax portal - upload form

If upload automation fails - regression suite incomplete


How file upload works
Handling upload using send_keys()
Handling Download verification

Upload automation, Download verification logic


File Upload Theory
    <input type="file">

    We directly send file path

    driver.find_element(By.ID,"file-upload").send_keys("C:\\path\\file.txt")

    Selenium bypass OS dialog

Create Sample File First
    sample.txt
    Add some text

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://the-internet.herokuapp.com/upload")
driver.maximize_window()
time.sleep(3)

file_path = "C:\\Users\\YourName\\Desktop\\sample.txt"

driver.find_element(By.ID,"").send_keys(file_path)

time.sleep(2)

driver.find_element(By.ID,"file_submit").click()

time.sleep(2)

upload_text = driver.find_element(By.TAG_NAME,"h3").text
print("Upload Status:",upload_text)

time.sleep(3)
driver.quit()



File Download Handling
Downloading is different from upload
Browser downloads file to system folder
Selenium does not directly handle OS download popup
We must configure browser settings


from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os
import time

download_path = os.getcwd()
chrome_options = Options()
prefs = {"download.default_directory":download_path}
chrome_options.add_experimental_option("prefs",prefs)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://the-internet.herokuapp.com/download")
driver.maximize_window()

time.sleep(2)
driver.find_element(By.LINK_TEXT,"some-file.txt").click()
time.sleep(5)

print("Download completed",download_path)
driver.quit()

import os

file_name = "some-file.txt"
file_path = os.path.join(download_path, file_name)

if os.path.exists(file_path):
    print("Download Successful")
else:
    print("Download Failed")

We set custom download directory
click file link
wait for download
verify file exist