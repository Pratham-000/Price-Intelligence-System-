from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import pandas as pd
import time

options = Options()
options.add_argument("--headless")
options.add_argument("--disable-gpu")

driver = webdriver.Chrome(options=options)

driver.get("https://books.toscrape.com/")
time.sleep(3)

data = []

books = driver.find_elements(By.CLASS_NAME, "product_pod")
for book in books:
    title = book.find_element(By.TAG_NAME, "h3").text
    price = book.find_element(By.CLASS_NAME, "price_color").text
    data.append({"title": title, "price": price})

driver.quit()

df = pd.DataFrame(data)
df.to_csv("raw_prices.csv", index=False)

print("Scraping completed → raw_prices.csv created")
