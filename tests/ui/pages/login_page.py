from selenium.webdriver.common.by import By

from .base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.ID, "loginbtn")
    ERROR = (By.CSS_SELECTOR, "#loginerrormessage, .loginerrors")
    USER_MENU = (By.CSS_SELECTOR, "#user-menu-toggle, .usermenu")
    LOGOUT = (By.CSS_SELECTOR, "a[href*='/login/logout.php']")
    LOGOUT_CONFIRM = (By.CSS_SELECTOR, "form[action*='logout.php'] button[type='submit']")

    def load(self):
        self.open("/login/index.php")
        self.present(self.USERNAME)
        return self

    def login(self, username, password):
        self.load()
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)
        return self

    def is_logged_in(self):
        return self.exists(self.USER_MENU) and "/login/" not in self.url

    def wait_logged_in(self):
        self.present(self.USER_MENU)
        return self

    def error_text(self):
        self.present(self.ERROR)
        return self.body_text

    def logout(self):
        self.click(self.USER_MENU)
        self.click(self.LOGOUT)
        if self.exists(self.LOGOUT_CONFIRM):
            self.click(self.LOGOUT_CONFIRM)
        return self
