from selenium.webdriver.common.by import By

from .base_page import BasePage


class CourseCreatePage(BasePage):
    FULLNAME = (By.ID, "id_fullname")
    SHORTNAME = (By.ID, "id_shortname")
    SAVE = (By.ID, "id_saveanddisplay")
    SHORTNAME_ERROR = (By.ID, "id_error_shortname")
    TITLE = (By.CSS_SELECTOR, "header h1, .page-header-headings h1")

    def load(self):
        self.open("/course/edit.php?category=1")
        self.present(self.FULLNAME)
        return self

    def create(self, fullname, shortname):
        self.load()
        self.type(self.FULLNAME, fullname)
        self.type(self.SHORTNAME, shortname)
        self.click(self.SAVE)
        return self

    def shortname_error(self):
        return self.find(self.SHORTNAME_ERROR).text

    def title(self):
        return self.find(self.TITLE).text


class MyCoursesPage(BasePage):
    def load(self):
        return self.open("/my/courses.php")

    def has_course(self, name_part):
        link = (By.PARTIAL_LINK_TEXT, name_part)
        self.find(link)
        return True
