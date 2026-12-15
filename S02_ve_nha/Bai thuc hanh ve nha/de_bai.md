# Bài thực hành về nhà Session 02: Trang giới thiệu giải chạy Một Vòng Sân Trường

- Môn IT-104, Session 02 (buổi thực hành). Làm ở nhà, làm cá nhân, ước lượng 90 đến 120 phút (phần chính; phần mở rộng làm thêm).
- Tầng: Bắt buộc (phần chính); phần mở rộng ở mục 6 là tùy chọn
- Mức AI: phần chính **AI-0** (tự làm, không nhờ AI viết mã, không nhờ AI tìm lỗi); phần mở rộng **AI-2** kèm nhật ký
- Kiến thức: toàn bộ Session 01, tổng hợp trong một trang nhiều phần

## 1. Mục tiêu

- Dựng một trang HTML chuẩn nhiều phần từ bộ khung tối thiểu: tiêu đề ba cấp, đoạn văn, ảnh, hai loại danh sách, trích dẫn, hai liên kết, hai bảng.
- Dựng đúng một bảng có đủ đầu bảng, thân bảng, chân bảng, có cả ô gộp hàng và ô gộp cột, mọi hàng chiếm cùng số cột.
- Tự kiểm bằng ba lớp và đọc được thông báo của từng công cụ.

## 2. Bối cảnh

Liên chi đoàn khoa Công nghệ tổ chức giải chạy "Một Vòng Sân Trường" để gây quỹ mua sách cho thư viện ký túc xá. Năm ngoái thông tin của giải chỉ nằm trên một tấm áp phích dán ở sảnh: nhiều bạn chụp lại rồi hỏi nhau lệ phí từng cự ly, mười hai bạn tới sai giờ xuất phát, một đội tiếp sức nộp thiếu tiền vì đọc nhầm dòng. Năm nay ban tổ chức muốn có một trang để gửi vào nhóm lớp, mở bằng điện thoại đọc được hết, và nhờ bạn dựng.

## 3. Yêu cầu

Dựng trang chứa đủ nội dung của `noi_dung.txt`, không đổi câu chữ, theo đúng thứ tự trong tệp:

1. Tên giải là tiêu đề của cả trang. Ngay dưới là ảnh áp phích, hiện rộng 320 px, không méo, có chữ thay thế mô tả hình; rồi tới câu giới thiệu. Trong câu giới thiệu, chỉ cụm ghi ngày hạn đăng ký là điều không được bỏ sót.
2. Năm mục lớn: "Thông tin chung", "Cự ly và lệ phí", "Chuẩn bị", "Lời nhắn của ban tổ chức", "Đăng ký". Mục "Chuẩn bị" có hai mục con: "Cần mang theo", "Các bước đăng ký".
3. Mục "Thông tin chung": bảng thứ nhất bên dưới. Mỗi hàng có tên ở ô đầu; bảng này không có hàng tên cột.
4. Mục "Cự ly và lệ phí": bảng thứ hai bên dưới, đủ ba phần của bảng.
5. "Cần mang theo" là ba thứ không có thứ tự; "Các bước đăng ký" là ba việc phải làm lần lượt. Trong bước thứ hai, mã giải `MV26` cần dễ thấy khi đọc lướt, nhưng không phải lời cảnh báo.
6. Lời nhắn của trưởng ban tổ chức là câu chép nguyên văn từ thư mời: có một câu dẫn, rồi câu trích là một đoạn văn nằm trong phần trích dẫn.
7. Mục "Đăng ký" có hai liên kết, đều mở trang đích ở tab mới; chữ bấm và địa chỉ ghi trong `noi_dung.txt`.
8. Cuối trang: một đường kẻ ngang tách phần ghi chú, rồi câu ghi chú về thời tiết.

**Bảng thứ nhất (Thông tin chung).**

| | |




v
|---|---|
| Ngày chạy | Chủ nhật, ngày 27 tháng 12 |
| Giờ xuất phát | 6 giờ 30 |
| Nơi xuất phát | Cổng sân vận động của trường |

**Bảng thứ hai (Cự ly và lệ phí).**

| Cự ly | Hình thức | Lệ phí | Quà khi về đích |
|---|---|---|---|
| 2 km | Cá nhân | 20.000 đồng | Vòng tay của giải |
| 5 km | Cá nhân | 30.000 đồng | (chung ô với hàng trên) |
| Tiếp sức 4 km | Đội bốn người | 80.000 đồng mỗi đội | Cúp luân lưu cho đội về nhất |
| Cổ vũ | Không thu phí, không cần đăng ký (một ô rộng ba cột) | | |
| Toàn bộ lệ phí dùng để mua sách cho thư viện ký túc xá. (ghi chú, một ô rộng cả 4 cột) | | | |

- Hai cự ly cá nhân nhận cùng một món quà: chữ "Vòng tay của giải" chỉ viết một lần, trong một ô cao hai hàng.
- Người cổ vũ không có hình thức, lệ phí, quà: ba chỗ đó là một ô.
- Câu về việc dùng lệ phí là ghi chú của cả bảng, không phải một cự ly.

**Giao diện mẫu.** Trang nộp (phần chính), mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây, kể cả tên trên tab. Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu trang giải chạy ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tiêu đề lớn nhất: tên giải |
| 2 | Ảnh áp phích, rộng 320 px |
| 3 | Câu giới thiệu, chỉ cụm ngày hạn in đậm |
| 4 | Mục lớn "Thông tin chung": bảng thứ nhất, tên ở ô đầu mỗi hàng in đậm |
| 5 | Mục lớn "Cự ly và lệ phí": bảng thứ hai, có ô gộp |
| 6 | Mục lớn "Chuẩn bị", mục con "Cần mang theo": ba dòng có chấm tròn |
| 7 | Mục con "Các bước đăng ký": ba việc được đánh số, mã giải in đậm |
| 8 | Mục lớn lời nhắn: câu dẫn rồi câu trích thụt vào |
| 9 | Mục lớn "Đăng ký": hai liên kết |
| 10 | Đường kẻ ngang |
| 11 | Câu ghi chú về thời tiết |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu trang giải chạy ở 1280 px](mau/mau_1280.png)

Sơ đồ ô của hai bảng (viền và nền vàng chỉ để nhìn ô; bài nộp không có viền):

![Sơ đồ ô của hai bảng](mau/so_do_o.png)

## 4. Đầu vào và đầu ra

**Đầu vào.** `starter/index.html` (bộ khung tối thiểu), `starter/noi_dung.txt`, `starter/images/ap-phich.png` (ảnh gốc 400 x 240 px). Thư mục `mau/` có ảnh giao diện mẫu.

**Đầu ra.** Tệp `index.html`. Ví dụ để tự soát:

| Điều cần soát | Kết quả đúng |
|---|---|
| Đọc riêng các tiêu đề | Giải chạy Một Vòng Sân Trường; Thông tin chung; Cự ly và lệ phí; Chuẩn bị (Cần mang theo, Các bước đăng ký); Lời nhắn của ban tổ chức; Đăng ký |
| Đếm cột hàng "5 km" | 3 ô viết trong hàng cộng 1 cột do ô quà ở hàng trên trải xuống là 4 cột |
| Đếm cột hàng "Cổ vũ" | 1 ô cộng 1 ô rộng ba cột là 4 cột |
| Bấm "Mở phiếu đăng ký" | Một tab mới mở ra, trang của giải còn ở tab cũ |

## 5. Quy định kỹ thuật và tự kiểm

- Chỉ dùng kiến thức Session 01. Không CSS (kể cả thuộc tính `style`), không JavaScript, không biểu mẫu, không thẻ bố cục ngữ nghĩa, không `caption`, `scope`, `colgroup`, không thẻ và thuộc tính trình bày đã lỗi thời (`font`, `center`, `border`, `align`), không dùng `table` để xếp bố cục. Trang hiện bằng kiểu mặc định của trình duyệt; bảng không có đường kẻ là đúng.
- Quy ước mã của môn: thụt lề 2 khoảng trắng; thẻ không rỗng nào cũng có thẻ đóng; một `h1`, cấp tiêu đề không nhảy bậc; ảnh có `alt`, `width`, `height`; liên kết mở tab mới viết đủ như đã học; tệp lưu bằng bảng mã UTF-8.
- Làm ngay trong `starter/index.html`; giữ thư mục `cong_cu` nằm cạnh thư mục bài.
- Tự kiểm ba lớp trước khi nộp:
  1. Script: trong thư mục bài, chạy `python kiem_tra.py` (cách mở Terminal ở ngay dưới danh sách này); sửa tới khi mọi mục đạt.
  2. Trình kiểm W3C (`https://validator.w3.org/nu/`, chọn "file upload"): không lỗi và không cảnh báo. Bảng lệch số cột chỉ là cảnh báo, vẫn phải sửa.
  3. Trình duyệt: F12, chế độ thiết bị 390 px: chữ đọc được, không bị thu nhỏ, ảnh hiện, không phải cuộn ngang; xem lại ở bề rộng 1280 px.
- Script không thay được lớp 2 và lớp 3: nó không biết trang trông thế nào, cũng không biết chữ thay thế bạn viết có mô tả đúng ảnh không.
- Cách mở Terminal và chạy `kiem_tra.py` (cần đã cài Python 3):
  1. Giải nén gói phát. Trong VS Code chọn File, Open Folder, mở thư mục `Bai thuc hanh ve nha` (thư mục chứa `kiem_tra.py`, `starter`, và `cong_cu` nằm cạnh).
  2. Mở Terminal ngay trong VS Code: menu Terminal, New Terminal (hoặc phím Ctrl + dấu huyền). Dòng nhắc lệnh phải kết thúc bằng tên thư mục bài. Nếu đang ở thư mục khác, gõ `cd` rồi đường dẫn tới thư mục bài.
  3. Gõ `python kiem_tra.py` rồi Enter. Trên Windows nếu báo không tìm thấy lệnh `python`, thử `py kiem_tra.py`; trên macOS thử `python3 kiem_tra.py`.
  4. Đọc từng dòng báo "đạt" hoặc "chưa đạt", sửa `starter/index.html`, lưu tệp, chạy lại lệnh cho tới khi mọi mục đạt.

## 6. Phần mở rộng (tùy chọn, Mức AI: AI-2)

Ban tổ chức muốn thêm mục lớn "Câu hỏi thường gặp" đặt sau mục "Đăng ký", trước đường kẻ ngang cuối trang, gồm 2 đến 3 câu hỏi, mỗi câu hỏi là một mục con kèm một đoạn trả lời.

- Được nhờ một trợ lý AI viết phần mã của mục này. Bạn chịu trách nhiệm về kết quả: mục mới chỉ được dùng kiến thức Session 01 và theo quy ước mã của môn.
- Kiểm phần AI viết bằng cả ba lớp như mục 5, rồi ghi tệp `nhat_ky.md` theo mẫu, ít nhất 3 dòng, trong đó ít nhất 1 dòng "Sửa" hoặc "Loại bỏ" nếu AI viết điều không hợp phạm vi của buổi:

| Đoạn mã AI viết | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| Tiêu đề của mục "Câu hỏi thường gặp" | Giữ | Đúng cấp mục lớn, cùng cấp với "Đăng ký" | Script: mục "Dàn ý của trang khớp với đề" đạt |
| ... | Giữ, Sửa hoặc Loại bỏ | ... | Thông báo của công cụ, số đo, điều thấy ở thẻ Elements |

- Cuối `nhat_ky.md` ghi câu lệnh bạn đã gửi cho AI.
- Tệp mẫu `nhat_ky.md` có sẵn trong thư mục `starter` của gói phát: mở ra, điền thay các dấu `...`, không đổi tên tệp. Nếu không làm phần mở rộng thì không cần điền và không cần nộp tệp này.
- Script nhận mục "Câu hỏi thường gặp" nếu nó đứng đúng chỗ; không làm phần này thì không mất điểm phần chính.

## 7. Chấm điểm và nộp bài

- Chấm tự động bằng `kiem_tra.py` có sẵn và một bộ kiểm tra của giảng viên không công bố. Bộ kiểm tra đó kiểm thêm những điều đề đã nêu mà `kiem_tra.py` chưa kiểm: ảnh đúng tỷ lệ, phạm vi của chỗ đánh dấu quan trọng và chỗ làm dễ thấy, địa chỉ đích đúng từng chữ, từng phần nằm đúng mục và đúng thứ tự, câu trích là đoạn văn trong phần trích dẫn. Giảng viên xem thêm kết quả trình kiểm và hiển thị ở 390 px, 1280 px.
- Cách nộp: đẩy (push) thư mục bài lên kho GitHub của bạn, không nộp tệp `.zip`. Kho đặt tên `[Tên lớp]_IT104_Session02_VeNha` (ví dụ `CNTT1_IT104_Session02_VeNha`); ở gốc kho có thư mục `starter` gồm `index.html`, `images/ap-phich.png`, và `nhat_ky.md` nếu có làm phần mở rộng. Dán đường dẫn kho vào ô nộp bài trên LMS (nếu giảng viên chưa mở ô nộp thì gửi theo kênh giảng viên thông báo). Mở kho ở chế độ công khai hoặc cấp quyền xem cho giảng viên.
- Ghi chú: gói `.zip` chỉ là gói phát đề cho bạn tải về, không phải cách nộp.
