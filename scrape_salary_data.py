from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import pandas as pd
import time

chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service = Service("./chromedriver.exe"), options = chrome_options)

url = "https://capwages.com/players/active"
data = []

for page_num in range(1, 32):

    page_url = f"{url}?page={page_num}"
    driver.get(page_url)

    time.sleep(5)
    
    rows = driver.find_elements(By.CSS_SELECTOR, "table tr")
    
    for row in rows:
        cells = row.find_elements(By.TAG_NAME, "td")
        if cells:
            data.append([cell.text for cell in cells])
    
    print(f"Page {page_num} processed")

driver.quit()

df = pd.DataFrame(data, columns = [
    "name", 
    "team", 
    "position", 
    "hand",
    "age",
    "goals", 
    "assists", 
    "points",
    "points per game",
    "sv%", 
    "cap hit", 
    "total", 
    "term", 
    "type"
    ])
df.to_csv("./salary_data.csv", index = False, encoding = "utf-8-sig")