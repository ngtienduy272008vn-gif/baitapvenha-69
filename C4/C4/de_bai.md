## C4. Bảng giá giặt sấy ở ký túc xá

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: bảng, hàng, ô tiêu đề, ô dữ liệu, đầu bảng và thân bảng (Lesson 04)

**Bối cảnh.** Phòng giặt sấy tự phục vụ ở tầng 1 ký túc xá dán mã QR dẫn tới trang bảng giá. Bạn trực phòng gõ bảng giá trong một đoạn văn, canh cột bằng khoảng trắng. Trên trang, các cột biến mất, giá dính sát khối lượng; có bạn đọc nhầm giá gói giặt chăn và mang thiếu tiền.

**Giao diện mẫu.** Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây (kể cả tên trên tab). Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu C4 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất (có sẵn) |
| 2 | Tiêu đề mục (có sẵn) |
| 3 | Hàng tên cột: chữ đậm, căn giữa |
| 4 | Ba hàng dữ liệu, mỗi hàng một gói |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu C4 ở 1280 px](mau/mau_1280.png)

Sơ đồ ô của bảng (viền chỉ để bạn nhìn rõ từng ô; bảng này không có ô gộp; bài nộp không có viền):

![Sơ đồ ô của bảng bài C4](mau/so_do_o.png)


**Yêu cầu.** Thay đoạn văn bằng một bảng dữ liệu đúng nghĩa: hàng đầu gọi tên ba cột, ba hàng sau là ba gói. Trình duyệt và trình đọc màn hình phải phân biệt được hàng tên cột với các hàng dữ liệu. Không tự thêm đường kẻ cho bảng.

Tệp phát: `C4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (bảng giá đang là một đoạn văn).

**Đầu ra.** Tệp `index.html` có bảng 4 hàng, 3 cột:

| Gói | Khối lượng | Giá |
|---|---|---|
| Giặt | Dưới 5 kg | 15.000 đồng |
| Giặt và sấy | Dưới 5 kg | 25.000 đồng |
| Giặt chăn | Một chiếc | 30.000 đồng |

Trên trang thật, hàng tên cột đậm và căn giữa, bảng không có đường kẻ.

**Tự kiểm.** Trong thư mục `C4`, chạy `python kiem_tra.py`.
