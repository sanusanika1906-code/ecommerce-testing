import os
import re
import pytest
import pytest_html
from selenium import webdriver

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    driver = item.funcargs.get("driver")

    if driver and report.failed and report.when in ("setup", "call"):
        os.makedirs("screenshots", exist_ok=True)
        name = re.sub(r"\W+", "_", item.name)
        driver.save_screenshot(f"screenshots/{name}.png")
        image = driver.get_screenshot_as_base64()
        report.extras = getattr(report, "extras", []) + [
            pytest_html.extras.png(image)
        ]