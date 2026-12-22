import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.fixture
def shop(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")
    return InventoryPage(driver)

@pytest.mark.parametrize("option, reverse", [("lohi", False), ("hilo", True)])
def test_sort_by_price(shop, option, reverse):
    shop.sort_by(option)
    prices = shop.prices()
    assert prices and prices == sorted(prices, reverse=reverse)

def test_add_to_cart(shop):
    shop.add_backpack()
    assert shop.cart_count() == 1

def test_remove_from_cart(shop):
    shop.add_backpack()
    shop.remove_backpack()
    assert shop.cart_count() == 0

def test_item_appears_in_cart(shop):
    shop.add_backpack()
    shop.open_cart()
    assert "Sauce Labs Backpack" in shop.item_names()