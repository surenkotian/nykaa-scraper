from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# Set up Selenium WebDriver
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run in headless mode
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

# Nykaa Shampoo search URL with "Best Sellers" sorting
url = "https://www.nykaa.com/search/result/?q=shampoo&sort=popularity"
driver.get(url)

# Wait for the page to load
time.sleep(5)

# Extract product details
data = []

products = driver.find_elements(By.CLASS_NAME, "css-1jczs19")

for product in products:
    try:
        # Brand Name
        brand = product.find_element(By.CLASS_NAME, "css-xrzmfa").text.strip()
        
        # Price
        price = product.find_element(By.CLASS_NAME, "css-111z9ua").text.strip()
        
        

        # Store data
        data.append([brand, price])
    
    except Exception as e:
        continue

# Close WebDriver
driver.quit()

# Save data to Excel
df = pd.DataFrame(data, columns=["Brand", "Price"])
df.to_excel("Nykaa_Shampoo_Best.xlsx", index=False)

print("Scraping completed! Data saved as 'Nykaa_Shampoo_BestSellers.xlsx'.")