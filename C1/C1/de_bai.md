## C1. Hai hàng liên kết của phòng leo núi trong nhà

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `display: flex` đặt trên phần tử cha, con trực tiếp thành phần tử linh hoạt, bỏ vùng đệm và dấu đầu dòng của danh sách (Lesson 01)

**Bối cảnh.** Phòng leo núi trong nhà Vách Đá vừa có trang giới thiệu. Bốn liên kết điều hướng ở đầu trang và ba liên kết ở chân trang đều xếp chồng thành từng dòng, có dấu chấm đầu dòng, lùi vào so với tên phòng. Chủ phòng muốn mỗi nhóm nằm trên một hàng, còn danh sách lịch lớp ở giữa trang vẫn đọc từ trên xuống.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C1, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C1, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `css/style.css` (giữ các khai báo có sẵn):

| Bộ chọn | Hiển thị cần có |
|---|---|
| Danh sách trong `nav` | Là hộp linh hoạt; không còn vùng đệm trái, không còn dấu đầu dòng |
| `.footer-links` | Như danh sách trong `nav` |
| `.class-list` | Giữ nguyên: không đặt `display: flex` |

Tệp phát: `C1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở chế độ thiết bị 390 px: bốn mục của `nav` có cùng `y` (62.4 px) và `x` tăng dần (16, 82.6, 163.1, 258); ba mục của `.class-list` vẫn nằm ba dòng khác nhau.

**Tự kiểm.** Trong thư mục `C1`, chạy `python kiem_tra.py`.
