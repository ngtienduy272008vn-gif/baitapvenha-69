# Bản bàn giao thiết kế: trang chủ cửa hàng Ô Mưa Phùn

Bản này đóng vai tệp bàn giao của người thiết kế (như phần bàn giao thiết kế đã học ở môn IT-103): bảng màu, phông, cỡ chữ, khoảng cách và cách xếp từng vùng của trang. Người dựng trang làm đúng các con số trong bảng, không tự đổi. Cửa hàng, sản phẩm, giá, địa chỉ là hư cấu.

Trong bản vẽ, mỗi vùng xếp hàng là một khung Auto Layout. Cột "Xếp" của mục 4 ghi cách xếp đó bằng chữ; người dựng trang đổi sang Flexbox (Session 09 Lesson 01 mục 2.3 có bảng đối chiếu).

## 1. Bảng màu

| Tên màu | Mã thập lục phân | Dùng cho |
|---|---|---|
| Nền trang | `#f4f7fa` | nền của cả trang |
| Chữ chính | `#1c2a36` | chữ thân bài, chữ nút Giỏ hàng |
| Xanh mưa (màu chính) | `#1f5f8b` | logo, liên kết menu, tiêu đề trang, tiêu đề mục, tên sản phẩm |
| Trắng | `#ffffff` | nền phần đầu trang, nền thẻ sản phẩm, tiêu đề cột chân trang |
| Viền nhạt | `#d3dde6` | viền dưới phần đầu trang, viền thẻ sản phẩm |
| Vàng áo mưa | `#ffd23f` | nền nút Giỏ hàng, liên kết ở chân trang |
| Đỏ gạch | `#b23a12` | giá sản phẩm |
| Chữ phụ | `#566573` | mô tả ngắn của sản phẩm |
| Nền chân trang | `#16354f` | nền chân trang |
| Chữ chân trang | `#dbe7f0` | chữ thường ở chân trang |

Tỷ lệ tương phản tính theo W3C (cách tính của Session 05 Lesson 02):

| Chữ | Nền | Tỷ lệ |
|---|---|---|
| Chữ chính `#1c2a36` | Nền trang `#f4f7fa` | 13,62 : 1 |
| Xanh mưa `#1f5f8b` | Trắng `#ffffff` | 6,84 : 1 |
| Xanh mưa `#1f5f8b` | Nền trang `#f4f7fa` | 6,37 : 1 |
| Chữ chính `#1c2a36` | Vàng áo mưa `#ffd23f` | 10,14 : 1 |
| Đỏ gạch `#b23a12` | Trắng `#ffffff` | 5,99 : 1 |
| Chữ phụ `#566573` | Trắng `#ffffff` | 5,99 : 1 |
| Chữ chân trang `#dbe7f0` | Nền chân trang `#16354f` | 10,08 : 1 |
| Trắng `#ffffff` | Nền chân trang `#16354f` | 12,68 : 1 |
| Vàng áo mưa `#ffd23f` | Nền chân trang `#16354f` | 8,78 : 1 |

## 2. Phông (Google Fonts, đều có bộ ký tự tiếng Việt)

| Họ phông | Độ đậm cần nhúng | Dùng cho | Danh sách phông dự phòng |
|---|---|---|---|
| Quicksand | 700 | logo, tiêu đề trang, tiêu đề mục, tên sản phẩm, tiêu đề cột chân trang | `Quicksand, Arial, sans-serif` |
| Mulish | 400, 700 | mọi chữ còn lại | `Mulish, Arial, sans-serif` |

Chỉ nhúng đúng ba kiểu chữ trên. Cỡ chữ ghi bằng `rem` (quy ước của môn từ Session 07; số px trong ngoặc là để đối chiếu với bản vẽ, 1rem = 16px).

## 3. Khoảng cách

Bản vẽ dùng thang khoảng cách 4, 8, 12, 16, 24, 32, 40 (px). Khoảng cách giữa các phần tử trong một hàng là **Gap** của khung Auto Layout, ghi bằng `gap` trên phần tử cha, không bằng lề của từng phần tử. Đệm (padding) và lề (margin) ghi bằng px như bảng.

## 4. Các vùng và thành phần

Ô trống: giữ kiểu kế thừa hoặc kiểu của trình duyệt. Cột "Tên lớp" là tên lớp CSS đã đặt sẵn trong `index.html`.

| Tên trong bản vẽ | Tên lớp hoặc bộ chọn | Xếp (Auto Layout) | Hộp | Chữ | Màu chữ | Nền |
|---|---|---|---|---|---|---|
| (mọi phần tử) | `*` | | cách tính kích thước `border-box` | | | |
| (thân trang) | `body` | | lề 0 | Mulish 1rem (16px), dòng cao 1.6 | Chữ chính | Nền trang |
| (tiêu đề) | `h1, h2, h3` | | | Quicksand | Xanh mưa | |
| Site Header | `.site-header` | ngang; xuống dòng khi hết chỗ; logo sát trái, nhóm tìm kiếm và giỏ hàng sát phải, menu ở giữa với hai khoảng trống bằng nhau; cả ba khối căn giữa theo chiều dọc; Gap 16 | đệm 16px trên dưới, 24px trái phải; viền dưới 1px nét liền Viền nhạt | | | Trắng |
| Logo | `.logo` | | | Quicksand 1.5rem (24px), 700, bỏ gạch chân | Xanh mưa | |
| Main Nav | `.main-nav ul` | ngang; Gap 16 | lề 0, đệm 0, bỏ dấu chấm đầu dòng | | | |
| (liên kết menu) | `.main-nav a` | | | 700, bỏ gạch chân | Xanh mưa | |
| Shop Tools | `.shop-tools` | ngang; xuống dòng khi hết chỗ; căn giữa theo chiều dọc; Gap 16 | | | | |
| Search Form | `.search-form` | ngang; căn giữa theo chiều dọc; Gap 8 | | | | |
| Cart Link | `.cart-link` | | đệm 8px trên dưới, 16px trái phải; bo góc 20px | 700, bỏ gạch chân | Chữ chính | Vàng áo mưa |
| (nội dung chính) | `main` | | đệm 32px trên dưới, 24px trái phải | | | |
| Product Grid | `.product-grid` | ngang; xuống dòng khi hết chỗ; Gap 24 | | | | |
| Product Card | `.product-card` | là phần tử con của Product Grid: kích thước cơ sở 240px, hệ số giãn 1, hệ số co 1 | đệm 16px; viền 1px nét liền Viền nhạt; bo góc 12px | | | Trắng |
| (ảnh sản phẩm) | `.product-card img` | | rộng 100%, cao tự động (auto) | | | |
| Product Name | `.product-name` | | lề 12px trên, 0 phải, 4px dưới, 0 trái | 1.125rem (18px) | (Xanh mưa, theo tiêu đề) | |
| Product Desc | `.product-desc` | | lề 0 | 0.9375rem (15px) | Chữ phụ | |
| Product Price | `.product-price` | | lề 8px trên, 0 ba phía còn lại | 1.125rem (18px), 700 | Đỏ gạch | |
| Site Footer | `.site-footer` | | đệm 40px trên, 24px trái phải, 24px dưới | | Chữ chân trang | Nền chân trang |
| Footer Columns | `.footer-columns` | ngang; xuống dòng khi hết chỗ; Gap 24 | | | | |
| Footer Col | `.footer-col` | là phần tử con của Footer Columns: kích thước cơ sở 150px, hệ số giãn 1, hệ số co 1 | | | | |
| (tiêu đề cột) | `.footer-col h2` | | lề 0 trên, 0 trái phải, 8px dưới | 1.125rem (18px) | Trắng | |
| (danh sách cột) | `.footer-col ul` | | lề 0, đệm 0, bỏ dấu chấm đầu dòng | | | |
| (liên kết cột) | `.footer-col a` | | | | Vàng áo mưa | |
| Copyright | `.copyright` | | lề 24px trên, 0 ba phía còn lại | 0.875rem (14px), căn giữa | | |

Ghi chú của người thiết kế:

- Thẻ sản phẩm co giãn theo bề rộng màn hình: các thẻ trên cùng một dòng chia đều chỗ, hết chỗ thì xuống dòng. Bản vẽ không ghi "mấy thẻ một dòng" vì con số đó do bề rộng màn hình quyết định.
- Bốn cột chân trang cũng co giãn như vậy: rộng thì bốn cột một hàng, hẹp thì xuống dòng.
- Ảnh sản phẩm gốc 480 x 360 điểm ảnh, tỷ lệ 4 : 3, hiện vừa bề rộng thẻ và giữ đúng tỷ lệ.
- Trên mọi bề rộng từ 390 px trở lên, trang không có thanh cuộn ngang.

## 5. Phần Nâng cao (chỉ dùng ở bài S10-B07)

| Tên trong bản vẽ | Tên lớp hoặc bộ chọn | Xếp (Auto Layout) | Hộp | Chữ | Màu chữ | Nền |
|---|---|---|---|---|---|---|
| Product Meta | `.product-meta` | ngang; xuống dòng khi hết chỗ; giá sát trái, nhãn tình trạng sát phải; căn giữa theo chiều dọc; Gap 8 | lề 8px trên, 0 ba phía còn lại | | | |
| (giá trong Product Meta) | `.product-meta .product-price` | | lề 0 | | | |
| Stock | `.stock` | | lề 0; đệm 2px trên dưới, 8px trái phải; bo góc 8px | 0.8125rem (13px), 700 | Xanh lá đậm `#1d5b3a` | Xanh lá nhạt `#e3f2e9` |
| Footer Bottom | `.footer-bottom` | ngang; xuống dòng khi hết chỗ; dòng bản quyền sát trái, liên kết "Về đầu trang" sát phải; căn giữa theo chiều dọc; Gap 8 | lề 24px trên; đệm 16px trên; viền trên 1px nét liền `#2f5677` | | | |
| (bản quyền trong Footer Bottom) | `.footer-bottom .copyright` | | lề 0 | | | |
| Back To Top | `.back-to-top` | | | 700 | Vàng áo mưa | |

Tương phản đã tính: Xanh lá đậm `#1d5b3a` trên Xanh lá nhạt `#e3f2e9` 6,95 : 1.
