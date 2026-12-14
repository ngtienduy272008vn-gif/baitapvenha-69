## C1. Thông báo tuyển thành viên của câu lạc bộ guitar

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: bộ khung trang, ba thẻ cấu hình trong phần đầu trang (Lesson 02)

**Bối cảnh.** Câu lạc bộ Guitar Dây Sáu cần một trang thông báo tuyển thành viên. Bạn Thảo gõ ba dòng nội dung vào `index.html`, mở trên máy mình thấy ổn. Khi mở thử ở chế độ giả lập điện thoại qua một máy chủ thử không gửi kèm bảng mã, chữ có dấu thành ký tự lạ, cả trang bị thu nhỏ, tab không hiện tên câu lạc bộ. Người xem không đọc được hạn đăng ký thì câu lạc bộ tuyển thiếu người. (Live Server có gửi kèm bảng mã nên mở qua Live Server không thấy lỗi chữ; máy chủ thật thì chưa chắc.)

**Giao diện mẫu.** Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây (kể cả tên trên tab). Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu C1 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất của trang |
| 2 | Đoạn giới thiệu, một đoạn riêng |
| 3 | Dòng hạn đăng ký, một đoạn riêng |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu C1 ở 1280 px](mau/mau_1280.png)


**Yêu cầu.** Bổ sung phần còn thiếu để tệp thành một trang HTML chuẩn của môn: trình duyệt biết loại tài liệu, ngôn ngữ, bảng mã, cách hiển thị trên màn hình nhỏ và tên trang. Giữ nguyên ba dòng nội dung.

Tệp phát: `C1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (ba dòng nội dung, chưa có phần khung).

**Đầu ra.** Tệp `index.html` đã hoàn chỉnh. Ví dụ kết quả khi mở ở chế độ thiết bị 390 px:

| Quan sát | Trước khi sửa | Sau khi sửa |
|---|---|---|
| Tên trang | chưa có | Câu lạc bộ Guitar Dây Sáu |
| Bề rộng dàn trang | 980 px | 390 px |
| Tỷ lệ hiển thị | 0,398 | 1 |
| Cỡ chữ dòng tiêu đề nhìn thấy | khoảng 12,7 px | 32 px |

**Tự kiểm.** Trong thư mục `C1`, chạy `python kiem_tra.py`.
