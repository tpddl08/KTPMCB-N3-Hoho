"""Lớp cha của mọi Page Object: địa chỉ Moodle, chờ tường minh, thao tác chung.
Khai báo AI: Claude hỗ trợ viết; nhóm rà soát và chạy thử."""
import os

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = os.environ.get("MOODLE_URL", "http://localhost:8080").rstrip("/")
PAUSE = float(os.environ.get("DEMO_PAUSE", "0"))
ERROR_BOX = "[data-rel='fatalerror'], .alert-danger, .errorbox"


class BasePage:
    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path):
        self.driver.get(f"{BASE}{path}")
        return self

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def exists(self, locator):
        return len(self.driver.find_elements(*locator)) > 0

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        el = self.find(locator)
        el.clear()
        if text:
            el.send_keys(text)

    @property
    def url(self):
        return self.driver.current_url

    @property
    def body_text(self):
        return self.driver.find_element("tag name", "body").text
