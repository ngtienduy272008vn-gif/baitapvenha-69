# Bản bàn giao thiết kế: trang giới thiệu Tiệm In Mực Tím

Bản này đóng vai tệp bàn giao của người thiết kế (như phần bàn giao thiết kế đã học ở môn IT-103): bảng màu, phông, cỡ chữ, kích thước của từng thành phần. Người dựng trang làm đúng các con số trong bảng, không tự đổi. Tiệm, nhân vật, câu chữ là hư cấu.

## 1. Bảng màu

| Tên màu | Mã thập lục phân | Dùng cho |
|---|---|---|
| Nền trang | `#faf7fc` | nền của cả trang |
| Chữ chính | `#2a2433` | chữ thân bài |
| Tím mực (màu chính) | `#4b2a75` | tên tiệm, liên kết điều hướng, tiêu đề mục, nền khối tiêu đề lớn, chữ và viền nút phụ, viền trái khối trích dẫn |
| Trắng | `#ffffff` | chữ tiêu đề lớn, nền nút phụ |
| Tím nhạt | `#e7dcf4` | chữ câu dẫn trong khối tiêu đề lớn |
| Vàng nhấn | `#ffc845` | nền và viền nút chính |
| Chữ trên nền vàng | `#2a1846` | chữ nút chính |
| Nền trích dẫn | `#f1eaf8` | nền khối trích dẫn |
| Chữ phụ | `#5d5666` | dòng tác giả câu trích, chân trang |

Người thiết kế đã tính sẵn tỷ lệ tương phản theo W3C (cách tính của Session 06 Lesson 02) cho các cặp chữ trên nền:

| Chữ | Nền | Tỷ lệ |
|---|---|---|
| Chữ chính `#2a2433` | Nền trang `#faf7fc` | 14,14 : 1 |
| Tím mực `#4b2a75` | Nền trang `#faf7fc` | 10,48 : 1 |
| Trắng `#ffffff` | Tím mực `#4b2a75` | 11,13 : 1 |
| Tím nhạt `#e7dcf4` | Tím mực `#4b2a75` | 8,45 : 1 |
| Chữ trên nền vàng `#2a1846` | Vàng nhấn `#ffc845` | 10,32 : 1 |
| Tím mực `#4b2a75` | Trắng `#ffffff` | 11,13 : 1 |
| Chữ chính `#2a2433` | Nền trích dẫn `#f1eaf8` | 12,77 : 1 |
| Chữ phụ `#5d5666` | Nền trang `#faf7fc` | 6,62 : 1 |

## 2. Phông (Google Fonts, đều có bộ ký tự tiếng Việt)

| Họ phông | Độ đậm cần nhúng | Dùng cho | Danh sách phông dự phòng |
|---|---|---|---|
| Montserrat | 700 | tên tiệm, tiêu đề lớn, tiêu đề mục | `Montserrat, Arial, sans-serif` |
| Source Sans 3 | 400, 700 | mọi chữ còn lại | `'Source Sans 3', Arial, sans-serif` |

Chỉ nhúng đúng ba kiểu chữ trên: không chữ nghiêng, không độ đậm khác.

## 3. Các thành phần

Tên trong cột "Tên lớp (layer)" là tên người thiết kế đặt cho lớp trong bản vẽ. Các ô để trống: giữ kiểu của trình duyệt hoặc kiểu kế thừa từ thân trang.

| Tên lớp (layer) | Phần tử | Phông, cỡ, độ đậm | Dòng cao | Màu chữ | Nền | Đệm | Viền | Bo góc | Căn chữ |
|---|---|---|---|---|---|---|---|---|---|
| (thân trang) | `body` | Source Sans 3, 16px, 400 | 1.6 | Chữ chính | Nền trang | | | | |
| Site Name | tên tiệm | Montserrat, 20px, 700 | | Tím mực | | | | | |
| (liên kết điều hướng) | `nav a` | 700, bỏ gạch chân | | Tím mực | | | | | |
| (tiêu đề mục) | `h2` | Montserrat, 24px | | Tím mực | | | | | |
| (chân trang) | `footer` | 14px | | Chữ phụ | | | | | |
| Hero | khối tiêu đề lớn | | | | Tím mực | 40px trên dưới, 24px trái phải | | 16px | giữa |
| Hero / Title | tiêu đề lớn | Montserrat, 32px, 700 | 1.25 | Trắng | | | | | |
| Hero / Subtitle | câu dẫn | 18px | | Tím nhạt | | | | | |
| Btn | phần chung của mọi nút | 700, bỏ gạch chân | | | | 10px trên dưới, 22px trái phải | | 8px | |
| Btn / Primary | nút chính | | | Chữ trên nền vàng | Vàng nhấn | | 2px, nét liền, Vàng nhấn | | |
| Btn / Secondary | nút phụ | | | Tím mực | Trắng | | 2px, nét liền, Tím mực | | |
| Quote Card | khối trích dẫn | 20px | 1.5 | | Nền trích dẫn | 16px trên dưới, 24px trái phải | chỉ cạnh trái: 6px, nét liền, Tím mực | 8px | |
| Quote Author | dòng tác giả | 15px, 700 | | Chữ phụ | | 0 trên dưới, 40px trái phải | | | phải |

Ghi chú của người thiết kế:

- Nút chính và nút phụ dùng ở hai nơi: trong khối tiêu đề lớn (nền tím) và trong mục Liên hệ (nền trang). Ở cả hai nơi, nút trông giống hệt nhau.
- Dòng tác giả đứng ngay dưới khối trích dẫn, mép phải thẳng với mép phải của khối.
- Ảnh `quay-in.png` gốc 640 x 400 điểm ảnh, hiện ở bề rộng 320.

## 4. Phần Nâng cao (chỉ dùng ở bài Bảng giá và câu trích thứ hai)

| Tên lớp (layer) | Phần tử | Chữ | Màu chữ | Nền | Đệm | Căn chữ |
|---|---|---|---|---|---|---|
| Price Table | bảng giá | | | | | |
| (ô tiêu đề của Price Table) | `th` của bảng giá | | Trắng | Tím mực | 8px trên dưới, 12px trái phải | trái |
| (ô dữ liệu của Price Table) | `td` của bảng giá | | | Trắng | 8px trên dưới, 12px trái phải | |
| Price | ô giá | 700 | Tím mực | | | |

Câu trích thứ hai dùng lại đúng hai thành phần Quote Card và Quote Author.
