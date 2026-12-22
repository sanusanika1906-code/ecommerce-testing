import pytest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

@pytest.fixture
def checkout(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")
    shop = InventoryPage(driver)
    shop.add_backpack()
    shop.open_cart()
    page = CheckoutPage(driver)
    page.start()
    return page

def test_successful_order(checkout):
    checkout.fill_details("Test", "User", "560001")
    checkout.finish()
    assert "Thank you" in checkout.success_message()

@pytest.mark.parametrize("first, last, pin, error", [
    ("", "User", "560001", "First Name is required"),
    ("Test", "", "560001", "Last Name is required"),
    ("Test", "User", "", "Postal Code is required"),
])
def test_missing_details(checkout, first, last, pin, error):
    checkout.fill_details(first, last, pin)
    assert error in checkout.error_message()

def test_logout(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")
    CheckoutPage(driver).logout()
    assert driver.find_element(By.ID, "login-button").is_displayed()