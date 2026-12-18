# S04-B03 [Trung bình] Biểu mẫu đặt mua: các ô chữ của Ba Lô Mây Trắng

- Mức độ: Trung bình (MEDIUM) · Thời gian dự kiến: 20 phút · Mức AI: AI-0 (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi)
- Kiến thức: Session 03 Lesson 01, 02 (`form`, `action`, `method`, `label for`, `name`, kiểu ô)

Tệp phát: `S04_B03.zip`, giải nén rồi mở thư mục `S04_B03/bai_03` (link tải gắn trên LMS)

## 1. Bối cảnh

Cửa hàng Ba Lô Mây Trắng muốn khách tạo tài khoản và đặt ba lô trong một lần gửi. Trang đã có khung bằng thẻ ngữ nghĩa. Bài này thêm biểu mẫu với sáu ô chữ đầu tiên. Họ tên, mật khẩu, số điện thoại của khách không được nằm trên thanh địa chỉ và lịch sử trình duyệt.

Cửa hàng, sản phẩm, người trong bài đều là hư cấu.

## 2. Bạn nhận được

- `starter/index.html`: trang đã có bộ khung chuẩn và khung thẻ ngữ nghĩa đủ năm vùng, thanh điều hướng, mục "Sản phẩm", mục "Đăng ký và đặt mua" (tiêu đề và câu dẫn), nội dung phụ, chân trang. Chưa có biểu mẫu.
- `starter/noi_dung.txt`: chữ của trang.
- `kiem_tra.py`, ảnh mẫu `mau/chang_3_390.png`. Thư mục `cong_cu` nằm cạnh thư mục `bai_03`, giữ nguyên.

## 3. Việc cần làm

1. Đặt một biểu mẫu trong mục "Đăng ký và đặt mua", sau câu dẫn. Biểu mẫu gửi tới địa chỉ nhận `/dat-mua`. Chọn phương thức gửi sao cho dữ liệu của khách không nằm trên thanh địa chỉ.
2. Thêm sáu ô theo bảng dưới, theo đúng thứ tự. Mỗi cặp nhãn và ô nằm trong một đoạn văn. Chọn kiểu ô theo cột "Khách nhập gì".

   | Nhãn | Khách nhập gì | `id` | `name` |
   |---|---|---|---|
   | Họ tên | chữ | `ho-ten` | `ho_ten` |
   | Email | địa chỉ thư điện tử; trình duyệt tự kiểm có "@" | `email` | `email` |
   | Mật khẩu | chữ gõ vào hiện thành dấu chấm | `mat-khau` | `mat_khau` |
   | Số điện thoại | số điện thoại; điện thoại mở bàn phím số | `so-dien-thoai` | `so_dien_thoai` |
   | Số lượng | chỉ nhận số, có nút tăng giảm | `so-luong` | `so_luong` |
   | Ngày nhận hàng | chọn trên lịch | `ngay-nhan` | `ngay_nhan` |

3. Nhãn đứng riêng và gắn với ô bằng `for` trùng `id` (không bọc ô trong nhãn).
4. Cuối biểu mẫu là nút "Đặt mua" gửi biểu mẫu.
5. Chưa thêm thuộc tính xác thực nào (bắt buộc, số ký tự, chữ gợi ý...).

Ô mật khẩu chỉ che chữ trên màn hình. Giữ kín dữ liệu trên đường truyền là việc của HTTPS (Session 03 Lesson 01).

## 4. Kết quả mong đợi

Sáu nhãn, sáu ô nằm trên sáu dòng. Ô Mật khẩu hiện dấu chấm khi gõ, ô Ngày nhận hàng có biểu tượng lịch. Bấm chữ của từng nhãn: con trỏ nhảy vào đúng ô. Biểu mẫu lúc này chưa chặn gì: để trống vẫn gửi được. Script báo mọi mục đạt.

![Kết quả mong đợi ở 390 px](mau/chang_3_390.png)

## 5. Tự kiểm trước khi nộp

Cách chạy script:

1. VS Code: File, Open Folder, mở thư mục `bai_03`.
2. Menu Terminal, New Terminal.
3. Gõ `python kiem_tra.py 3` rồi Enter. Windows báo không có lệnh `python` thì thử `py kiem_tra.py 3`; macOS thử `python3 kiem_tra.py 3`.

Sửa tới khi mọi mục đạt. Gửi `index.html` tới trình kiểm W3C (`https://validator.w3.org/nu/`, chọn "file upload"): không lỗi, không cảnh báo.

Lỗi thường gặp:

- `for` ghi theo `name` (`for="ho_ten"`): nhãn không gắn với ô; `for` trỏ tới `id`.
- Bỏ nhãn, chỉ để chữ gợi ý trong ô: chữ gợi ý biến mất khi khách bắt đầu gõ.
- Ô thiếu `name`: bấm gửi thì ô đó không được gửi.

## 6. Nộp bài

Đẩy thư mục bài lên kho GitHub tên `[Tên lớp]_IT104_S04_B03` (ví dụ `CNTT1_IT104_S04_B03`). Gốc kho là nội dung thư mục `starter` sau khi làm: `index.html`. Dán link kho vào ô nộp bài trên LMS. Mở kho công khai hoặc cấp quyền xem cho giảng viên.
