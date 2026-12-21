# Kế hoạch kiểm thử Moodle

## 1. Phạm vi
- Trong phạm vi:
    - Đăng nhập/Đăng xuất và quản lý tài khoản: kiểm thử đăng nhập đúng/sai, khóa tài khoản, đăng xuất, đổi mật khẩu, tạo và sửa tài khoản.
    - Tạo và quản lý khóa học: kiểm thử tạo khóa học, tên và tên viết tắt, ngày bắt đầu, hiển thị, sao lưu và khôi phục.
    - Ghi danh: kiểm thử theo trạng thái khóa học, thời gian ghi danh, sĩ số tối đa và gán vai trò.
    - Tạo và làm bài kiểm tra: kiểm thử số lần làm, thời gian mở/đóng, giới hạn thời gian và chấm điểm tự động.
    - Nộp bài tập và chấm điểm: kiểm thử nộp bài, nộp muộn, trừ điểm theo số ngày trễ, chấm điểm và phản hồi.
    - Thảo luận diễn đàn: kiểm thử tạo chủ đề, trả lời, sửa/xóa bài và nội dung

- Ngoài phạm vi:
    - Kiểm thử tải và hiệu năng: môi trường cục bộ không đại diện cho môi trường triển khai thực, và không nằm trong yêu cầu đề tài.
    - Quét bảo mật bằng OWASP ZAP/Burp: ngoài yêu cầu học phần, nhóm chỉ kiểm thử bảo mật thủ công mức cơ bản (phân quyền, XSS).
    - Plugin bên thứ ba và module ngoài 6 chức năng: do giới hạn thời gian và nhân lực
    - Tích hợp dịch vụ bên ngoài và gửi email thật: cần tài khoản và máy chủ ngoài, có thể phát sinh tác động thật, không được phép kiểm thử.
    - Chỉ nền tảng web

## 2. Mục tiêu
- Viết ca kiểm thử thủ công mức thấp cho cả 6 chức năng, 101 ca trong sheet TestCase.
- Mọi yêu cầu ở Chương 2 có ca kiểm thử, đạt 100% yêu cầu có >= 1 ca trong RTM.
- Áp dụng EP/BVA cho các trường dữ liệu, đạt 4 trường.
- Áp dụng bảng quyết định/chuyển trạng thái, đạt 2 quy tắc nghiệp vụ.
- Phân tích hộp trắng 3 hàm nhóm tự viết lại, đạt độ bao phủ nhánh 100%.
- Viết kiểm thử đơn vị và kiểm thử tự động giao diện, đạt 25 ca đơn vị và 12 kịch bản tự động.
- Thực thi toàn bộ ca thủ công và >= 2 phiên thăm dò, đạt 100% ca đã thực thi.
- Phát hiện và ghi nhận lỗi có minh chứng, lỗi trên GitHub Issues kèm ảnh/log.


## 3. Cách tiếp cận kiểm thử
- Đơn vị (hộp trắng, chức năng): CFG, V(G), đường cơ sở, bao phủ nhánh và lệnh. Công cụ: PHPUnit.
- Hệ thống thủ công: chức năng, tiêu cực, biên, phân quyền, XSS cơ bản; EP, BVA, bảng quyết định, chuyển trạng thái, đoán lỗi, thăm dò có điều lệ. Công cụ: Excel (TestCase, RTM), trình duyệt.
- Hệ thống tự động: giao diện và hồi quy; Page Object, kịch bản đăng nhập-ghi danh-làm bài-nộp bài. Công cụ: Selenium, GitHub Actions.
- Quản lý lỗi: ghi nhận và theo dõi vòng đời; phân loại severity/priority, 5 Whys. Công cụ: GitHub Issues.


## 4. Tiêu chí đầu vào và đầu ra
- Tiêu chí đầu vào:
  - Moodle v5.3.0 cài đặt và chạy ổn định trên máy cục bộ, đăng nhập được bằng tài khoản quản trị.
  - Đã có dữ liệu giả lập, không dùng thông tin cá nhân thật.
  - Đặc tả yêu cầu đã thống nhất, mỗi yêu cầu và điều kiện kiểm thử.
  - Kho GitHub đã bật GitHub Issues và GitHub Actions, mẫu Hồ sơ kiểm thử đã sẵn sàng.
- Tiêu chí đầu ra:
  - 100% ca kiểm thử thủ công được thực thi, có kết quả Pass/Fail/Blocked.
  - RTM: 100% yêu cầu có ít nhất một ca kiểm thử.
  - Độ bao phủ nhánh của 3 hàm hộp trắng đạt 100%.
  - 25 ca đơn vị và 12 kịch bản tự động chạy được trên GitHub Actions, có kết quả hồi quy trước/sau sửa lỗi.
  - Không còn lỗi mức Critical ở trạng thái mở mà chưa được giải thích

## 5. Môi trường kiểm thử
- Hệ điều hành: Windows 11.
- Ứng dụng kiểm thử: Moodle v5.3.0 chạy cục bộ
- Nền tảng chạy: PHP, Python,... đã cài trên máy nhóm.
- Kiểm thử tự động: Selenium (Python), PHPUnit, Github Actions
- CI và quản lý lỗi: GitHub Actions, GitHub Issues trên kho Github nhóm
- Dữ liệu kiểm thử: dữ liệu giả lập gồm tài khoản quản trị, giảng viên, sinh viên và khóa học mẫu.


## 6. Phân công
| Thành viên | Vai trò  | Nhiệm vụ chính |
|---|---|---|
| Huỳnh Hoàng Phúc | Test Leader | Lập kế hoạch, theo dõi tiến độ, kiểm thử hộp trắng và độ bao phủ, thiết lập CI, tổng hợp báo cáo |
| Trần Phước Đạt | Test Designer | Đặc tả yêu cầu, phân tích rủi ro, thiết kế ca kiểm thử EP, BVA |
| Phạm Gia Khiêm | Test Designer | Thiết kế ca kiểm thử với bảng quyết định, chuyển trạng thái, lập RTM |
| Trần Thị Mỹ Dung | Manual Tester | Thực thi ca thủ công, đơn vị, giao diện, phiên thăm dò, ghi lỗi lên GitHub Issues |
| Nguyễn Thị Bích Hằng | Manual Tester | Thực thi ca thủ công, phiên thăm dò, CI, hồi quy, ghi lỗi, hỗ trợ kịch bản tự động |


## 7. Lịch trình dự kiến
| Thời điểm | Công việc |
|---|---|
| Buổi 2 | Lập nhóm, tạo kho GitHub |
| Buổi 3 | Nộp phiếu đăng ký đề tài lên LMS, đẩy bản nháp kế hoạch lên GitHub |
| Buổi 4 đến 6 | Đặc tả, điều kiện kiểm thử, ca kiểm thử vòng 1 |
| Buổi 7 | Nộp kế hoạch PDF và Excel (RTM, TestCase), đạt 50% ca |
| Buổi 8 | Hộp trắng cho 3 hàm |
| Buổi 9 | 25 kiểm thử đơn vị, đưa vào CI |
| Buổi 10 | Kiểm thử tự động, hồi quy, báo cáo hoàn tất sản phẩm |

## 8. Phân tích rủi ro

Nhóm xác định 6 rủi ro, gồm 5 rủi ro sản phẩm (SP) và 1 rủi ro dự án (DA). Mỗi rủi ro được chấm theo khả năng xảy ra (K) và mức ảnh hưởng (A) trên thang 1-5; mức rủi ro = K × A. Quy ước mức: 15-25 Rất cao; 10-14 Cao; 5-9 Trung bình; 1-4 Thấp.

- Bảng đánh giá rủi ro

| Mã | Rủi ro | Loại | K | A | Mức | Xếp loại |
|--------|------------|----------|-------|-------|---------|--------------|
| SP01 | Xem được bài làm hoặc điểm của người khác do phân quyền sai | SP | 2 | 5 | 10 | Cao |
| SP02 | Bài kiểm tra chấm sai khi câu hỏi số có làm tròn hoặc đáp án nhiều phần | SP | 3 | 4 | 12 | Cao |
| SP03 | Nội dung trong khóa học hoặc diễn đàn chứa mã kịch bản | SP | 3 | 4 | 12 | Cao |
| SP04 | Mất dữ liệu bài nộp hoặc điểm khi nâng cấp hoặc sao lưu lỗi | SP | 2 | 5 | 10 | Cao |
| SP05 | Bài kiểm tra mở/đóng sai múi giờ, sinh viên bị từ chối đúng hạn | SP | 3 | 3 | 9 | Trung bình |
| SP06 | Điểm số được tính hoặc hiển thị sai | SP | 3 | 5 | 15 | Rất cao |
| SP07 | Ghi danh sai hoặc sinh viên truy cập được khóa học không được phép | SP | 3 | 4 | 12 | Cao |
| SP08 | Lỗi khi nhiều sinh viên làm bài hoặc nộp bài cùng lúc | SP | 3 | 4 | 12 | Cao |
| DA01 | Năm thành viên phối hợp kém, trùng việc, commit dồn cuối kỳ | DA | 4 | 3 | 12 | Cao |

- Ma trận nhiệt rủi ro:

| K × A | A = 1 | A = 2 | A = 3 | A = 4 | A = 5 |
|-------|-------|-------|-------|-------|-------|
| K = 5 |  |  |  |  |  |
| K = 4 |  |  | DA01 |  |  |
| K = 3 |  |  | SP05 | SP02, SP03, SP07, SP08 | SP06 |
| K = 2 |  |  |  |  | SP01, SP04 |
| K = 1 |  |  |  |  |  |


## 9. Ước lượng nỗ lực

Nhóm ước lượng ba công việc chính bằng phương pháp ba điểm: E = (a + 4m + b) / 6 và độ lệch chuẩn SD = (b − a) / 6, trong đó a là ước lượng lạc quan, m là khả dĩ nhất, b là bi quan.

- Ước lượng nỗ lực bằng phương pháp ba điểm

| Công việc | a (giờ) | m (giờ) | b (giờ) | E (giờ) | SD (giờ) |
|---------------|-------------|-------------|-------------|-------------|--------------|
| Thiết kế ca kiểm thử (101 ca, EP/BVA, bảng quyết định, RTM) | 20 | 28 | 40 | 28.67 | 3.33 |
| Thực thi thủ công (101 ca, 2 phiên thăm dò) và ghi lỗi | 14 | 20 | 30 | 20.67 | 2.67 |
| Kiểm thử hộp trắng, đơn vị, tự động và hồi quy (CI) | 22 | 30 | 46 | 31.33 | 4.00 |
| Tổng cộng |  |  |  | 80.67 | 5.85 |
