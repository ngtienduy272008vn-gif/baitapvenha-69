# S10-B03 [Trung bình] Thanh điều hướng một hàng bằng Flexbox cho Ô Mưa Phùn

- Mức độ: Trung bình (MEDIUM) · Thời gian dự kiến: 30 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: `display: flex` trên phần tử cha; `flex-wrap`, `gap`; `justify-content: space-between`, `align-items: center`; bỏ đệm và dấu chấm của `ul` (Session 09 Lesson 01, 02, 03); biểu mẫu: `form`, `label`, `input`, `required`, phương thức GET (Session 03)

Tệp phát: `S10_B03.zip`, giải nén rồi mở thư mục `S10_B03/bai_03` (link tải gắn trên LMS)

## 1. Bối cảnh

Ô Mưa Phùn là cửa hàng trực tuyến nhỏ bán ô, áo mưa và đồ đi mưa cho sinh viên ở ký túc xá. Trang chủ đã có phông và màu, nhưng phần đầu trang vẫn xếp dọc: logo, menu có dấu chấm, ô tìm kiếm, nút Giỏ hàng chồng lên nhau. Chủ cửa hàng muốn phần đầu trang trên máy tính gọn một hàng. Cửa hàng và mọi tên trong bài là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đủ nội dung và tên lớp, đã nhúng phông và nối `css/style.css`; riêng **biểu mẫu tìm kiếm chưa có**, chỗ đặt được đánh dấu bằng chú thích trong `div.shop-tools`.
- `starter/css/style.css`: đã có phần bộ nhận diện (`*`, `body`, tiêu đề). Giữ nguyên, viết tiếp ở cuối tệp.
- `starter/images/`: 8 ảnh sản phẩm.
- `ban_giao_thiet_ke/thiet_ke.md`: bản bàn giao của người thiết kế. Chỉ đọc.
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_03`).
- `mau/chang_2_390.png`: ảnh mẫu kết quả.

## 3. Việc cần làm

Mục tiêu: trên máy tính, logo sát trái, nhóm tìm kiếm và giỏ hàng sát phải, menu ở giữa với hai khoảng trống bằng nhau, ba khối thẳng hàng giữa theo chiều dọc. Màn hình hẹp thì các khối xuống dòng, không tràn ra ngoài.

Bảng đổi chữ trong bản vẽ sang khai báo trên hộp cha:

| Bản vẽ ghi | Khai báo trên hộp cha |
|---|---|
| ngang | `display: flex` (hướng mặc định là hàng ngang) |
| xuống dòng khi hết chỗ | `flex-wrap: wrap` |
| sát trái, sát phải, khoảng trống giữa bằng nhau | `justify-content: space-between` |
| căn giữa theo chiều dọc | `align-items: center` |
| Gap 16 | `gap: 16px` |

1. Mở trang, F12, thẻ Elements: tìm xem ba khối logo, menu, nhóm bên phải là **con trực tiếp** của thẻ nào. Viết quy tắc `.site-header` theo dòng Site Header của `thiet_ke.md` (đặt hộp linh hoạt cho đúng thẻ cha đó).
2. Viết quy tắc `.logo` theo dòng Logo.
3. Viết quy tắc `.main-nav ul` và `.main-nav a` theo dòng Main Nav và dòng liên kết menu. Danh sách menu là một hộp linh hoạt riêng.
4. Tự viết biểu mẫu tìm kiếm trong `index.html`, tại chỗ có chú thích (viết xong thì xóa chú thích):
   - thẻ `form` mang lớp `search-form`, gửi tới `/tim-kiem` bằng phương thức GET;
   - nhãn chữ "Tìm" gắn với ô nhập qua `for` và `id` (`tu-khoa`);
   - ô nhập một dòng: tên gửi đi `tu_khoa`, gợi ý "Ô gấp, áo mưa", **bắt buộc nhập**;
   - nút gửi chữ "Tìm".

   Thử: để trống rồi bấm Tìm (trình duyệt phải nhắc); gõ "ô" rồi bấm Tìm và nhìn thanh địa chỉ. Trang kết quả chưa có nên trình duyệt báo không tìm thấy tệp là bình thường. Viết một chú thích HTML ngay trên `form` trả lời: vì sao tìm kiếm dùng GET mà không dùng POST?
5. Viết quy tắc `.shop-tools` và `.search-form` theo dòng Shop Tools và Search Form. Mỗi vùng là một hộp linh hoạt riêng.
6. Viết quy tắc `.cart-link` theo dòng Cart Link. Không đặt `position` hay `float` cho khối nào của phần đầu trang.

## 4. Kết quả mong đợi

- Ở 1280 px phần đầu trang một hàng: logo sát trái, nhóm tìm kiếm và giỏ hàng sát phải, menu ở giữa.
- Ở 390 px các khối xuống dòng: logo một dòng, menu một dòng, nhóm tìm kiếm và giỏ hàng tự chia hai dòng; không khối nào tràn ra ngoài màn hình.
- Ô tìm kiếm để trống thì không gửi được; gõ "ô" rồi gửi thì địa chỉ có `?tu_khoa=`.
- `python kiem_tra.py 2` báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mẫu, 390 px](mau/chang_2_390.png)

## 5. Tự kiểm trước khi nộp

1. Chạy `python kiem_tra.py 2`.
2. Trình kiểm W3C cho `index.html` (`https://validator.w3.org/nu/`, "file upload") và trình kiểm CSS cho `css/style.css` (`https://jigsaw.w3.org/css-validator/`, "by file upload"): không lỗi.
3. Mở trang ở 1280 px, chọn `header` trong thẻ Elements, ngăn Computed: `display` là `flex`, `justify-content` là `space-between`, `align-items` là `center`. Rê chuột lên logo, menu, nhóm bên phải để xem khung từng khối. Chế độ thiết bị 390 px: không phải cuộn ngang.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_03`.
2. Chọn Terminal > New Terminal.
3. Gõ lệnh rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py 2`; macOS thử `python3 kiem_tra.py 2`.

Lỗi thường gặp:

- Đặt `display: flex` cho `.main-nav li` hay cho `.main-nav` (thẻ `nav`) thay cho `.main-nav ul`: bốn liên kết vẫn xếp dọc. Script báo "là CON của .main-nav ul" hoặc "là tổ tiên của .main-nav ul".
- Quên `flex-wrap: wrap` ở `.site-header`: ở 390 px ba khối chen một hàng, logo bị ép thành ba dòng chữ, trang phải cuộn ngang.
- Dùng `justify-content: space-around`: trông gần đúng, nhưng logo không còn sát mép trái, nhóm bên phải không sát mép phải.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S10_B03` (ví dụ `CNTT1_IT104_S10_B03`). Ở gốc kho có thư mục `starter` gồm `index.html`, `css/style.css`, `images/`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
