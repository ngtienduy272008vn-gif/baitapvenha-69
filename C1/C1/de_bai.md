## C1. Ô tra phòng học của lớp

- Mức: Cơ bản (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: biểu mẫu, địa chỉ nhận, phương thức gửi, nhãn, tên trường (Lesson 01)

**Bối cảnh.** Sáng nào nhóm chat lớp CNTT2 cũng có người hỏi "hôm nay phòng B2-105 học môn gì". Bạn Hòa làm trang "Tra phòng học": gõ mã phòng, bấm Tra là ra lịch dùng phòng. Lớp trưởng muốn tra xong thì chép được địa chỉ kết quả gửi vào nhóm, bạn khác bấm vào là thấy ngay.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu C1, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu C1, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Thêm phần tra phòng vào chỗ đánh dấu trong tệp:

- Dữ liệu gửi tới địa chỉ nhận `/tra-phong`; địa chỉ kết quả chép và gửi lại được.
- Một ô chữ có nhãn "Mã phòng": bấm vào chữ "Mã phòng" thì con trỏ vào ô. Máy chủ đọc mã phòng ở tên trường `phong`.
- Một nút "Tra" để gửi. Giữ nguyên các dòng còn lại.

Tệp phát: `C1.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`.

**Đầu ra.** Tệp `index.html`. Ví dụ đọc trên thanh địa chỉ:

| Thao tác | Thanh địa chỉ sau khi bấm Tra |
|---|---|
| Mở tệp trực tiếp, gõ `B2-105`, bấm Tra | Địa chỉ kết thúc bằng `/tra-phong?phong=B2-105` |

Mở tệp trực tiếp thì trang báo không tìm thấy tệp: đó là bình thường, vì không có máy chủ. Phần đứng trước `tra-phong` tùy hệ điều hành và nơi bạn lưu tệp (trên Windows thường là `file:///D:`); chỉ cần đoạn từ `tra-phong` trở đi đúng như bảng.

**Tự kiểm.** Trong thư mục `C1`, chạy `python kiem_tra.py`.
