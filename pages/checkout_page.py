from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver

    def start(self):
        self.driver.find_element(By.ID, "checkout").click()

    def fill_details(self, first, last, pin):
        self.driver.find_element(By.ID, "first-name").send_keys(first)
        self.driver.find_element(By.ID, "last-name").send_keys(last)
        self.driver.find_element(By.ID, "postal-code").send_keys(pin)
        self.driver.find_element(By.ID, "continue").click()

    def finish(self):
        self.driver.find_element(By.ID, "finish").click()

    def success_message(self):
        return self.driver.find_element(By.CLASS_NAME, "complete-header").text

    def error_message(self):
        return self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text

    def logout(self):
        self.driver.find_element(By.ID, "react-burger-menu-btn").click()
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
        ).click()