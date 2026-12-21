"""Kiểm thử giao diện Moodle bằng Selenium (unittest + Page Object), 12 kịch bản.
Khai báo AI: Claude hỗ trợ viết Page Object và các kịch bản; nhóm chạy trên Moodle 5.3.0 và rà soát.

Chạy (Moodle phải đang chạy ở http://localhost:8080/):
    python tests/ui/test_moodle_ui.py -v

Biến môi trường (tùy chọn):
    MOODLE_URL        mặc định http://localhost:8080
    COURSE_ID         id khóa DEMO101 (mặc định 2), dùng cho TC-QRZ-005
    ENROL_COURSE_ID   id khóa bật tự ghi danh, key test123, student chưa ghi danh (TC-ENR-008)
    DEMO_PAUSE        số giây dừng giữa các bước để quay video, ví dụ 1.5
    HEADLESS          đặt 1 để chạy không hiện trình duyệt (dùng cho CI)
"""
import os
import time
import unittest

# Bỏ biến proxy sai (nếu có) để Selenium không bị lỗi khi chạy trên máy này.
for _k in ("http_proxy", "HTTP_PROXY", "https_proxy", "HTTPS_PROXY"):
    os.environ.pop(_k, None)

from selenium import webdriver

from pages.admin_page import AccessPage, AdminPage
from pages.base_page import PAUSE
from pages.course_page import CourseCreatePage, MyCoursesPage
from pages.enrol_page import SelfEnrolPage
from pages.login_page import LoginPage

STUDENT = ("student", "password3")
TEACHER = ("teacher", "password2")
ADMIN = ("admin", "password0")
COURSE_ID = os.environ.get("COURSE_ID", "2")
ENROL_COURSE_ID = os.environ.get("ENROL_COURSE_ID", "3")


def nghi():
    """Dừng một chút để người xem kịp nhìn (chỉ khi DEMO_PAUSE > 0)."""
    if PAUSE > 0:
        time.sleep(PAUSE)


class MoodleUITest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        opts = webdriver.ChromeOptions()
        opts.add_argument("--window-size=1280,900")
        if os.environ.get("HEADLESS") == "1":
            opts.add_argument("--headless=new")
            opts.add_argument("--no-sandbox")
        cls.driver = webdriver.Chrome(options=opts)  # Selenium Manager tự tải chromedriver

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def setUp(self):
        self.driver.delete_all_cookies()
        self.login = LoginPage(self.driver)

    # ---- Đăng nhập, đăng xuất ------------------------------------------
    def test_01_TC_LOG_001_student_dang_nhap_dung(self):
        """TC-LOG-001: student / password3 đăng nhập được, thấy menu người dùng."""
        self.login.login(*STUDENT).wait_logged_in()
        self.assertTrue(self.login.is_logged_in())
        nghi()

    def test_02_TC_LOG_002_teacher_thay_khoa_DEMO101(self):
        """TC-LOG-002: teacher đăng nhập thấy khóa DEMO101 trong My courses."""
        self.login.login(*TEACHER).wait_logged_in()
        self.assertTrue(MyCoursesPage(self.driver).load().has_course("Getting Started"))
        nghi()

    def test_03_TC_LOG_003_admin_mo_duoc_quan_tri(self):
        """TC-LOG-003: admin mở được Site administration."""
        self.login.login(*ADMIN).wait_logged_in()
        self.assertTrue(AdminPage(self.driver).load().is_site_admin_open())
        nghi()

    def test_04_TC_LOG_004_student_bi_tu_choi_quan_tri(self):
        """TC-LOG-004: student mở Site administration bị từ chối."""
        self.login.login(*STUDENT).wait_logged_in()
        self.assertTrue(AdminPage(self.driver).load().is_denied())
        nghi()

    def test_05_TC_LOG_005_sai_mat_khau_bao_loi(self):
        """TC-LOG-005: sai mật khẩu báo lỗi đăng nhập, ở lại trang đăng nhập."""
        self.login.login(STUDENT[0], "sai_mat_khau")
        noi_dung = self.login.error_text()
        # Moodle 5.3 hiện "Unable to log in"; các bản cũ hiện "Invalid login".
        self.assertTrue(
            "Unable to log in" in noi_dung or "Invalid login" in noi_dung,
            "Không thấy thông báo lỗi đăng nhập",
        )
        self.assertIn("/login/", self.login.url)
        nghi()

    def test_06_TC_LOG_006_username_khong_ton_tai_cung_thong_bao(self):
        """TC-LOG-006: username không tồn tại báo lỗi giống sai mật khẩu."""
        self.login.login("khongtontai01", STUDENT[1])
        noi_dung = self.login.error_text()
        self.assertTrue("Unable to log in" in noi_dung or "Invalid login" in noi_dung)
        self.assertIn("/login/", self.login.url)
        nghi()

    def test_07_TC_LOG_007_de_trong_username(self):
        """TC-LOG-007: để trống username không đăng nhập được."""
        self.login.login("", STUDENT[1])
        self.assertFalse(self.login.is_logged_in())
        self.assertIn("/login/", self.login.url)
        nghi()

    def test_08_TC_LOG_016_018_dang_xuat_roi_mo_link_noi_bo(self):
        """TC-LOG-016/018: đăng xuất rồi mở link khóa học bị yêu cầu đăng nhập lại."""
        self.login.login(*STUDENT).wait_logged_in()
        self.login.logout()
        AccessPage(self.driver).go(f"/course/view.php?id={COURSE_ID}")
        self.assertIn("/login/", self.driver.current_url)
        nghi()

    # ---- Khóa học, ghi danh, quiz --------------------------------------
    def test_09_TC_CRS_001_tao_khoa_hop_le(self):
        """TC-CRS-001: admin tạo khóa học hợp lệ, trang khóa học hiển thị."""
        self.login.login(*ADMIN).wait_logged_in()
        short = f"AUTO{int(time.time())}"
        page = CourseCreatePage(self.driver).create("Kiểm thử tự động", short)
        self.assertIn("Kiểm thử tự động", page.title())
        nghi()

    def test_10_TC_CRS_004_trung_shortname(self):
        """TC-CRS-004: tạo khóa trùng shortname bị báo lỗi."""
        self.login.login(*ADMIN).wait_logged_in()
        short = f"DUP{int(time.time())}"
        CourseCreatePage(self.driver).create("Khóa gốc", short)
        page = CourseCreatePage(self.driver).create("Khóa trùng", short)
        self.assertNotEqual(page.shortname_error(), "")
        nghi()

    def test_11_TC_ENR_008_tu_ghi_danh_sai_key(self):
        """TC-ENR-008: tự ghi danh nhập sai key bị báo lỗi, chưa ghi danh."""
        self.login.login(*STUDENT).wait_logged_in()
        page = SelfEnrolPage(self.driver).enrol_with_key(ENROL_COURSE_ID, "sai123")
        self.assertNotEqual(page.key_error(), "")
        self.assertFalse(page.is_enrolled(ENROL_COURSE_ID))
        nghi()

    def test_12_TC_QRZ_005_student_khong_tao_duoc_quiz(self):
        """TC-QRZ-005: student mở trang thêm quiz bị từ chối."""
        self.login.login(*STUDENT).wait_logged_in()
        page = AccessPage(self.driver).go(
            f"/course/modedit.php?add=quiz&course={COURSE_ID}&section=1"
        )
        self.assertTrue(page.is_denied())
        nghi()


if __name__ == "__main__":
    unittest.main(verbosity=2)
