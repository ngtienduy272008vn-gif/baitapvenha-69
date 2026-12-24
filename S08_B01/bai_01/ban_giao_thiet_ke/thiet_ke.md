# Bản bàn giao thiết kế: trang giới thiệu sản phẩm của Đèn Đom Đóm

Bản này đóng vai tệp bàn giao của người thiết kế (như phần bàn giao thiết kế đã học ở môn IT-103): bảng màu, phông, cỡ chữ, kích thước hộp của từng thành phần. Người dựng trang làm đúng các con số trong bảng, không tự đổi. Tiệm, sản phẩm, câu chữ là hư cấu.

Bản vẽ ghi số đo bằng px; bảng dưới đã đổi sang rem theo quy ước của môn từ Session 07 (px chia 16, cỡ chữ mặc định 16 px), số px để trong ngoặc. Độ dày viền, bo góc, bóng đổ giữ đơn vị px.

## 1. Bảng màu

| Tên màu | Mã thập lục phân | Dùng cho |
|---|---|---|
| Nền trang | `#faf6ee` | nền cả trang |
| Chữ chính | `#2a2620` | chữ thân bài |
| Xanh đêm (màu chính) | `#1d3557` | tên tiệm, liên kết điều hướng, tiêu đề trang, tiêu đề mục, tên sản phẩm |
| Trắng | `#ffffff` | nền phần đầu trang, nền thẻ sản phẩm, chữ nhãn |
| Vàng nhạt | `#fff3d1` | nền phần giới thiệu |
| Vàng đom đóm | `#f4b400` | viền dưới phần đầu trang (trang trí, không dùng cho chữ) |
| Đỏ son | `#b42318` | nền nhãn giảm giá, chữ giá bán |
| Chữ phụ | `#625b51` | câu mô tả, giá gốc, chân trang |
| Viền thẻ | `#e6dfd2` | viền thẻ sản phẩm (trang trí, không dùng cho chữ) |
| Bóng thẻ | `rgba(29, 53, 87, 0.15)` | bóng đổ của thẻ sản phẩm (xanh đêm, độ đậm 15%) |

Tỷ lệ tương phản theo W3C (cách tính của Session 05 Lesson 02) của các cặp chữ trên nền:

| Chữ | Nền | Tỷ lệ |
|---|---|---|
| Chữ chính `#2a2620` | Nền trang `#faf6ee` | 13,95 : 1 |
| Xanh đêm `#1d3557` | Trắng `#ffffff` | 12,36 : 1 |
| Xanh đêm `#1d3557` | Nền trang `#faf6ee` | 11,47 : 1 |
| Xanh đêm `#1d3557` | Vàng nhạt `#fff3d1` | 11,18 : 1 |
| Trắng `#ffffff` | Đỏ son `#b42318` | 6,57 : 1 |
| Đỏ son `#b42318` | Trắng `#ffffff` | 6,57 : 1 |
| Chữ phụ `#625b51` | Trắng `#ffffff` | 6,70 : 1 |
| Chữ phụ `#625b51` | Nền trang `#faf6ee` | 6,22 : 1 |

## 2. Phông (Google Fonts, đều có bộ ký tự tiếng Việt)

| Họ phông | Độ đậm cần nhúng | Dùng cho | Danh sách phông dự phòng |
|---|---|---|---|
| Quicksand | 700 | tên tiệm, tiêu đề trang, tiêu đề mục, tên sản phẩm | `Quicksand, Arial, sans-serif` |
| Noto Sans | 400, 700 | mọi chữ còn lại | `'Noto Sans', Arial, sans-serif` |

Chỉ nhúng đúng ba kiểu chữ trên: không chữ nghiêng, không độ đậm khác.

## 3. Khởi tạo

Tệp CSS mở đầu bằng quy tắc đặt lại hộp cho mọi phần tử: `box-sizing: border-box`, `margin: 0`, `padding: 0`. Mọi khoảng cách trên trang đều do bảng ở mục 4 đặt lại; trình duyệt không còn tự thêm lề cho tiêu đề, đoạn văn, danh sách.

## 4. Các thành phần

Tên trong cột "Tên lớp (layer)" là tên người thiết kế đặt cho lớp trong bản vẽ. Ô để trống: giữ kiểu kế thừa (hoặc giá trị 0 của quy tắc khởi tạo). Lề, đệm ghi theo thứ tự trên, phải, dưới, trái như cách viết gọn của CSS.

| Tên lớp (layer) | Phần tử | Chữ | Màu chữ | Nền | Bề rộng | Lề (margin) | Đệm (padding) | Viền | Bo góc |
|---|---|---|---|---|---|---|---|---|---|
| (thân trang) | `body` | Noto Sans 1rem (16), dòng cao 1.6 | Chữ chính | Nền trang | | | | | |
| (phần đầu trang) | `header` | | | Trắng | | | 0.75rem 1rem (12 16) | chỉ cạnh dưới: 3px, nét liền, Vàng đom đóm | |
| Site Name | tên tiệm | Quicksand 1.375rem (22), 700 | Xanh đêm | | | | | | |
| (liên kết điều hướng) | `nav a` | 700, bỏ gạch chân | Xanh đêm | | | phải 1rem (16) | | | |
| (nội dung chính) | `main` | | | | 90% | 0 auto | | | |
| (mục) | `section` | | | | | trên 2rem (32) | | | |
| (tiêu đề mục) | `h2` | Quicksand 1.5rem (24) | Xanh đêm | | | dưới 1rem (16) | | | |
| Intro | phần giới thiệu | | | Vàng nhạt | | | 1.5rem 1.25rem (24 20) | | 12px |
| Intro / Title | tiêu đề trang | Quicksand 1.75rem (28), dòng cao 1.3 | Xanh đêm | | | | | | |
| Intro / Text | câu giới thiệu | 1.125rem (18) | | | | trên 0.5rem (8) | | | |
| Reason List | danh sách lý do | | | | | | trái 1.25rem (20) | | |
| (chân trang) | `footer` | 0.875rem (14) | Chữ phụ | | 90% | 2rem auto 0 (32 auto 0) | 1rem 0 (16 0) | | |
| Product Card | thẻ sản phẩm | | | Trắng | 21rem (336) | 0 auto 1.5rem (0 auto 24) | 1.25rem (20) | 1px, nét liền, Viền thẻ | 12px |
| Product Name | tên sản phẩm | Quicksand 1.25rem (20) | Xanh đêm | | | trên 0.75rem (12) | | | |
| Product Description | câu mô tả | 0.9375rem (15) | Chữ phụ | | | 0.25rem 0 0.75rem (4 0 12) | | | |
| Price Old | giá gốc | 0.9375rem (15), gạch ngang | Chữ phụ | | | | | | |
| Price | giá bán | 1.25rem (20), 700 | Đỏ son | | | | | | |
| Badge | nhãn "SALE 30%" | 0.8125rem (13), 700 | Trắng | Đỏ son | | 0 | 0.25rem 0.625rem (4 10) | | 1rem (16) |

Bóng đổ của Product Card: lệch ngang 0, lệch dọc 2px, độ nhòe 8px, màu Bóng thẻ.

Ghi chú của người thiết kế:

- Ba thẻ sản phẩm xếp từ trên xuống, mỗi thẻ nằm giữa nội dung chính, ở mọi bề rộng màn hình. Bản vẽ dàn ba thẻ thành hàng ngang sẽ làm ở buổi sau (Session 09).
- Nhãn "SALE 30%" chỉ có ở hai đèn đang giảm giá, nằm ở góc trên bên phải của thẻ: cách bên trong viền trên 0.75rem (12) và bên trong viền phải 0.75rem (12), đè lên góc ảnh. Nhãn không chiếm chỗ: tên, ảnh, giá trong thẻ không bị đẩy xuống.
- Thẻ đang giảm giá có giá gốc gạch ngang và giá giảm bằng 70% giá gốc.
- Phần đầu trang luôn ở mép trên màn hình khi cuộn, nằm trên các thẻ sản phẩm; lúc mới mở trang, phần đầu trang không che chữ nào.
- Ảnh sản phẩm gốc 560 x 350 điểm ảnh, hiện ở bề rộng 280.

## 5. Phần Nâng cao (chỉ dùng ở bài Thẻ hết hàng và nút lên đầu trang)

Thẻ thứ tư, đặt sau đèn S3 trong mục Sản phẩm:

- Nhãn: Hết hàng
- Ảnh: `den-ngu-n4.png` (trong thư mục này), chữ thay thế: Đèn ngủ nhỏ màu nâu gỗ, chao tròn, ánh sáng vàng dịu
- Tên: Đèn ngủ Đom Đóm N4
- Mô tả: Ánh sáng dịu cho giường tầng, hẹn giờ tắt sau 30 phút.
- Giá: 250.000 đồng

Nút cuối trang, chữ "Lên đầu trang", đưa người xem về đầu trang.

| Tên lớp (layer) | Phần tử | Chữ | Màu chữ | Nền | Vị trí | Đệm | Bo góc | Khác |
|---|---|---|---|---|---|---|---|---|
| Badge / Sold Out | nhãn "Hết hàng" (biến thể của Badge) | như Badge | như Badge | Chữ phụ | góc trên bên **trái** thẻ, cách bên trong viền 0.75rem (12) | như Badge | như Badge | |
| Back To Top | liên kết "Lên đầu trang" | 0.875rem (14), 700, bỏ gạch chân | Trắng | Xanh đêm | luôn cách mép phải và mép dưới **khung nhìn** 1rem (16), cả khi cuộn; nằm trên mọi thứ (lớp 20) | 0.5rem 0.875rem (8 14) | 1.5rem (24) | bóng như Product Card |

Tương phản: trắng trên chữ phụ 6,70 : 1; trắng trên xanh đêm 12,36 : 1.
