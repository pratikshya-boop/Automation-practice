from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# code to maximize screen
chrome_options = Options()
chrome_options.add_argument("--start-maximized")

#Location to chromedriver
service = Service('/Users/pratikshya/Downloads/chromedriver-mac-arm64/chromedriver')

#initialize the driver
driver = webdriver.Chrome(service=service, options=chrome_options)

#open sanitize email
driver.get("https://www.daraz.com.np/#?")

#wait for page to load
time.sleep(15)

#close browser
driver.quit()


