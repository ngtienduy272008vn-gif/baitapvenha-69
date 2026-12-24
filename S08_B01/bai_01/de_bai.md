# S08-B01 [Dễ] Nối CSS, nhúng phông và gắn lớp cho trang Đèn Đom Đóm

- Mức độ: Dễ (EASY) · Thời gian dự kiến: 15 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: thẻ `link` nối CSS và nhúng Google Fonts (Session 05 Lesson 01, 04); thuộc tính `class`, tên lớp theo vai trò

Tệp phát: `S08_B01.zip`, giải nén rồi mở thư mục `S08_B01/bai_01` (link tải gắn trên LMS)

## 1. Bối cảnh

Đèn Đom Đóm là một tiệm nhỏ đối diện cổng ký túc xá, bán đèn bàn học cho sinh viên. Mùa ôn thi, tiệm giảm 30% hai mẫu đèn bán chạy và muốn một trang giới thiệu sản phẩm để sinh viên xem trên điện thoại. Một bạn học thiết kế đã bàn giao bản thiết kế. Việc đầu tiên của bạn: nối tệp CSS, nhúng phông, gắn đúng tên lớp. Tiệm, sản phẩm, câu chữ đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đủ nội dung và khung ngữ nghĩa (phần đầu trang, phần giới thiệu, mục Sản phẩm với ba `article`, mục Vì sao chọn, Liên hệ, chân trang); chưa có lớp, chưa nối CSS; trong `head` có một dòng chú thích việc cần làm.
- `starter/images/`: ba ảnh đèn (gốc 560 x 350).
- `ban_giao_thiet_ke/thiet_ke.md`: bản thiết kế (bảng màu, phông, cột "Tên lớp (layer)" ở mục 4).
- `kiem_tra.py`: script tự kiểm.

## 3. Việc cần làm

1. Trong `starter`, tạo thư mục `css`, trong đó tạo tệp `style.css`. Viết quy tắc đầu tiên: `body` có nền `#faf6ee`.
2. Trong `head` của `index.html`, thay dòng chú thích bằng: ba thẻ `link` của Google Fonts (Noto Sans độ đậm 400, 700; Quicksand độ đậm 700; hai thẻ kết nối trước, một thẻ nhúng), rồi thẻ `link` nối `css/style.css`. Thẻ nhúng phông đứng trước.
3. Gắn lớp cho các phần tử theo cột "Tên lớp (layer)" của `thiet_ke.md`: viết thường, tiếng Anh, khoảng trắng và dấu `/` thành một gạch ngang ("Intro / Title" thành `intro-title`, "Product Description" thành `product-desc`).
4. Mỗi thẻ `article` là một thẻ sản phẩm; mỗi dòng giá gốc mang `price-old`, mỗi dòng giá bán mang `price`. Chưa thêm nhãn giảm giá (không thuộc bài này).

## 4. Kết quả mong đợi

Tải lại trang: nền chuyển màu kem là tệp CSS đã nối; mọi chữ còn ở kiểu mặc định. Script báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mong đợi, 390 px](mau/ket_qua_390.png)

## 5. Tự kiểm trước khi nộp

Cách chạy script: (1) VS Code, File > Open Folder, chọn thư mục `bai_01`; (2) Terminal > New Terminal; (3) gõ lệnh dưới rồi Enter. Windows báo không có `python` thì thử `py`, macOS thử `python3`.

```text
python kiem_tra.py 1
```

- Script báo mọi mục đạt.

Lỗi thường gặp:

- `href="style.css"` (thiếu thư mục `css/`): nền không đổi, thẻ Network báo không tìm thấy tệp.
- Nhúng Noto Sans chỉ độ đậm 400: chữ 700 của tên tiệm, giá bán là độ đậm do trình duyệt tự làm.
- Đặt lớp tiếng Việt không dấu (`tieu-de`, `the-san-pham`): sai quy ước của môn.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S08_B01` (ví dụ `CNTT1_IT104_S08_B01`). Gốc kho là các tệp trong `starter`: `index.html`, `css/style.css`, `images/`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
