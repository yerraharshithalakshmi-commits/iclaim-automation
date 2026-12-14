import os
import pytest
from selenium import webdriver
from config.settings import BASE_URL, USERNAME, PASSWORD
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    d = webdriver.Edge()  # Selenium Manager resolves msedgedriver automatically
    d.maximize_window()
    d.get(BASE_URL)
    yield d
    d.quit()


@pytest.fixture
def logged_in_driver(driver):
    LoginPage(driver).login(USERNAME, PASSWORD)
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        drv = item.funcargs.get("driver") or item.funcargs.get("logged_in_driver")
        if drv:
            os.makedirs("reports", exist_ok=True)
            drv.save_screenshot(f"reports/{item.name}.png")
