# S06-B02 [Dễ] Áp bảng màu và phông Google Fonts cho Tiệm In Mực Tím

- Mức độ: Dễ (EASY) · Thời gian dự kiến: 20 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: `color`, `background-color`, `font-*`, `line-height`, `text-decoration`; Google Fonts, danh sách phông dự phòng (Session 06 Lesson 02, 04)

Tệp phát: `S06_B02.zip`, giải nén rồi mở thư mục `S06_B02/bai_02` (link tải gắn trên LMS)

## 1. Bối cảnh

Tiệm In Mực Tím (tiệm in nhỏ ở cổng sau trường) đã có trang với đủ nội dung, nhưng chữ còn ở kiểu mặc định của trình duyệt. Người thiết kế đã bàn giao bảng màu và hai phông. Việc của bạn là áp đúng các con số đó, không lệch số nào. Tiệm, nhân vật, câu chữ đều là hư cấu.

## 2. Bạn nhận được

- `starter/`: dự án đã có `index.html` đủ nội dung trong khung ngữ nghĩa, các thành phần đã mang lớp (`site-name`, `hero`, `btn btn-primary`...), `images/quay-in.png`, và `css/style.css` đã nối, mới có một quy tắc `body` đặt nền `#faf7fc`.
- `ban_giao_thiet_ke/thiet_ke.md`: bản thiết kế (mục 1 bảng màu, mục 2 phông, mục 3 các thành phần). `noi_dung.txt`: chữ của trang.
- `kiem_tra.py`: script tự kiểm.

## 3. Việc cần làm

1. Trên Google Fonts, chọn Montserrat độ đậm 700 và Source Sans 3 độ đậm 400, 700 (mục 2 của `thiet_ke.md`). Chép ba thẻ `link` (hai thẻ kết nối trước, một thẻ nhúng) vào `head`, **trước** thẻ `link` nối `style.css`.
2. Viết các quy tắc theo mục 3 của `thiet_ke.md` cho thân trang, tên tiệm, liên kết điều hướng, tiêu đề mục, chân trang. Bộ chọn: `body`, `.site-name`, `nav a`, `h2`, `footer`.
3. Danh sách phông dự phòng chép đúng cột cuối của mục 2.
4. Màu ghi mã HEX viết thường; một khai báo một dòng, có dấu chấm phẩy; thụt lề 2 khoảng trắng.

Lưu ý: chỉ dùng chữ và màu. Không dùng `margin`, `width`, `display`, đơn vị `em`/`rem`/`%`, `!important`, bộ chọn theo `id`, CSS nội tuyến, thẻ `style`.

## 4. Kết quả mong đợi

Tên tiệm, liên kết điều hướng, tiêu đề mục chuyển màu tím mực; chữ thân bài đổi phông. Mục Rendered Fonts (ngăn Computed) của tên tiệm ghi Montserrat kèm "Network resource". Tên phông có thể kèm chữ "Thin" hoặc "ExtraLight": đó là tên mặt đầu tiên của tệp phông, không phải độ đậm đang dùng. Script báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mong đợi, 390 px](mau/ket_qua_390.png)

## 5. Tự kiểm trước khi nộp

Cách chạy script: (1) VS Code, File > Open Folder, chọn thư mục `bai_02`; (2) Terminal > New Terminal; (3) gõ lệnh dưới rồi Enter. Windows báo không có `python` thì thử `py`, macOS thử `python3`.

```text
python kiem_tra.py 3
```

- Script báo mọi mục đạt.
- Mở trang, chọn tên tiệm, ngăn Computed, mục Rendered Fonts: Montserrat, Network resource.

Lỗi thường gặp:

- `font-family: Source Sans 3, Arial, sans-serif;` không có ngoặc: cả khai báo bị bỏ. Viết `'Source Sans 3'`.
- Chỉ nhúng Source Sans 3 độ đậm 400: chữ 700 là độ đậm do trình duyệt tự làm, nét khác bản thiết kế.
- Đặt thẻ nhúng phông sau thẻ nối `style.css`; danh sách phông thiếu phông dự phòng.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S06_B02` (ví dụ `CNTT1_IT104_S06_B02`). Gốc kho là các tệp trong `starter`: `index.html`, `css/style.css`, `images/quay-in.png`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
