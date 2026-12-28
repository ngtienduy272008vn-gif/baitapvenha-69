## C3. Phần đầu trang một hàng từ 768 px của phòng khám thú y

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: cú pháp `@media screen and (min-width: ...)`, điểm ngắt 768 px (Lesson 02)

**Bối cảnh.** Phòng khám thú y Bốn Chân có phần đầu trang viết cho điện thoại: tên phòng khám ở trên, bốn liên kết ở dưới. Trên máy tính bảng và máy tính, phần đầu trang vẫn hai hàng, bỏ trống cả mảng bên phải. Chủ phòng khám muốn từ 768 px trở lên mọi thứ gọn một hàng.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C3, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu C3, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu C3, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Thêm vào cuối `css/style.css` đúng một khối truy vấn phương tiện với điều kiện bề rộng từ 768 px; không sửa quy tắc gốc:

| Bộ chọn trong khối | Hiển thị cần có từ 768 px |
|---|---|
| `.site-header` | Một hàng: tên sát mép trái, điều hướng sát mép phải, cùng tâm theo chiều dọc |
| `.site-nav ul` | Hai liên kết cạnh nhau cách 1.5rem |

Tệp phát: `C3.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở chế độ thiết bị: ở 390 px và 767 px phần đầu trang vẫn hai hàng (cao 104 px ở 390 px); ở 768 px cao 70.4 px, điều hướng bắt đầu ở `x` = 387.4 px.

**Tự kiểm.** Trong thư mục `C3`, chạy `python kiem_tra.py`.
