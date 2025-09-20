from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://orteil.dashnet.org/cookieclicker/")

cookie_id = "bigCookie"
cookies_id = "cookies"
product_price_prefix = "productPrice"
product_prefix = "product"



try:
    accept_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[contains(text(), 'Consent') or contains(text(), 'Accept') or contains(text(), 'I understand')]"))
    )
    accept_btn.click()
except:
    pass  

WebDriverWait(driver, 5).until(
    EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'English')]"))
)

driver.find_element(By.XPATH, "//*[contains(text(), 'English')]").click()

time.sleep(5)

cookie = driver.find_element(By.ID, cookie_id)
cookie_count = driver.find_element(By.ID, cookies_id)
cookie_count = int(cookie_count.text.split(" ")[0].replace(",", ""))

while True:
    cookie.click()
    cookie_count = driver.find_element(By.ID, cookies_id)
    cookie_count = int(cookie_count.text.split(" ")[0].replace(",", ""))
    for i in range(4):
        product_price = driver.find_element(By.ID, product_price_prefix + str(i)).text.replace(",", "")

        if not product_price.isdigit():
            continue

        product_price = int(product_price)

        if cookie_count >= product_price:
            product = driver.find_element(By.ID, product_prefix + str(i))
            product.click()
            break