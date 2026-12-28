## C1. Thẻ viewport và ảnh của xưởng gốm

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: thẻ viewport, ảnh co giãn `max-width: 100%; height: auto;`, thuộc tính `width`, `height` trên thẻ `img` (Lesson 01)

**Bối cảnh.** Xưởng gốm Đất Nung vừa đưa trang giới thiệu lên mạng. Khách mở bằng điện thoại thấy cả trang bị thu nhỏ, chữ li ti, phải kéo ngang mới xem hết ảnh biểu ngữ. Khi mạng chậm, đoạn chữ dưới ảnh bình gốm còn nhảy xuống một khoảng lúc ảnh tải xong.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C1, 390 px](mau/mau_390.png)

Ở máy tính bảng (768 px):

![Giao diện mẫu C1, 768 px](mau/mau_768.png)

Ở máy tính (1280 px):

![Giao diện mẫu C1, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Sửa `index.html` và `css/style.css` (giữ các khai báo có sẵn):

| Chỗ sửa | Hiển thị cần có |
|---|---|
| `head` của trang | Có thẻ viewport đúng dòng chuẩn của môn |
| Thẻ `img` ảnh bình gốm (tệp gốc 600 x 600) | Có `width`, `height` để giữ sẵn chỗ cho ảnh |
| `css/style.css` | Mọi ảnh không rộng hơn hộp chứa và giữ tỷ lệ; ảnh nhỏ hơn hộp thì giữ cỡ gốc |

Tệp phát: `C1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`, `starter/images/`.

**Đầu ra.** Trang đã sửa. Đo ở chế độ thiết bị: ở 390 px ảnh biểu ngữ 358.8 x 119.6 px, ảnh bình gốm 358.8 x 358.8 px; ở 1280 px ảnh bình gốm giữ 600 x 600 px; không cuộn ngang ở 390, 768, 1024 và 1280 px.

**Tự kiểm.** Trong thư mục `C1`, chạy `python kiem_tra.py`.
