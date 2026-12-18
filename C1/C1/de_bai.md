## C1. Một tệp CSS cho hai trang của tiệm sửa giày

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: ba chỗ đặt CSS, tệp CSS ngoài, thẻ `link`, xếp chồng (Lesson 01)

**Bối cảnh.** Tiệm sửa giày Đế Bền có hai trang: bảng giá và liên hệ. Bạn Vy, con chủ tiệm, đã thử tô màu tiêu đề: trang bảng giá dùng thẻ `style`, trang liên hệ ghi thẳng `style="..."` trên tiêu đề. Chủ tiệm muốn đổi màu tiêu đề một lần là cả hai trang đổi theo, không phải sửa từng trang.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Trang `index.html` ở điện thoại (390 px):

![Giao diện mẫu C1, index.html, 390 px](mau/mau_390.png)

Trang `index.html` ở máy tính (1280 px):

![Giao diện mẫu C1, index.html, 1280 px](mau/mau_1280.png)

Trang `lien-he.html` ở điện thoại (390 px):

![Giao diện mẫu C1, lien-he.html, 390 px](mau/mau_lien_he_390.png)

Trang `lien-he.html` ở máy tính (1280 px):

![Giao diện mẫu C1, lien-he.html, 1280 px](mau/mau_lien_he_1280.png)

**Yêu cầu.**

- Tạo tệp `css/style.css` và nối vào cả hai trang. Hai trang không còn CSS trong trang và CSS nội tuyến.
- Tiêu đề trang (`h1`) màu `#8a3b12`; tiêu đề mục (`h2`) màu `#5c4033`. Giữ nguyên nội dung hai trang.

Tệp phát: `C1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** Thư mục `starter/` gồm `index.html`, `lien-he.html`.

**Đầu ra.** Thư mục `starter/` có thêm `css/style.css`. Đo ở ngăn Computed (F12) trên cả hai trang:

| Phần tử | Kiểu tính toán |
|---|---|
| `h1` | `color: rgb(138, 59, 18)` |
| `h2` | `color: rgb(92, 64, 51)` |
| Sửa màu `h1` trong tệp thành `#5c4033`, tải lại hai trang | Cả hai `h1` thành `rgb(92, 64, 51)` (thử xong trả lại màu cũ) |

**Tự kiểm.** Trong thư mục `C1`, chạy `python kiem_tra.py` (macOS, Linux: `python3 kiem_tra.py`).
