# KIỂM THỬ ỨNG DỤNG MÃ NGUỒN MỞ MOODLE
# Lớp 2611COMP130701
# Danh sách các thành viên trong nhóm:
- Huỳnh Hoàng Phúc - 50.01.104.121
- Trần Phước Đạt - 50.01.104.028
- Phạm Gia Khiêm - 50.01.104.072
- Trần Thị Mỹ Dung - 50.01.104.032
- Nguyễn Thị Bích Hằng - 50.01.104.040

# Tải các phần này về máy trước
- XAMPP 8.5.13: https://www.apachefriends.org/index.html
- Python 3.14: https://www.python.org/downloads/release/python-31410/
- Postman: https://www.postman.com/downloads/
- Composer: https://getcomposer.org/download/
- Docker: https://docs.docker.com/desktop/setup/install/windows-install/
- Moodle 5.3.0: https://github.com/moodle/moodle/releases/tag/v5.3.0

# Hướng dẫn làm việc cơ bản sau khi tải xong các thư viện trên
- Cài Docker phải bật Hyper-V và Virtual Machine trước
- Tải PHPUnit: composer install --working-dir=tests/unit
- Tải Selenium:
    py -3.14 -m venv venv
    venv\Scripts\activate
    pip install -r tests/ui/requirements.txt

