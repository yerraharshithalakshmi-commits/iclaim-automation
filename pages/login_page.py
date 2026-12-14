from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    USER = (By.ID, "userName")
    PWD = (By.ID, "pwd")
    # TODO: replace absolute XPath with a stable locator (id/name/value) once checked in DevTools
    LOGIN_BTN = (By.XPATH, "/html/body/form/center/input[1]")
    MODULE_DROPDOWN = (By.ID, "moduleIdno")

    def login(self, user, pwd):
        self.type(self.USER, user)
        self.type(self.PWD, pwd)
        self.click(self.LOGIN_BTN)

    def is_logged_in(self):
        return self.is_visible(self.MODULE_DROPDOWN)
