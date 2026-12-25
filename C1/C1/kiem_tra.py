"""Bài C1 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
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
k.bo_khung(tieu_de="Phòng leo núi trong nhà Vách Đá")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.lien_ket_trong_trang()
k.nhom("Tệp css/style.css")
k.kiem_tep_css_s10()
k.nhom("Hai danh sách liên kết nằm một hàng")
k.hop_linh_hoat("nav ul", "Danh sách trong thanh điều hướng là hộp linh hoạt, có đúng bốn mục", con="li", so_con=4)
k.danh_sach_dat_lai("nav ul", "Danh sách điều hướng bỏ vùng đệm trái và dấu đầu dòng")
k.hop_linh_hoat(".footer-links", "Danh sách liên kết chân trang là hộp linh hoạt, có đúng ba mục", con="li", so_con=3)
k.danh_sach_dat_lai(".footer-links", "Danh sách chân trang bỏ vùng đệm trái và dấu đầu dòng")
k.khong_hop_linh_hoat(".class-list", "Danh sách lịch lớp giữ xếp dọc, không đặt display: flex",
                      "Các buổi học cần đọc từ trên xuống; chỉ danh sách liên kết mới cần nằm một hàng.")
k.ket_luan()
