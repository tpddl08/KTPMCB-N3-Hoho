from selenium.webdriver.common.by import By

from .base_page import BasePage, ERROR_BOX


class AccessPage(BasePage):
    """Mở một trang cần quyền và cho biết Moodle có từ chối không."""

    ERROR = (By.CSS_SELECTOR, ERROR_BOX)

    def go(self, path):
        self.open(path)
        return self

    def is_denied(self):
        return self.exists(self.ERROR) or "/login/" in self.url


class AdminPage(AccessPage):
    def load(self):
        return self.go("/admin/search.php")

    def is_site_admin_open(self):
        return not self.is_denied() and "/admin/" in self.url
