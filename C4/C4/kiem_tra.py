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
k.bo_khung(tieu_de="Câu lạc bộ ảnh Ống Kính Chậm")
k.dong_the()
k.long_nhau()
k.khong_dung_s03()
k.head_dung_cho()
k.khong_div_thay_vung()
k.vung("header", "Phần đầu trang hiển thị: một header ngay trong body, chứa thanh điều hướng", chua=("nav",))
k.nav_co_lien_ket("Thanh điều hướng chứa đủ ba liên kết", so_it_nhat=3,
                  cac_lien_ket=[("Trang chủ", "index.html"), ("Bộ ảnh của thành viên", "bo-anh.html"), ("Liên hệ", "#lien-he")])
k.mot_main()
k.vung("footer", "Chân trang: một footer ngay trong body")
k.thu_tu_vung(["header", "main", "footer"], "Thứ tự các vùng: đầu trang, nội dung chính, chân trang")
k.noi_dung("Tập trung 6 giờ sáng Chủ nhật", "p", "Nội dung buổi chụp nằm trong nội dung chính", trong="main")
k.noi_dung("Liên hệ: trưởng ban hoạt động", "p", "Dòng liên hệ nằm trong chân trang", trong="footer")
k.dan_y([(1, "Buổi chụp ảnh tháng 11"), (2, "Chuẩn bị"), (2, "Lịch đi")])
k.lien_ket_trong_trang()
k.so_vung("Trang có đủ bốn vùng: banner, navigation, main, contentinfo", dung=4,
          phai_co=("banner", "navigation", "main", "contentinfo"))
k.ket_luan()
