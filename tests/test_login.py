import pytest
from pages.login_page import LoginPage
from config.settings import USERNAME, PASSWORD


@pytest.mark.smoke
def test_valid_login(driver):
    page = LoginPage(driver)
    page.login(USERNAME, PASSWORD)
    assert page.is_logged_in(), "Module dropdown not shown after login"


@pytest.mark.regression
@pytest.mark.parametrize("user,pwd", [("wrong", "wrong"), ("", "")])
def test_invalid_login(driver, user, pwd):
    page = LoginPage(driver)
    page.login(user, pwd)
    assert not page.is_logged_in()
