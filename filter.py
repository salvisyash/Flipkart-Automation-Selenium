from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class FilterPage:

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def apply_filter(self, label_value, filter_value):

        # Click on Brand section
        brand_section = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, f"//div[normalize-space()='{label_value}']")
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            brand_section
        )

        self.driver.execute_script(
            "arguments[0].click();",
            brand_section
        )

        # brands = self.driver.find_elements(By.XPATH, "//div[@title]")

        # print("Total brands:", len(brands))

        # for b in brands:
        #     print(b.get_attribute("title"))

        element = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, f"//div[@title='{filter_value}']//label")
            )
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

        print(f"{filter_value} filter applied.")