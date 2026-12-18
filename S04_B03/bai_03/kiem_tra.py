"""Bài tập Session 04 - kiểm cấu trúc trang "Cổng đăng ký và đặt hàng" theo từng phần.

    python kiem_tra.py 1          kiểm phần 1
    python kiem_tra.py 3          kiểm từ phần 1 đến phần 3
    python kiem_tra.py            kiểm đúng phần của bài này (như gõ 3)
    python kiem_tra.py nang-cao   kiểm cả năm phần cùng phần Nâng cao

Mặc định kiểm tệp starter/index.html. Kiểm tệp khác: thêm đường dẫn vào cuối lệnh,
ví dụ  python kiem_tra.py 3 duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục Bai thuc hanh.")

# ----- đọc số phần ở đầu lệnh -----
CAC_CHANG = ("1", "2", "3", "4", "5", "nang-cao")
doi_so = sys.argv[1:]
chang = "3"  # mặc định: phần của bài này
if doi_so and doi_so[0] in CAC_CHANG:
    chang = doi_so.pop(0)
elif doi_so and not doi_so[0].lower().endswith((".html", ".htm")):
    sys.exit(f"Không hiểu \"{doi_so[0]}\". Sau kiem_tra.py ghi một trong: 1, 2, 3, 4, 5, nang-cao.")
sys.argv[1:] = doi_so
nang_cao = chang == "nang-cao"
toi = 5 if nang_cao else int(chang)

k = BaiKiem(__file__, "Bài tập Session 04, " + ("phần 1 đến 5 và phần Nâng cao" if nang_cao else "phần 1" if toi == 1 else f"phần 1 đến {toi}"))

# ----- Phần 1 -----
k.nhom("Phần 1 - Bộ khung trang")
k.bo_khung(tieu_de="Đặt hàng Ba Lô Mây Trắng")

# ----- Phần 2 -----
DAN_Y = [(1, "Cổng đăng ký và đặt hàng trực tuyến"), (2, "Sản phẩm"), (3, "Ba lô Mây 20"), (2, "Đăng ký và đặt mua")]
if nang_cao:
    DAN_Y.append((2, "Tra cứu đơn hàng"))
DAN_Y.append((2, "Lưu ý giao hàng"))
LIEN_KET_NAV = [("Sản phẩm", "#san-pham"), ("Đặt mua", "#dat-mua"), ("Lưu ý giao hàng", "#luu-y")]
if nang_cao:
    LIEN_KET_NAV.insert(2, ("Tra cứu đơn", "#tra-cuu"))
if toi >= 2:
    k.nhom("Phần 2 - Khung trang bằng thẻ ngữ nghĩa")
    k.vung("header", "Phần đầu trang hiển thị (header) ngay trong body, chứa thanh điều hướng", chua=("nav",))
    k.noi_dung("Ba Lô Mây Trắng", "p", "Tên cửa hàng là một đoạn văn trong phần đầu trang", trong="header")
    k.nav_co_lien_ket(f"Thanh điều hướng (nav) có {len(LIEN_KET_NAV)} liên kết tới các phần của trang",
                      so_it_nhat=len(LIEN_KET_NAV), cac_lien_ket=LIEN_KET_NAV)
    k.mot_main()
    k.vung("aside", "Nội dung phụ (aside) ngay trong body")
    k.vung("footer", "Chân trang (footer) ngay trong body")
    k.thu_tu_vung(["header", "main", "aside", "footer"], "Các vùng theo thứ tự: header, main, aside, footer")
    k.dan_y(DAN_Y)
    k.noi_dung("Sản phẩm", "h2", "Mục Sản phẩm là một section có tiêu đề", trong="section")
    k.noi_dung("Ba lô Mây 20", "h3", "Sản phẩm Ba lô Mây 20 là một bài viết (article) có tiêu đề", trong="article")
    k.thuoc_muc("Sản phẩm", "article", "Bài viết về sản phẩm nằm trong mục Sản phẩm")
    k.noi_dung("Đăng ký và đặt mua", "h2", "Mục Đăng ký và đặt mua là một section có tiêu đề", trong="section")
    k.noi_dung("Lưu ý giao hàng", "h2", "Tiêu đề Lưu ý giao hàng nằm trong nội dung phụ", trong="aside")
    k.danh_sach("ul", ["Giao trong giờ hành chính, từ thứ Hai đến thứ Bảy.", "Thêu tên cần thêm 2 ngày làm việc.",
                       "Đổi trả trong 7 ngày nếu ba lô còn nguyên nhãn."], "Ba lưu ý giao hàng là danh sách không thứ tự")
    k.noi_dung("Hỗ trợ đơn hàng từ 8 giờ đến 17 giờ, thứ Hai đến thứ Bảy.", "p", "Giờ hỗ trợ là một đoạn văn trong chân trang", trong="footer")
    k.khong_con("div", "Không dùng div: mọi phần của trang viết bằng thẻ ngữ nghĩa",
                "phần này có vai trò riêng thì dùng thẻ ngữ nghĩa của vai trò đó; chỉ để gom thì không cần thẻ bao.")
    k.so_vung("Trang có đủ năm vùng: banner, navigation, main, complementary, contentinfo", dung=5,
              phai_co=("banner", "navigation", "main", "complementary", "contentinfo"))

# ----- Phần 3 -----
if toi >= 3:
    k.nhom("Phần 3 - Biểu mẫu đặt mua: các ô chữ")
    k.bieu_mau("Biểu mẫu gửi tới /dat-mua bằng post", action="/dat-mua", method="post")
    k.thuoc_muc("Đăng ký và đặt mua", "form", "Biểu mẫu nằm trong mục Đăng ký và đặt mua")
    k.o_nhap("ho_ten", "Ô Họ tên: đúng kiểu, có nhãn", kieu="text", nhan="Họ tên")
    k.o_nhap("email", "Ô Email: đúng kiểu, có nhãn", kieu="email", nhan="Email")
    k.o_nhap("mat_khau", "Ô Mật khẩu: đúng kiểu, có nhãn", kieu="password", nhan="Mật khẩu")
    k.o_nhap("so_dien_thoai", "Ô Số điện thoại: đúng kiểu, có nhãn", kieu="tel", nhan="Số điện thoại")
    k.o_nhap("so_luong", "Ô Số lượng: đúng kiểu, có nhãn", kieu="number", nhan="Số lượng")
    k.o_nhap("ngay_nhan", "Ô Ngày nhận hàng: đúng kiểu, có nhãn", kieu="date", nhan="Ngày nhận hàng")
    k.nut("submit", "Đặt mua", "Nút Đặt mua gửi biểu mẫu")
    k.o_trong_bieu_mau()
    k.moi_o_co_nhan()
    k.moi_o_co_name()
    k.quy_uoc_id_name()

# ----- Phần 4 -----
if toi >= 4:
    k.nhom("Phần 4 - Biểu mẫu đặt mua: các ô lựa chọn")
    k.nhom_chon("thanh_toan", "Phương thức thanh toán: hai nút chọn một cùng nhóm", kieu="radio",
                cac_gia_tri=["tien_mat", "chuyen_khoan"], cac_nhan=["Trả tiền mặt khi nhận hàng", "Chuyển khoản trước khi giao"])
    k.nhom_chon("dich_vu", "Dịch vụ kèm theo: ba ô đánh dấu cùng tên trường", kieu="checkbox",
                cac_gia_tri=["theu_ten", "goi_qua", "ao_trum"],
                cac_nhan=["Thêu tên lên ba lô", "Gói quà", "Kèm áo mưa trùm ba lô"])
    k.danh_sach_chon("tinh_thanh", "Tỉnh thành: danh sách thả xuống đúng sáu lựa chọn",
                     [("ha_noi", "Hà Nội"), ("hai_phong", "Hải Phòng"), ("hue", "Huế"), ("da_nang", "Đà Nẵng"),
                      ("ho_chi_minh", "Thành phố Hồ Chí Minh"), ("can_tho", "Cần Thơ")], nhan="Tỉnh thành")
    k.o_nhap("ghi_chu", "Ô Ghi chú giao hàng: vùng văn bản nhiều dòng, có nhãn", kieu="textarea", nhan="Ghi chú giao hàng")
    k.nut("reset", "Nhập lại", "Nút Nhập lại đưa các ô về giá trị ban đầu")
    k.thu_tu_noi_dung(["Họ tên", "Email", "Mật khẩu", "Số điện thoại", "Số lượng", "Ngày nhận hàng", "Phương thức thanh toán",
                       "Dịch vụ kèm theo", "Tỉnh thành", "Ghi chú giao hàng"], "Các ô theo đúng thứ tự của đề")

# ----- Phần 5 -----
if toi >= 5:
    k.nhom("Phần 5 - Thuộc tính xác thực")
    k.o_nhap("ho_ten", "Họ tên: bắt buộc, có chữ gợi ý", bat_buoc=True, co_goi_y=True)
    k.o_thuoc_tinh("ho_ten", "Họ tên: tối thiểu 2 ký tự", {"minlength": "2"})
    k.o_nhap("email", "Email: bắt buộc, có chữ gợi ý", bat_buoc=True, co_goi_y=True)
    k.o_nhap("mat_khau", "Mật khẩu: bắt buộc", bat_buoc=True)
    k.o_thuoc_tinh("mat_khau", "Mật khẩu: tối thiểu 8 ký tự", {"minlength": "8"})
    k.o_nhap("so_dien_thoai", "Số điện thoại: bắt buộc, có chữ gợi ý, mẫu nhận đúng 10 chữ số bắt đầu bằng 0",
             bat_buoc=True, co_goi_y=True,
             khop_mau=(["0912345678", "0398765432"], ["091234567", "09123456789", "1912345678", "0912 345 678"]))
    k.o_nhap("so_luong", "Số lượng: bắt buộc, từ 1 đến 3, giá trị ban đầu 1", bat_buoc=True, min="1", max="3", gia_tri="1")
    k.o_nhap("ngay_nhan", "Ngày nhận hàng: bắt buộc", bat_buoc=True)
    k.nhom_chon("thanh_toan", "Phương thức thanh toán: bắt buộc chọn", kieu="radio", bat_buoc=True)
    k.o_nhap("ghi_chu", "Ghi chú giao hàng: không bắt buộc, tối đa 200 ký tự, có chữ gợi ý", bat_buoc=False, maxlength="200", co_goi_y=True)

# ----- Phần Nâng cao -----
if nang_cao:
    k.nhom("Phần Nâng cao - Tra cứu đơn hàng, bảng phí giao hàng")
    k.noi_dung("Tra cứu đơn hàng", "h2", "Mục Tra cứu đơn hàng là một section có tiêu đề", trong="section")
    k.bieu_mau("Biểu mẫu tra cứu gửi tới /tra-cuu bằng get", action="/tra-cuu", method="get", vi_tri=1)
    k.thuoc_muc("Tra cứu đơn hàng", "form", "Biểu mẫu tra cứu nằm trong mục Tra cứu đơn hàng")
    k.o_nhap("ma_don", "Ô Mã đơn: có nhãn, bắt buộc, có chữ gợi ý, mẫu MT và 6 chữ số", kieu="text", nhan="Mã đơn",
             bat_buoc=True, co_goi_y=True, khop_mau=(["MT260001", "MT123456"], ["mt260001", "MT26001", "MT2600011", "AB260001"]))
    k.nut("submit", "Tra cứu", "Nút Tra cứu gửi biểu mẫu tra cứu")
    # "#": ô tiêu đề; "^": chỗ thuộc về ô ở hàng trên trải xuống; "<": chỗ thuộc về ô bên trái trải sang
    k.bang("Bảng phí giao hàng",
           dau=[["#Tỉnh thành", "#Phí giao", "#Thời gian giao"]],
           than=[["Hà Nội", "20.000 đồng", "1 ngày"],
                 ["Hải Phòng", "30.000 đồng", "2 ngày"],
                 ["Huế", "^", "3 ngày"],
                 ["Đà Nẵng", "^", "3 ngày"],
                 ["Thành phố Hồ Chí Minh", "40.000 đồng", "4 ngày"],
                 ["Cần Thơ", "^", "4 ngày"]],
           chan=[["Đơn từ 2 ba lô được miễn phí giao hàng.", "<", "<"]])
    k.thuoc_muc("Lưu ý giao hàng", "table", "Bảng phí giao hàng nằm trong phần Lưu ý giao hàng")

# ----- Quy tắc chung, phần nào cũng kiểm -----
k.nhom("Quy tắc chung (phần nào cũng kiểm)")
k.dong_the()
k.long_nhau()
k.khong_dung_s03(cho_phep=("minlength",))
k.head_dung_cho()
k.khong_div_thay_vung()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_bang()

dat = k.ket_luan(thoat=False)
if not nang_cao and toi < 5:
    pass
sys.exit(0 if dat else 1)
