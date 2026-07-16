from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class Products:

    def __init__(self, driver):
        self.driver = driver

    def fetch(self):

        products = self.driver.find_elements(By.CSS_SELECTOR, "div[data-id]")

        product_list = []

        for product in products:

            # print(product.text)
            try:
                name = product.find_element(By.CSS_SELECTOR, "div.RG5Slk").text
            except:
                name = ""

            try:
                current_price = product.find_element(
                    By.CSS_SELECTOR,
                    "div.hZ3P6w.DeU9vF"
                ).text
            except:
                current_price = ""

            try:
                original_price = product.find_element(
                    By.CSS_SELECTOR,
                    "div.kRYCnD.gxR4EY"
                ).text
            except:
                original_price = ""

            try:
                discount = product.find_element(
                    By.CSS_SELECTOR,
                    "div.HQe8jr span"
                ).text
            except:
                discount = ""

            try:
                rating = product.find_element(
                    By.CSS_SELECTOR,
                    "div.MKiFS6"
                ).text
            except:
                rating = ""

            try:
                reviews = product.find_element(
                    By.CSS_SELECTOR,
                    "span.PvbNMB"
                ).text
            except:
                reviews = ""

            try:
                features = [
                    f.text
                    for f in product.find_elements(
                        By.CSS_SELECTOR,
                        "li.DTBslk"
                    )
                ]
            except:
                features = []

            try:
                url = product.find_element(
                    By.CSS_SELECTOR,
                    "a.k7wcnx"
                ).get_attribute("href")
            except:
                url = ""

            # -------------------------------------------------------------------------------------

            try:
                stock_text = product.find_element(
                    By.XPATH,
                    ".//*[contains(text(),'Only') or contains(text(),'Out of Stock') or contains(text(),'Coming Soon') or contains(text(),'In Stock')]"
                ).text

            except:
                stock_text = "In Stock"      # Assume available if no message is shown

            if "Out of Stock" in stock_text:
                available = "No"

            elif "Coming Soon" in stock_text:
                available = "No"

            elif "Only" in stock_text:
                available = "Yes"

            elif "In Stock" in stock_text:
                available = "Yes"

            else:
                available = "Unknown"

            # -------------------------------------------------------------------------------------
            
            try:

                seller = self.driver.find_element(
                    By.XPATH,
                    "//span[contains(text(),'Seller')]/following::span[1]"
                ).text
            except Exception as e:
                print(f"e ::: {e}")
                seller = ""

            product_list.append({
                "Name": name,
                "Current Price": current_price,
                "Original Price": original_price,
                "Discount": discount,
                "Rating": rating,
                "Stock Status": stock_text,
                "Available": available,
                "Seller": seller,
                "Reviews": reviews,
                "Features": features,
                "URL": url
            })

        return product_list