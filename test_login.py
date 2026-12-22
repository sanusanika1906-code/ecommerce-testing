import pytest
from pages.login_page import LoginPage

def test_valid_login(driver):
    page = LoginPage(driver)
    page.open()
    page.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

@pytest.mark.parametrize("username, password, error", [
    ("locked_out_user", "secret_sauce", "locked out"),
    ("standard_user", "wrong", "do not match"),
    ("", "secret_sauce", "Username is required"),
])
def test_invalid_login(driver, username, password, error):
    page = LoginPage(driver)
    page.open()
    page.login(username, password)
    assert error in page.error_message()