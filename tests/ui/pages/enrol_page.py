from selenium.webdriver.common.by import By

from .base_page import BasePage


class SelfEnrolPage(BasePage):
    KEY = (By.ID, "id_enrolpassword")
    SUBMIT = (By.ID, "id_submitbutton")
    KEY_ERROR = (By.CSS_SELECTOR, "#id_error_enrolpassword, .invalid-feedback")

    def enrol_with_key(self, course_id, key):
        self.open(f"/enrol/index.php?id={course_id}")
        self.type(self.KEY, key)
        self.click(self.SUBMIT)
        return self

    def key_error(self):
        return self.find(self.KEY_ERROR).text

    def is_enrolled(self, course_id):
        """Đã ghi danh thì mở khóa không bị chuyển về trang ghi danh."""
        self.open(f"/course/view.php?id={course_id}")
        return "/enrol/index.php" not in self.url
