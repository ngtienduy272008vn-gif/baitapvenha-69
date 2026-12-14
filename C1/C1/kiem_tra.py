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
k.bo_khung(tieu_de="Câu lạc bộ Guitar Dây Sáu")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Câu lạc bộ Guitar Dây Sáu tuyển thành viên")])
k.noi_dung("Câu lạc bộ nhận 20 thành viên mới, chưa biết đàn vẫn đăng ký được.", "p", "Đoạn giới thiệu còn nguyên trong một đoạn văn")
k.noi_dung("Hạn đăng ký: hết ngày 20 tháng 9.", "p", "Dòng hạn đăng ký còn nguyên trong một đoạn văn")
k.ket_luan()
