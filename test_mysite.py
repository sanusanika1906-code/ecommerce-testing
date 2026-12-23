from pathlib import Path
import pytest
from selenium.webdriver.common.by import By

PAGE = (Path(__file__).parent / "mysite" / "login.html").resolve().as_uri()

def submit(driver, user, password, button):
    for field, value in (("user", user), ("pass", password)):
        box = driver.find_element(By.ID, field)
        box.clear()
        box.send_keys(value)
    driver.find_element(By.ID, button).click()
    return driver.find_element(By.ID, "msg").text

@pytest.fixture
def page(driver):
    driver.get(PAGE)
    return driver

def test_signup(page):
    assert submit(page, "asha", "test123", "signup") == "Account created"

def test_duplicate_user(page):
    submit(page, "asha", "test123", "signup")
    assert submit(page, "asha", "test123", "signup") == "Username already exists"

def test_empty_fields(page):
    assert submit(page, "", "", "signup") == "Enter username and password"

def test_login_success(page):
    submit(page, "asha", "test123", "signup")
    assert submit(page, "asha", "test123", "login") == "Welcome asha"

def test_wrong_password(page):
    submit(page, "asha", "test123", "signup")
    assert submit(page, "asha", "wrong", "login") == "Wrong username or password"
