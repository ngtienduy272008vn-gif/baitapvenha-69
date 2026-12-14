"""Bài C4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "C4")
k.bo_khung(tieu_de="Giặt sấy tầng 1")
k.dong_the()
k.long_nhau()
k.khong_dung()
k.dan_y([(1, "Giặt sấy tầng 1"), (2, "Bảng giá")])
k.bang("Bảng giá",
       dau=[["#Gói", "#Khối lượng", "#Giá"]],
       # "?": ô gọi tên hàng, viết th hay td đều đúng
       than=[["?Giặt", "Dưới 5 kg", "15.000 đồng"],
             ["?Giặt và sấy", "Dưới 5 kg", "25.000 đồng"],
             ["?Giặt chăn", "Một chiếc", "30.000 đồng"]])
k.khong_con("br", "Bảng giá không còn gõ bằng khoảng trắng trong đoạn văn",
            "xóa đoạn văn cũ sau khi đã chuyển dữ liệu vào bảng.")
k.ket_luan()
