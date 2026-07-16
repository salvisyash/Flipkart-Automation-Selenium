from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.keys import Keys
from filter import FilterPage
from fetch_products import Products
import time
from selenium.webdriver.common.by import By
import pandas as pd

# Launch Chrome Browser
chrome_options = Options()

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=chrome_options
)

driver.maximize_window()

# Open Flipkart
driver.get("https://www.flipkart.com")

# Explicit Wait
wait = WebDriverWait(driver, 10)

# -------------------------------------------------------------------------------------

# Close Login Popup (if present)
try:
    close_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//span[@role='button' and text()='✕']")
        )
    )
    close_button.click()
    print("Login popup closed successfully.")

except Exception as e:
    print(f"Exception ::: {e}")
    print("Login popup not displayed. Continuing...")

# -------------------------------------------------------------------------------------

# Locate Search Box
search_box = wait.until(
    EC.visibility_of_element_located(
        (By.NAME, "q")
    )
)

# Enter Product Name
product_name = "Laptop"

search_box.clear()
search_box.send_keys(product_name)

# Press Enter
search_box.send_keys(Keys.ENTER)

print(f"Searching for: {product_name}")

# Wait for Search Results
wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "//span[contains(text(),'results')]")
    )
)

print("Search Results Loaded Successfully!")

# -------------------------------------------------------------------------------------

filter_page = FilterPage(driver, wait)

filter_page.apply_filter("Brand", "DELL")
# # filter_page.apply_filter("Customer Ratings", "4★ & above")
# # filter_page.apply_filter("Processor Brand", "Intel")
# # filter_page.apply_filter("RAM Capacity", "16 GB")
# # filter_page.apply_filter("SSD Capacity", "512 GB")

# time.sleep(2)

# -------------------------------------------------------------------------------------

loaded_count = 0

while True:

    products = driver.find_elements(By.CSS_SELECTOR, "div[data-id]")

    # Stop if no new products appeared
    if len(products) == loaded_count:
        break

    loaded_count = len(products)

    print(f"Products Loaded: {loaded_count}")

    # Scroll to the last loaded product
    driver.execute_script(
        "arguments[0].scrollIntoView({behavior:'smooth', block:'end'});",
        products[-1]
    )

    # Wait for the next batch
    time.sleep(2)

print("All products loaded.")

# -------------------------------------------------------------------------------------

products = Products(driver)
product_list = products.fetch()

df = pd.DataFrame(product_list)

print(df.shape)
df.to_excel("flipkart_laptops.xlsx", index=False)

# -------------------------------------------------------------------------------------

print(df.columns)

df["Current Price"] = (
    df["Current Price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(int)
)

comparison_df = (
    df.groupby("Name")
    .agg(
        Lowest_Price=("Current Price", "min"),
        Highest_Price=("Current Price", "max"),
        Best_Seller=("Seller", "first")
    )
    .reset_index()
)

comparison_df["Difference"] = (
    comparison_df["Highest_Price"] -
    comparison_df["Lowest_Price"]
)

print(comparison_df.head())

with pd.ExcelWriter("flipkart_report.xlsx") as writer:

    df.to_excel(
        writer,
        sheet_name="Products",
        index=False
    )

    comparison_df.to_excel(
        writer,
        sheet_name="Comparison Report",
        index=False
    )

# print(df["Discount"].tolist())
# print(df["Discount"].str.replace("% off", "", regex=False).tolist())
s = df["Discount"].astype(str)
df["Discount"] = pd.to_numeric(s.str.extract(r'(\d+)', expand=False), errors='coerce').fillna(0).astype(int)

df["Rating"] = pd.to_numeric(
    df["Rating"],
    errors="coerce"
)

summary = {
    "Total Products": len(df),

    "Highest Price": df["Current Price"].max(),

    "Lowest Price": df["Current Price"].min(),

    "Average Price": round(df["Current Price"].mean(), 2),

    "Products Available":
        (df["Available"] == "Yes").sum(),

    "Products Out of Stock":
        (df["Available"] == "No").sum(),

    "Highest Discount":
        df["Discount"].max(),

    "Highest Rating":
        df["Rating"].max()
}

summary_df = pd.DataFrame(
    summary.items(),
    columns=["Metric", "Value"]
)

print(summary_df)

with pd.ExcelWriter("flipkart_report.xlsx") as writer:

    df.to_excel(
        writer,
        sheet_name="Products",
        index=False
    )

    comparison_df.to_excel(
        writer,
        sheet_name="Comparison Report",
        index=False
    )

    summary_df.to_excel(
        writer,
        sheet_name="Summary",
        index=False
    )

driver.quit()