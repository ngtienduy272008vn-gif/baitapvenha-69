# S06-B01 [Dễ] Khởi tạo dự án và khung trang ngữ nghĩa cho Tiệm In Mực Tím

- Mức độ: Dễ (EASY) · Thời gian dự kiến: 30 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: thư mục dự án, tên tệp (Session 02 Lesson 02; Session 06 Lesson 01); thẻ `link` nối CSS (Session 06 Lesson 01); `header`, `nav`, `main`, `section`, `footer` (Session 04 Lesson 03); `blockquote`, `img`, thuộc tính `class` (Session 02 Lesson 03, 04)

Tệp phát: `S06_B01.zip`, giải nén rồi mở thư mục `S06_B01/bai_01` (link tải gắn trên LMS)

## 1. Bối cảnh

Tiệm In Mực Tím là một tiệm in nhỏ ở cổng sau của trường. Mùa nộp đồ án, sinh viên xếp hàng tới tối. Chị chủ tiệm muốn một trang giới thiệu để sinh viên gửi tệp trước khi tới. Bạn học thiết kế đã bàn giao bản thiết kế; việc của bạn là dựng khung trang. Tiệm, nhân vật, câu chữ đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: bộ khung trang có sẵn phần đầu (`head`) đầy đủ và tên tab; phần thân còn trống, có dòng chú thích việc cần làm.
- `ban_giao_thiet_ke/noi_dung.txt`: toàn bộ chữ của trang.
- `ban_giao_thiet_ke/thiet_ke.md`: bản thiết kế, cột "Tên lớp (layer)" ở mục 3 dùng để đặt tên lớp.
- `ban_giao_thiet_ke/quay-in.png`: ảnh quầy in (gốc 640 x 400).
- `kiem_tra.py`: script tự kiểm.

## 3. Việc cần làm

1. Trong `starter`, tạo thư mục `css` chứa tệp `style.css`, và thư mục `images` chứa ảnh `quay-in.png` (chép từ `ban_giao_thiet_ke`). Viết quy tắc đầu tiên vào `css/style.css`: `body` có nền `#faf7fc`.
2. Trong `head`, thay dòng chú thích bằng thẻ `link` nối `css/style.css`. Tải lại trang: nền chuyển tím rất nhạt là đã nối đúng.
3. Đưa chữ trong `noi_dung.txt` vào thân trang, không đổi câu chữ, theo sơ đồ dưới (sơ đồ nói vai trò, bạn tự chọn thẻ):

   ```text
   body
     phần đầu trang: tên tiệm (đoạn văn), rồi thanh điều hướng (3 liên kết, danh sách không thứ tự)
     nội dung chính
       khối tiêu đề lớn (section): tiêu đề của trang, câu dẫn, rồi một đoạn văn chứa hai nút
       mục "Dịch vụ" (id dich-vu): tiêu đề, ảnh, bốn dịch vụ không thứ tự
       mục "Khách nói gì" (id nhan-xet): tiêu đề, câu trích (thẻ trích dẫn chứa một đoạn văn), rồi dòng tác giả
       mục "Liên hệ" (id lien-he): tiêu đề, đoạn địa chỉ, rồi một đoạn văn chứa hai nút
     chân trang: một câu
   ```

   Ba liên kết điều hướng nhảy tới ba mục: Dịch vụ `#dich-vu`, Khách nói gì `#nhan-xet`, Liên hệ `#lien-he`. Ảnh có chữ thay thế như `noi_dung.txt`, `width="320"` và `height="200"`. Dòng tác giả đặt ngay sau thẻ trích dẫn, **bên ngoài** nó.
4. Đặt tên lớp từ cột "Tên lớp (layer)" của `thiet_ke.md`: viết thường, tiếng Anh, khoảng trắng và dấu `/` thành một gạch ngang. Ví dụ:

   | Tên lớp trong bản thiết kế | Tên lớp CSS | Đặt cho |
   |---|---|---|
   | Hero / Title | `hero-title` | tiêu đề lớn |
   | Btn / Primary | `btn-primary` | nút chính |
   | Quote Card | ? | ? |

   Bạn tự điền các tên còn lại (Site Name, Hero, Hero / Subtitle, Btn, Btn / Secondary, Quote Card, Quote Author). Không đặt tên theo hình thức (`red-text`, `big`) và không dùng tiếng Việt không dấu (`nut-chinh`).
5. Mỗi nút là một liên kết `a` mang **hai lớp**: lớp gốc và lớp biến thể, ví dụ `class="btn btn-primary"`. Địa chỉ của nút ghi trong `noi_dung.txt`.

Lưu ý: bài này chưa viết CSS nào ngoài nền của `body`; không dùng CSS nội tuyến, thẻ `style`, JavaScript.

## 4. Kết quả mong đợi

Cây thư mục:

```text
starter/
  index.html
  css/
    style.css
  images/
    quay-in.png
```

Trang có nền tím rất nhạt, mọi chữ còn ở kiểu mặc định: liên kết xanh gạch chân, câu trích thụt hai bên. Tab ghi "Tiệm In Mực Tím - In tài liệu cho sinh viên". Script báo mọi mục đạt.

Ở điện thoại (390 px):

![Kết quả mong đợi, 390 px](mau/ket_qua_390.png)

## 5. Tự kiểm trước khi nộp

Cách chạy script: (1) VS Code, File > Open Folder, chọn thư mục `bai_01`; (2) Terminal > New Terminal; (3) gõ lệnh dưới rồi Enter. Windows báo không có `python` thì thử `py`, macOS thử `python3`.

```text
python kiem_tra.py 2
```

- Script báo mọi mục đạt.
- Mở trang, F12, thẻ Elements, chọn một nút: dòng `class` ghi đủ hai lớp.

Lỗi thường gặp:

- Đặt tên `CSS/Style.css` hoặc `images/Quay In.png`: lên mạng sẽ mất kiểu, mất ảnh vì máy chủ phân biệt hoa thường.
- Thẻ `link` thiếu `rel="stylesheet"` hoặc ghi `href="style.css"` (thiếu `css/`): nền không đổi màu.
- Nút chỉ có `class="btn-primary"`; đặt câu trích bằng `p`; đưa dòng tác giả vào trong `blockquote`.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S06_B01` (ví dụ `CNTT1_IT104_S06_B01`). Gốc kho là các tệp trong `starter`: `index.html`, `css/style.css`, `images/quay-in.png`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
