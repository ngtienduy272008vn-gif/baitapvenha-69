## C4. Trang buổi chụp ảnh của câu lạc bộ Ống Kính Chậm

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: thẻ ngữ nghĩa `header`, `nav`, `main`, `footer`; vùng trong cây trợ năng (Lesson 03)

**Bối cảnh.** Câu lạc bộ ảnh có một thành viên khiếm thị theo dõi lịch đi chụp bằng trình đọc màn hình. Theo W3C WAI, trình đọc màn hình dùng các vùng của trang để nhảy tới thanh điều hướng hay nội dung chính. Trang hiện tại bọc mọi phần bằng `div` có `class` như `site-header`, `site-nav`: trên màn hình trông ổn, nhưng cây trợ năng của Chrome không có vùng nào.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C4, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C4, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Thay các `div` mang tên vùng bằng thẻ ngữ nghĩa đúng vai trò. Giữ nguyên nội dung, liên kết và `id`; không thêm thẻ không cần.

Tệp phát: `C4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`.

**Đầu ra.** Tệp `index.html`. Ví dụ đo trên Chrome:

| Đo | Trước khi sửa | Sau khi sửa |
|---|---|---|
| Ảnh chụp trang ở 390 px và 1280 px | Gốc để so | Giống hệt từng điểm ảnh |
| Số vùng trong cây trợ năng | 0 | 4: banner, navigation, main, contentinfo |

Xem vùng: F12, thẻ Elements, chọn phần tử, mở ngăn Accessibility.

**Tự kiểm.** Trong thư mục `C4`, chạy `python kiem_tra.py`.
