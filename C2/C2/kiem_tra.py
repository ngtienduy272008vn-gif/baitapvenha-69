"""Bài C2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DungDonVi
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C2")
k.bo_khung(tieu_de="Hội đua ghe làng Bến Gió")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s07()
k.co_chu_rem()
k.be_rong_co_dinh()
k.nhom("Chọn đơn vị theo việc")
k.quy_tac(".cover", {"height": DungDonVi("100vh")}, "Khung mở màn cao bằng khung nhìn (vh)")
k.quy_tac(".cover h1", {"font-size": DungDonVi("2.5rem")}, "Tên hội đua: 40 px của bản thiết kế, ghi bằng rem")
k.quy_tac(".lead", {"width": DungDonVi("75%")}, "Đoạn dẫn rộng ba phần tư phần tử cha (%)")
k.quy_tac("table", {"width": DungDonVi("100%")}, "Bảng lịch đua rộng bằng phần tử cha (%)")
k.ket_luan()
