# S12-B01 [Dễ] Đo trang cũ, thêm thẻ viewport, dọn bố cục cũ cho Góc Phím Chuột

- Mức độ: Dễ (EASY) · Thời gian dự kiến: 15 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: thẻ viewport; ảnh `max-width: 100%; height: auto;` (Session 11 Lesson 01)

Tệp phát: `S12_B01.zip`, giải nén rồi mở thư mục `S12_B01/bai_01` (link tải gắn trên LMS)

## 1. Bối cảnh

Góc Phím Chuột là quầy phụ kiện máy tính của hai sinh viên năm cuối ở tầng trệt ký túc xá khu B. Trang chủ của quầy được một bạn làm từ năm trước, chỉ thử trên máy tính. Nay phần lớn khách xem bằng điện thoại và kêu phải kéo ngang, chữ menu nhỏ, bấm nút hay trượt. Việc của bạn ở bài này: đo bằng số vì sao trang hỏng trên điện thoại, rồi dọn chỗ để viết lại bố cục. Cửa hàng, sản phẩm, giá đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang cũ, đủ nội dung và tên lớp, **chưa có thẻ viewport**.
- `starter/css/style.css`: gồm phần **Bộ nhận diện** (giữ) và phần **Bố cục cũ** chỉ đúng trên máy tính.
- `starter/images/`: 8 ảnh sản phẩm (480 x 360).
- `starter/ket_qua_kiem.md`: phiếu ghi số đo.
- `ban_giao_thiet_ke/thiet_ke.md`: bản bàn giao ba khung (điện thoại, máy tính bảng, máy tính). Chỉ đọc.
- `kiem_tra.py`: script tự kiểm (cần thư mục `cong_cu` nằm cạnh `bai_01`).
- `mau/chang_1_390.png`: ảnh mẫu kết quả.

## 3. Việc cần làm

1. Mở `starter/index.html` bằng trình duyệt, F12, bật chế độ thiết bị, gõ bề rộng 390. Thẻ Console, gõ `innerWidth` rồi Enter: ghi số vào phiếu `starter/ket_qua_kiem.md`. Trang cũ thiếu thẻ viewport nên trình duyệt dựng trang ở bề rộng mặc định rồi thu nhỏ.
2. Thêm thẻ viewport vào `head` của `index.html`, ngay sau dòng khai báo bảng mã, đúng dòng chuẩn của môn. Tải lại trang ở 390 px, gõ `document.documentElement.scrollWidth`: trang giờ rộng hơn màn hình. Chọn vài khối trong thẻ Elements để xem khối nào thò ra mép phải; rê chuột lên một liên kết menu và một nút "Thêm vào giỏ", đọc chiều cao. Ghi cả vào phiếu.
3. Trong `css/style.css`, giữ nguyên phần **Bộ nhận diện**; xóa toàn bộ phần **Bố cục cũ** (từ dòng chú thích "Bố cục cũ" tới hết tệp).
4. Viết vào cuối tệp một dòng chú thích mở phần mới (ví dụ `/* ===== Bố cục ưu tiên điện thoại trước ===== */`) và quy tắc ảnh: `img` có bề rộng tối đa 100%, chiều cao tự tính (mục 4 của `thiet_ke.md`).
5. Tải lại trang ở 390 px, gõ lại `innerWidth` và `document.documentElement.scrollWidth`, ghi vào dòng cuối của phiếu.

## 4. Kết quả mong đợi

Số đo trên tệp khởi đầu và lời giải mẫu (trình duyệt nhân Chromium bản 157, chế độ thiết bị, 390 px):

| Lúc đo (390 px) | `innerWidth` | Trang rộng (`scrollWidth`) | Ghi chú |
|---|---|---|---|
| Trang cũ, chưa có thẻ viewport | 980 | 980 px | Trang dựng ở 980 px rồi thu nhỏ còn 0,4 lần: chữ 14 px của menu hiện còn khoảng 5,6 px; không thấy cuộn ngang nhưng không đọc được |
| Đã thêm thẻ viewport, còn Bố cục cũ | 512 | 512 px | Khung lọc 240 px và thẻ 200 px không co làm nhiều phần tử vượt mép phải 390 px. Nút "Thêm vào giỏ" cao 25 px, liên kết menu là chữ 14 px nội tuyến bị bẻ hai dòng |
| Sau khi làm xong bài | 390 | 390 px | Mọi thứ xếp dọc một cột như trang chưa có bố cục; không phần tử nào vượt mép phải |

`python kiem_tra.py 1` báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mẫu, 390 px](mau/chang_1_390.png)

## 5. Tự kiểm trước khi nộp

1. Chạy `python kiem_tra.py 1`. Script đọc `starter/index.html` và `starter/css/style.css`.
2. Trình kiểm W3C cho `index.html` (`https://validator.w3.org/nu/`, "file upload") và trình kiểm CSS cho `css/style.css` (`https://jigsaw.w3.org/css-validator/`, "by file upload"): không lỗi.
3. Chế độ thiết bị 390 px: không phải cuộn ngang.

Cách mở Terminal để chạy script:

1. VS Code: File > Open Folder, chọn thư mục `bai_01`.
2. Chọn Terminal > New Terminal.
3. Gõ lệnh rồi Enter. Windows báo không có `python` thì thử `py kiem_tra.py 1`; macOS thử `python3 kiem_tra.py 1`.

Lỗi thường gặp:

- Quên thẻ viewport: mọi truy vấn phương tiện viết sau này không chạy trên điện thoại thật và trong chế độ thiết bị. Script báo ở mục "đúng một thẻ viewport".
- Giữ phần Bố cục cũ rồi viết thêm phía dưới: quy tắc cũ như `.product-card { flex: 0 0 200px; }` vẫn nằm trong tệp. Script liệt kê từng khai báo còn sót.
- Viết `img { width: 100%; }`: ảnh nhỏ hơn hộp bị kéo to cho đủ hộp, và thiếu `height: auto` thì ảnh méo.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S12_B01` (ví dụ `CNTT1_IT104_S12_B01`). Ở gốc kho có thư mục `starter` gồm `index.html`, `css/style.css`, `images/`, `ket_qua_kiem.md`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
