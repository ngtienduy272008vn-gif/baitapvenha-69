## C1. Cỡ chữ theo cài đặt cho trang tiệm kính mắt

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: đơn vị tuyệt đối `px`, đơn vị tương đối `rem`, đổi px của bản thiết kế sang rem (Lesson 01)

**Bối cảnh.** Tiệm kính Tròng Trong bán kính đọc sách, khách phần lớn đã ngoài sáu mươi. Nhiều bác đặt Chrome ở Cỡ chữ: Lớn, nhưng trang của tiệm vẫn nhỏ như cũ vì tệp CSS ghi mọi cỡ chữ bằng `px`. Chủ tiệm muốn chữ lớn theo cài đặt của khách, còn ở cỡ Trung bình trang giữ đúng như bản thiết kế.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C1, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C1, 1280 px](mau/mau_1280.png)

**Yêu cầu.**

- Đổi sáu khai báo `font-size` trong `css/style.css` sang `rem` (px của bản thiết kế chia 16). Không đổi khai báo nào khác, không thêm quy tắc.
- Không đặt cỡ chữ cho thẻ `html`; chiều cao dòng của thân trang giữ số không đơn vị.

Tệp phát: `C1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/css/style.css`.

**Đầu ra.** Tệp `css/style.css` đã sửa. Đo ở ngăn Computed (kiểu tính toán) với hai mức Cỡ chữ của Chrome (Cài đặt, Giao diện, Cỡ chữ):

| Phần tử | Cỡ Trung bình | Cỡ Lớn |
|---|---|---|
| Đoạn văn đầu `main` | `font-size: 18px`, `line-height: 27px` | `font-size: 22.5px`, `line-height: 33.75px` |
| Tiêu đề trang `h1` | `32px` | `40px` |
| Giá "180.000 đồng" | `20px` | `25px` |
| Dòng chân trang | `14px` | `17.5px` |

**Tự kiểm.** Trong thư mục `C1`, chạy `python kiem_tra.py`.
