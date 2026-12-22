## C2. Khung mở màn và bảng lịch của hội đua ghe

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: `%` theo phần tử cha, `vh`, `vw` theo khung nhìn, `rem` cho chữ; chọn đơn vị theo việc (Lesson 01)

**Bối cảnh.** Làng Bến Gió đưa lịch hội đua ghe lên trang để bà con ở xa mở bằng điện thoại. Bạn Lộc, cháu trưởng thôn, dựng trang trên máy tính: khung mở màn màu xanh chỉ cao bằng mấy dòng chữ, tên hội đua to quá cỡ trên máy tính, còn trên điện thoại bảng lịch và đoạn dẫn tràn qua mép phải, phải kéo ngang mới đọc được giờ đua.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C2, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa bốn khai báo trong `css/style.css`, mỗi khai báo chọn đúng đơn vị:

| Bộ chọn | Hiển thị cần có |
|---|---|
| `.cover` | Khung mở màn cao đúng bằng khung nhìn |
| `.cover h1` | Tên hội đua cỡ 40 px ở cỡ chữ Trung bình, lớn theo cài đặt cỡ chữ của người xem |
| `.lead` | Đoạn dẫn rộng ba phần tư phần tử cha |
| `table` | Bảng lịch rộng bằng phần tử cha |

**Lưu ý về `100vh`.** Trên điện thoại thật, `100vh` tính theo khung nhìn lớn nhất (lúc thanh địa chỉ đã thu lại), nên khi mới mở trang và thanh địa chỉ còn hiện, phần dưới của khung mở màn nằm khuất dưới mép màn hình; chế độ thiết bị của DevTools không cho thấy điều này. Bài này vẫn dùng `vh` theo đề. Nếu muốn tìm hiểu thêm: `svh` tính theo khung nhìn nhỏ nhất (lúc thanh địa chỉ còn hiện), `dvh` đổi theo thanh địa chỉ.

Tệp phát: `C2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở ngăn Computed, chế độ thiết bị 390 x 844 px:

| Phần tử | Kiểu tính toán |
|---|---|
| `.cover` | `height: 844px` (ở 1280 x 800 px: `800px`) |
| `.cover h1` | `font-size: 40px` ở cả 390 px và 1280 px |
| `.lead` | `width: 280.5px` |
| `table` | `width: 374px`; trang không cuộn ngang |

**Tự kiểm.** Trong thư mục `C2`, chạy `python kiem_tra.py`.
