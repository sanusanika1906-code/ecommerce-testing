from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    def sort_by(self, value):
        box = self.driver.find_element(By.CLASS_NAME, "product_sort_container")
        Select(box).select_by_value(value)

    def prices(self):
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_price")
        return [float(i.text.replace("$", "")) for i in items]

    def add_backpack(self):
        self.driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    def remove_backpack(self):
        self.driver.find_element(By.ID, "remove-sauce-labs-backpack").click()

    def cart_count(self):
        badge = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        return int(badge[0].text) if badge else 0

    def open_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.ID, "checkout"))
        )

    def item_names(self):
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item_name")
        return [i.text for i in items]