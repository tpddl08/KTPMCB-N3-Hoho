"""Kiểm thử giao diện Moodle bằng Selenium (unittest, không cần cài thêm gói).

Chạy (Moodle phải đang chạy ở http://localhost:8080/):
    python tests/ui/test_moodle_ui.py -v

Biến môi trường (tùy chọn):
    MOODLE_URL   mặc định http://localhost:8080
    DEMO_PAUSE   số giây dừng giữa các bước để quay video, ví dụ 1.5
    HEADLESS     đặt 1 để chạy không hiện trình duyệt (dùng cho CI)
"""
import os
import time
import unittest

# Bỏ biến proxy sai (nếu có) để Selenium không bị lỗi khi chạy trên máy này.
for _k in ("http_proxy", "HTTP_PROXY", "https_proxy", "HTTPS_PROXY"):
    os.environ.pop(_k, None)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE = os.environ.get("MOODLE_URL", "http://localhost:8080").rstrip("/")
PAUSE = float(os.environ.get("DEMO_PAUSE", "0"))
USER_MENU = "#user-menu-toggle, .usermenu"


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
        cls.driver = webdriver.Chrome(options=opts)  # Selenium Manager tự tải chromedriver
        cls.wait = WebDriverWait(cls.driver, 20)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def setUp(self):
        self.driver.delete_all_cookies()

    # ---- hàm dùng chung -------------------------------------------------
    def dang_nhap(self, username, password):
        d = self.driver
        d.get(f"{BASE}/login/index.php")
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        d.find_element(By.ID, "username").send_keys(username)
        d.find_element(By.ID, "password").send_keys(password)
        nghi()
        d.find_element(By.ID, "loginbtn").click()

    # ---- các kịch bản ---------------------------------------------------
    def test_01_TC_LOG_001_student_dang_nhap_dung(self):
        """TC-LOG-001: student / password3 đăng nhập được, thấy menu người dùng."""
        self.dang_nhap("student", "password3")
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, USER_MENU)))
        self.assertNotIn("/login/", self.driver.current_url)
        nghi()

    def test_02_TC_LOG_005_sai_mat_khau_bao_loi(self):
        """TC-LOG-005: sai mật khẩu báo lỗi đăng nhập, ở lại trang đăng nhập."""
        self.dang_nhap("student", "sai_mat_khau")
        self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#loginerrormessage, .loginerrors"))
        )
        noi_dung = self.driver.find_element(By.TAG_NAME, "body").text
        # Moodle 5.3 hiện "Unable to log in"; các bản cũ hiện "Invalid login".
        self.assertTrue(
            "Unable to log in" in noi_dung or "Invalid login" in noi_dung,
            "Không thấy thông báo lỗi đăng nhập",
        )
        self.assertIn("/login/", self.driver.current_url)
        nghi()

    def test_03_TC_LOG_002_teacher_thay_khoa_DEMO101(self):
        """TC-LOG-002: teacher đăng nhập thấy khóa DEMO101 trong My courses."""
        self.dang_nhap("teacher", "password2")
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, USER_MENU)))
        self.driver.get(f"{BASE}/my/courses.php")
        link = self.wait.until(
            EC.visibility_of_element_located((By.PARTIAL_LINK_TEXT, "Getting Started"))
        )
        self.assertTrue(link.is_displayed())
        nghi()


if __name__ == "__main__":
    unittest.main(verbosity=2)
