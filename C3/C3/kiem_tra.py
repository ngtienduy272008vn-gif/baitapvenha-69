"""Bài C3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
Script đọc mã như đã viết. Bố cục thật (số phần tử mỗi dòng, bề rộng, cuộn ngang) xem bằng chế độ thiết bị của trình duyệt.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C3")
k.bo_khung(tieu_de="Phòng khám thú y Bốn Chân")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s11()
k.nhom("Khối truy vấn phương tiện")
k.co_khoi_s11("Đúng một khối @media (min-width: 768px)", (768,))
k.uu_tien_dien_thoai_s11()
k.khoi_sau_goc_s11()
k.nhom("Ở 390 px giữ bản cho điện thoại")
with k.be_rong(390):
    k.hop_huong_dong(".site-header", "Ở 390 px phần đầu trang vẫn xếp dọc: tên ở trên, điều hướng ở dưới", huong="column")
    k.kiem_gap_s09(".site-nav ul", "Ở 390 px điều hướng giữ khoảng cách cũ: 0.5rem giữa hai dòng, 1rem giữa hai liên kết", hang="0.5rem", cot="1rem")
k.nhom("Từ 768 px phần đầu trang một hàng")
for w in (768, 1280):
    with k.be_rong(w):
        k.hop_linh_hoat(".site-header", f"Ở {w} px phần đầu trang: tên sát mép trái, điều hướng sát mép phải, cùng tâm theo chiều dọc",
                        mong={"justify-content": "space-between", "align-items": "center"}, con=(".site-name", ".site-nav"), so_con=2)
        k.hop_huong_dong(".site-header", f"Ở {w} px phần đầu trang xếp theo hàng", huong="row")
        k.kiem_gap_s09(".site-nav ul", f"Ở {w} px các liên kết cách nhau 1.5rem", cot="1.5rem")
k.ket_luan()
