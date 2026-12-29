# Bản bàn giao thiết kế: trang chủ Góc Phím Chuột cho mọi màn hình

Bản này đóng vai tệp bàn giao của người thiết kế (như phần bàn giao thiết kế đã học ở môn IT-103): bảng màu, phông, cỡ chữ, khoảng cách và cách xếp từng vùng ở **ba khung bản vẽ**: điện thoại, máy tính bảng (bề rộng từ 768 px), máy tính (bề rộng từ 1024 px). Người dựng trang làm đúng các con số trong bảng, không tự đổi. Cửa hàng, sản phẩm, giá, địa chỉ là hư cấu.

Bản vẽ vẽ khung điện thoại trước (khung gốc), hai khung lớn hơn chỉ ghi **điều thay đổi** so với khung trước nó. Người dựng trang viết theo đúng thứ tự đó: ưu tiên điện thoại trước (mobile-first), quy tắc gốc cho điện thoại, mở rộng bằng hai khối `@media (min-width: 768px)` và `@media (min-width: 1024px)`.

## 1. Bảng màu (giữ như trang cũ)

| Tên màu | Mã thập lục phân | Dùng cho |
|---|---|---|
| Nền trang | `#f4f6f9` | nền của cả trang |
| Chữ chính | `#1b2230` | chữ thân bài, chữ nút Giỏ hàng |
| Xanh điện (màu chính) | `#1d4ed8` | logo, tiêu đề, chữ liên kết menu, nền nút Thêm vào giỏ |
| Xanh nhạt | `#e8eefc` | nền liên kết menu |
| Trắng | `#ffffff` | nền phần đầu trang, thẻ sản phẩm, khung lọc; chữ nút Thêm vào giỏ |
| Viền nhạt | `#d6dce5` | viền dưới phần đầu trang, viền thẻ, viền khung lọc |
| Cam | `#ffb020` | nền nút Giỏ hàng |
| Đỏ giá | `#b42318` | giá sản phẩm |
| Chữ phụ | `#5a6474` | mô tả ngắn của sản phẩm |
| Nền chân trang | `#1b2230` | nền chân trang |
| Chữ chân trang | `#dfe5ee` | chữ thường ở chân trang |

Tỷ lệ tương phản tính theo W3C (cách tính của Session 05 Lesson 02):

| Chữ | Nền | Tỷ lệ |
|---|---|---|
| Chữ chính `#1b2230` | Nền trang `#f4f6f9` | 14,72 : 1 |
| Xanh điện `#1d4ed8` | Xanh nhạt `#e8eefc` | 5,77 : 1 |
| Xanh điện `#1d4ed8` | Nền trang `#f4f6f9` | 6,19 : 1 |
| Trắng `#ffffff` | Xanh điện `#1d4ed8` | 6,70 : 1 |
| Chữ chính `#1b2230` | Cam `#ffb020` | 8,71 : 1 |
| Đỏ giá `#b42318` | Trắng `#ffffff` | 6,57 : 1 |
| Chữ phụ `#5a6474` | Trắng `#ffffff` | 5,98 : 1 |
| Chữ chân trang `#dfe5ee` | Nền chân trang `#1b2230` | 12,58 : 1 |

## 2. Phông (Google Fonts, có bộ ký tự tiếng Việt; mã nhúng đã có trong `index.html`)

| Họ phông | Độ đậm | Dùng cho | Danh sách phông dự phòng |
|---|---|---|---|
| Montserrat | 700 | logo, tiêu đề | `Montserrat, Arial, sans-serif` |
| Roboto | 400, 700 | mọi chữ còn lại | `Roboto, Arial, sans-serif` |

## 3. Khoảng cách và vùng chạm

- Thang khoảng cách 4, 8, 12, 16, 24, 32 (px). Khoảng cách giữa các phần tử trong một hàng hay một cột là **Gap** của khung Auto Layout, ghi bằng `gap` trên phần tử cha.
- **Vùng chạm** (vùng ngón tay bấm được) của mọi liên kết menu, nút Giỏ hàng, nút Thêm vào giỏ: **cao và rộng từ 44 px** ở mọi bề rộng. Chiều cao một liên kết dạng khối = đệm trên + dòng cao + đệm dưới; dòng cao của chữ 1rem là 1.6 x 16 = 25,6 px, nên đệm trên dưới 10 px cho 10 + 25,6 + 10 = 45,6 px.
- Ảnh sản phẩm gốc 480 x 360, tỷ lệ 4 : 3, không bao giờ rộng hơn hộp chứa.
- Trên mọi bề rộng từ 320 px đến 1400 px, trang không có thanh cuộn ngang, không phần tử nào vượt mép phải màn hình.

## 4. Khung điện thoại (quy tắc gốc, viết ngoài mọi khối @media)

Ô trống: giữ kiểu kế thừa hoặc kiểu của trình duyệt. Cột "Tên lớp" là tên lớp CSS đã đặt sẵn trong `index.html`. Phần "Bộ nhận diện" của tệp CSS (màu, phông, tiêu đề, thẻ sản phẩm, chân trang) đã có sẵn, giữ nguyên; bảng dưới chỉ ghi phần bố cục cần viết.

| Tên trong bản vẽ | Tên lớp hoặc bộ chọn | Xếp (Auto Layout) | Hộp | Chữ, màu |
|---|---|---|---|---|
| (mọi ảnh) | `img` | | bề rộng tối đa 100%, cao tự động (auto) | |
| Site Header | `.site-header` | **dọc**; Gap 12 | đệm 12px trên dưới, 16px trái phải; viền dưới 1px nét liền Viền nhạt | nền Trắng |
| Main Nav | `.main-nav ul` | **dọc**; Gap 4 | lề 0, đệm 0, bỏ dấu chấm đầu dòng | |
| (liên kết menu) | `.main-nav a` | khối (`display: block`) | đệm 10px trên dưới, 12px trái phải; bo góc 8px | 700, bỏ gạch chân, Xanh điện trên nền Xanh nhạt |
| Cart Link | `.cart-link` | khối | đệm 10px trên dưới, 16px trái phải; bo góc 8px | 700, căn giữa, bỏ gạch chân, Chữ chính trên nền Cam |
| (nội dung chính) | `main` | | đệm 16px | |
| Filter Panel | `.filter-panel` | **ẩn** (`display: none`) | đệm 16px; viền 1px nét liền Viền nhạt; bo góc 12px | nền Trắng |
| Product Grid | `.product-grid` | ngang; xuống dòng khi hết chỗ; Gap 16 | | |
| Product Card | `.product-card` | là phần tử con của Product Grid: kích thước cơ sở 100%, hệ số giãn 1, hệ số co 1 (một thẻ mỗi dòng) | đệm 12px; viền 1px nét liền Viền nhạt; bo góc 12px | nền Trắng |
| Add Link | `.add-link` | khối | đệm 10px trên dưới, 16px trái phải; bo góc 8px | 700, căn giữa, bỏ gạch chân, Trắng trên nền Xanh điện |

## 5. Khung máy tính bảng: thay đổi từ 768 px (khối `@media (min-width: 768px)`)

| Tên lớp hoặc bộ chọn | Thay đổi |
|---|---|
| `.site-header` | đệm 12px trên dưới, 32px trái phải (phần đầu trang vẫn xếp dọc) |
| `main` | đệm 24px trên dưới, 32px trái phải (lề rộng hơn) |
| `.product-card` | kích thước cơ sở 40% (hai thẻ mỗi dòng) |

Khung lọc vẫn ẩn.

## 6. Khung máy tính: thay đổi từ 1024 px (khối `@media (min-width: 1024px)`)

| Tên lớp hoặc bộ chọn | Thay đổi |
|---|---|
| `.site-header` | **ngang**; logo sát trái, giỏ hàng sát phải, menu ở giữa với hai khoảng trống bằng nhau; ba khối căn giữa theo chiều dọc |
| `.main-nav ul` | **ngang**; Gap 8 |
| `.page-layout` | ngang; hai con (khung lọc, mục sản phẩm) căn theo mép trên; Gap 32 |
| `.filter-panel` | **hiện** (`display: block`); là phần tử con của Page Layout: kích thước cơ sở 220px, hệ số giãn 0, hệ số co 0 |
| `.products` | là phần tử con của Page Layout: giãn lấp phần còn lại (`flex: 1`, như Session 09 Lesson 03) |
| `.product-card` | kích thước cơ sở 20% (bốn thẻ mỗi dòng) |

Ghi chú của người thiết kế:

- Kích thước cơ sở phần trăm tính theo bề rộng lưới. 40% cho hai thẻ mỗi dòng vì 2 x 40% cộng một khoảng cách 16 px vừa bề rộng lưới, còn 3 x 40% thì không vừa; hệ số giãn 1 chia nốt phần còn thừa nên hai thẻ rộng bằng nhau và lấp kín hàng. Cũng cách đó, 20% cho bốn thẻ mỗi dòng (5 x 20% đã bằng 100%, cộng thêm bốn khoảng cách thì không vừa).
- Khung lọc là biểu mẫu tĩnh (Session 03), chỉ hiện trên máy tính; trên điện thoại và máy tính bảng, khách xem sản phẩm trước.
- Phần đầu trang trên điện thoại cao khoảng 320 điểm ảnh (gần 40% màn hình) vì menu xếp dọc. Bản vẽ chấp nhận điều này: nút mở, đóng menu cần JavaScript, môn này không dùng.
