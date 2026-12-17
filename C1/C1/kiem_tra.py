"""Bài C1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "C1")
k.bo_khung(tieu_de="Tra phòng học")
k.dong_the()
k.long_nhau()
k.khong_dung_s03()
k.dan_y([(1, "Tra phòng học của lớp CNTT2")])
k.bieu_mau("Biểu mẫu gửi tới /tra-phong, địa chỉ kết quả lưu và gửi lại được", action="/tra-phong", method="get")
k.o_trong_bieu_mau()
k.o_nhap("phong", "Ô mã phòng: kiểu ô chữ, tên trường phong, nhãn \"Mã phòng\"", kieu="text", nhan="Mã phòng")
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.nut("submit", "Tra", "Nút \"Tra\" gửi biểu mẫu")
k.noi_dung("Gõ mã phòng in trên thời khóa biểu", "p", "Đoạn giới thiệu còn nguyên")
k.noi_dung("ví dụ B2-105", "p", "Dòng ghi chú về mã phòng còn nguyên")
k.ket_luan()
