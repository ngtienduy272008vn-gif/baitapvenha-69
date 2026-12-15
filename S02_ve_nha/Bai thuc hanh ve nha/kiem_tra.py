"""Bài thực hành về nhà Session 02 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem, khop
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài.")

k = BaiKiem(__file__, "thực hành về nhà Session 02")
k.bo_khung(tieu_de="Giải chạy Một Vòng Sân Trường")
k.dong_the()
k.long_nhau()
k.khong_dung()

DAN_Y = [(1, "Giải chạy Một Vòng Sân Trường"), (2, "Thông tin chung"), (2, "Cự ly và lệ phí"), (2, "Chuẩn bị"),
         (3, "Cần mang theo"), (3, "Các bước đăng ký"), (2, "Lời nhắn của ban tổ chức"), (2, "Đăng ký")]
# Phần mở rộng (không bắt buộc): mục "Câu hỏi thường gặp" đặt sau mục Đăng ký, có thể có mục con
tieu_de = [(int(n.ten[1]), n.chu()) for n in k.trang.tim("h1", "h2", "h3", "h4", "h5", "h6")]
vi_tri = [i for i, (cap, chu) in enumerate(tieu_de) if cap == 2 and khop(chu) == khop("Câu hỏi thường gặp")]
if vi_tri:
    DAN_Y.append(tieu_de[vi_tri[0]])
    for cap, chu in tieu_de[vi_tri[0] + 1:]:
        if cap <= 2:
            break
        DAN_Y.append((cap, chu))
k.dan_y(DAN_Y)

k.anh("images/ap-phich.png", "Ảnh áp phích", rong=320)
k.noi_dung("Giải chạy gây quỹ mua sách cho thư viện ký túc xá, do Liên chi đoàn khoa Công nghệ tổ chức.", "p",
           "Câu giới thiệu nằm trong một đoạn văn")
k.noi_dung("hết ngày 20 tháng 12", "strong", "Hạn đăng ký được đánh dấu là nội dung quan trọng")
# "#": ô tiêu đề; "^": chỗ thuộc về ô ở hàng trên trải xuống; "<": chỗ thuộc về ô bên trái trải sang
k.bang("Bảng thông tin chung", vi_tri=0,
       than=[["#Ngày chạy", "Chủ nhật, ngày 27 tháng 12"],
             ["#Giờ xuất phát", "6 giờ 30"],
             ["#Nơi xuất phát", "Cổng sân vận động của trường"]])
k.bang("Bảng cự ly và lệ phí", vi_tri=1,
       dau=[["#Cự ly", "#Hình thức", "#Lệ phí", "#Quà khi về đích"]],
       than=[["2 km", "Cá nhân", "20.000 đồng", "Vòng tay của giải"],
             ["5 km", "Cá nhân", "30.000 đồng", "^"],
             ["Tiếp sức 4 km", "Đội bốn người", "80.000 đồng mỗi đội", "Cúp luân lưu cho đội về nhất"],
             ["Cổ vũ", "Không thu phí, không cần đăng ký", "<", "<"]],
       chan=[["Toàn bộ lệ phí dùng để mua sách cho thư viện ký túc xá.", "<", "<", "<"]])
k.danh_sach("ul", ["Giày chạy đã đi quen chân", "Bình nước cá nhân", "Thẻ sinh viên"], "Ba thứ cần mang theo là danh sách không thứ tự")
k.danh_sach("ol", ["Chọn cự ly trong bảng lệ phí.", "Điền phiếu đăng ký, ghi mã giải MV26.", "Nộp lệ phí cho lớp trưởng và nhận số báo danh."],
            "Ba bước đăng ký là danh sách có thứ tự")
k.noi_dung("Chạy chậm cũng được, miễn là về tới đích cùng nhau.", "blockquote", "Lời nhắn của trưởng ban tổ chức được đánh dấu là trích dẫn")
k.lien_ket("Mở phiếu đăng ký", "Liên kết tới phiếu đăng ký mở ở tab mới", href_bat_dau="https://example.com/", tab_moi=True)
k.lien_ket("Xem sơ đồ đường chạy", "Liên kết tới sơ đồ đường chạy mở ở tab mới", href_bat_dau="https://example.com/", tab_moi=True)
k.it_nhat("hr", 1, "Có đường kẻ ngang tách phần ghi chú cuối trang")
k.noi_dung("Trời mưa to, giải lùi sang Chủ nhật tuần kế tiếp.", "p", "Dòng ghi chú cuối trang là một đoạn văn")
k.moi_anh_va_lien_ket()
k.ket_luan()
