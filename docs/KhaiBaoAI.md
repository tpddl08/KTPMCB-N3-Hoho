## Khai báo sử dụng AI Claude - Chương 8 (Kiểm thử tự động và hồi quy)

| Công cụ | Dùng để làm gì | Đầu ra sử dụng | Nhóm đã kiểm tra, sửa gì |
|---|---|---|---|
| Claude | Viết 6 ca đơn vị bổ sung, 12 kịch bản Selenium theo Page Object, tệp `ci.yml`, nội dung Chương 8 | `tests/unit/NopBaiTest.php`, `tests/unit/XepLoaiTest.php`, `tests/ui/`, `.github/workflows/ci.yml`, Chương 8 | Chạy PHPUnit 25/25, CI xanh trên GitHub Actions, chạy 12 kịch bản trên Moodle 5.3.0 và sửa locator khi cần, đối chiếu kết quả mong đợi với đặc tả |
