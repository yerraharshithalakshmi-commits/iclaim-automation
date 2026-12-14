from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text, clear=False):
        el = self.wait.until(EC.visibility_of_element_located(locator))
        if clear:
            el.clear()
        el.send_keys(text)

    def select_by_text(self, locator, text):
        el = self.wait.until(EC.presence_of_element_located(locator))
        Select(el).select_by_visible_text(text)

    def select_by_value(self, locator, value):
        el = self.wait.until(EC.presence_of_element_located(locator))
        Select(el).select_by_value(value)

    def is_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def pick_date(self, input_locator, day, done_button=None):
        """Open a calendar widget and pick a day by its text, not by grid position."""
        self.click(input_locator)
        self.click(("xpath", f"//table//td/a[normalize-space()='{day}']"))
        if done_button:
            self.click(done_button)
