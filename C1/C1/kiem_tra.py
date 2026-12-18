"""Bài C1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html, starter/lien-he.html, starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C1")
k.bo_khung(tieu_de="Tiệm sửa giày Đế Bền")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.nhom("Nối tệp CSS ngoài cho hai trang")
k.co_tep_css()
k.lien_ket_css()
k.lien_ket_css(trang="lien-he.html")
k.khong_css_trong_trang()
k.khong_css_trong_trang(trang="lien-he.html")
k.nhom("Tệp css/style.css")
k.kiem_tep_css(cac_trang=("lien-he.html",))
k.quy_tac("h1", {"color": "#8a3b12"}, "Tiêu đề trang (h1) màu #8a3b12")
k.quy_tac("h2", {"color": "#5c4033"}, "Tiêu đề mục (h2) màu #5c4033")
k.ket_luan()
