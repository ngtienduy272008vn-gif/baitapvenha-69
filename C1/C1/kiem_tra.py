"""Bài C1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DungDonVi, MoTa
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C1")
k.bo_khung(tieu_de="Tiệm kính Tròng Trong")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s07()
k.co_chu_rem()
k.khong_quy_tac("html", "font-size", "Không đặt cỡ chữ cho thẻ html",
                "rem tính theo cỡ chữ của html; đặt cỡ cố định cho html thì chữ không lớn theo cài đặt của người đọc nữa.")
k.nhom("Cỡ chữ đổi đúng từ bản thiết kế (px chia 16)")
k.quy_tac("body", {"font-size": DungDonVi("1.125rem"), "line-height": MoTa(lambda g: g.strip() == "1.5", "1.5 (số không đơn vị)")},
          "Thân trang: 18 px là 1.125rem; chiều cao dòng giữ 1.5 không đơn vị")
k.quy_tac(".site-name", {"font-size": DungDonVi("1.5rem")}, "Tên tiệm: 24 px là 1.5rem")
k.quy_tac("h1", {"font-size": DungDonVi("2rem")}, "Tiêu đề trang: 32 px là 2rem")
k.quy_tac("h2", {"font-size": DungDonVi("1.375rem")}, "Tiêu đề mục: 22 px là 1.375rem")
k.quy_tac(".price", {"font-size": DungDonVi("1.25rem")}, "Giá: 20 px là 1.25rem")
k.quy_tac("footer", {"font-size": DungDonVi("0.875rem")}, "Chân trang: 14 px là 0.875rem")
k.ket_luan()
