import re
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Set up WebDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 10)

# Target URL
url = "https://www.nykaa.com/hair-care/hair/shampoo/c/316?search_redirection=True"
driver.get(url)
time.sleep(5)

products_data = []

page_number = 1
total_pages = 98  

while page_number <= total_pages:
    print(f"\n🔄 Scraping Page {page_number}/{total_pages}...\n")

    # Fetch all products on the current page
    products = driver.find_elements(By.CLASS_NAME, "css-qlopj4")

    for product in products:
        product_link = product.get_attribute("href")

        if product_link:
            driver.execute_script("window.open(arguments[0]);", product_link)
            driver.switch_to.window(driver.window_handles[1]) 
            time.sleep(3)  

            # Extract product details
            try:
                product_name = driver.find_element(By.CLASS_NAME, "css-1gc4x7i").text.strip()
            except:
                product_name = "N/A"

            try:
                price = driver.find_element(By.CLASS_NAME, "css-1jczs19").text.strip()
            except:
                price = "N/A"

            try:
                rating_element = driver.find_element(By.CLASS_NAME, "css-m6n3ou")
                rating = rating_element.text.split("/")[0]  
            except:
                rating = "N/A"

            try:
                discount = driver.find_element(By.CLASS_NAME, "css-bhhehx").text.strip()
            except:
                discount = "N/A"

            try:
                ml_element = driver.find_element(By.CLASS_NAME, "css-1ctpgu6")
                ml_raw = ml_element.get_attribute("innerHTML")  
                ml_match = re.search(r"(\d+\s*ml)", ml_raw, re.IGNORECASE)  
                ml = ml_match.group(1) if ml_match else "N/A"
            except:
                ml = "N/A"

            try:
                units_element = driver.find_element(By.CLASS_NAME, "css-1hvvm95").text.strip()
                units_match = re.search(r"\d+", units_element)  
                units = units_match.group() if units_match else "N/A"
            except:
                units = "N/A"

            products_data.append([product_name, price, rating, discount, units, ml])

            print(f"\nExtracted Product: {product_name}")
            print(f"Price: {price}")
            print(f"Rating: {rating}")
            print(f"Discount: {discount}")
            print(f"Units: {units}")
            print(f"Size: {ml}\n")

            driver.close()
            driver.switch_to.window(driver.window_handles[0])  

    try:
        next_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "css-1zi560"))) 
        driver.execute_script("arguments[0].click();", next_button)
        time.sleep(5)  
        page_number += 1
    except:
        print("\n✅ No more pages left or next button not found. Stopping scraping.")
        break 

df = pd.DataFrame(products_data, columns=["Product Name", "Price", "Rating", "Discount", "Units", "Size (ml)"])
df.to_excel("products.xlsx", index=False)

print(f"Scraped {len(products_data)} products and saved them to 'products.xlsx'!")

# Close WebDriver
driver.quit()
