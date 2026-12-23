# KIỂM THỬ ỨNG DỤNG MÃ NGUỒN MỞ MOODLE
# Lớp 2611COMP130701
- Cấu trúc thư mục dựa trên của thầy nhưng nhóm có thêm các file cài đặt thư viện ở gốc để cho mọi việc được dễ dàng hơn
- Nhóm làm theo hướng A vì phần mềm ít lỗi quá và cần mô tả kiểm thư hộp trắng nên phần mã nhóm viết được đặt trong thư mục app/
- Bản Moodle nhóm xài là 5.3.0 chạy trên Windows 11, nhóm đã nhờ AI hỗ trợ và có khai báo đóng gói sẵn để khỏi cài Docker phức tạp: https://drive.google.com/file/d/1uHWo9BiXKPsr_zQ3ld2aEkMo2uem96we/view?usp=sharing

# Danh sách các thành viên trong nhóm:
- Trần Phước Đạt - 50.01.104.028
- Trần Thị Mỹ Dung - 50.01.104.032
- Nguyễn Thị Bích Hằng - 50.01.104.040
- Phạm Gia Khiêm - 50.01.104.072
- Huỳnh Hoàng Phúc - 50.01.104.121

# Tải các phần này về máy trước
- XAMPP: https://www.apachefriends.org/index.html
- Python 3.14: https://www.python.org/downloads/release/python-31410/
- Composer: https://getcomposer.org/download/
- Moodle 5.3.0: https://github.com/moodle/moodle/releases/tag/v5.3.0

# Hướng dẫn làm việc cơ bản sau khi tải xong các thư viện trên
- Tải PHPUnit: composer install
- Tải Selenium:
    py -3.14 -m venv venv
    venv\Scripts\activate
    pip install -r tests/ui/requirements.txt
