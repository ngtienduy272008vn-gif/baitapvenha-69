"""Bài tập Session 08 - kiểm dự án "Đèn Đom Đóm" (index.html, css/style.css, images/) theo từng phần.

    python kiem_tra.py 1          kiểm phần 1
    python kiem_tra.py 4          kiểm từ phần 1 đến phần 4
    python kiem_tra.py            kiểm đúng phần của bài này (như gõ 1)
    python kiem_tra.py nang-cao   kiểm cả sáu phần cùng phần Nâng cao

Mặc định kiểm thư mục dự án starter/ (trang starter/index.html, tệp starter/css/style.css). Kiểm dự án khác: thêm đường
dẫn tới trang vào cuối lệnh, ví dụ  python kiem_tra.py 4 duong/dan/index.html
"""
import re
import sys
from pathlib import Path

_goc = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_goc / ("tools" if (_goc / "tools").is_dir() else "cong_cu")))
try:
    from kiem_css import BaiKiemCss, BonPhia, Bong, DanhSachPhong, DoDai, Vien
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py và kiem_html.py. Giữ nguyên thư mục tools nằm cạnh thư mục practice-lab.")

# ----- đọc số phần ở đầu lệnh -----
CAC_CHANG = ("1", "2", "3", "4", "5", "6", "nang-cao")
doi_so = sys.argv[1:]
chang = "1"  # mặc định: phần của bài này
if doi_so and doi_so[0] in CAC_CHANG:
    chang = doi_so.pop(0)
elif doi_so and not doi_so[0].lower().endswith((".html", ".htm")):
    sys.exit(f"Không hiểu \"{doi_so[0]}\". Sau kiem_tra.py ghi một trong: 1, 2, 3, 4, 5, 6, nang-cao.")
sys.argv[1:] = doi_so
nang_cao = chang == "nang-cao"
toi = 6 if nang_cao else int(chang)

k = BaiKiemCss(__file__, "Bài tập Session 08, " + ("phần 1 đến 6 và phần Nâng cao" if nang_cao else "phần 1" if toi == 1 else f"phần 1 đến {toi}"))

# ----- bản thiết kế (design-handoff/thiet_ke.md) -----
TIEU_DE_TRANG = "Đèn Đom Đóm - Đèn bàn học cho sinh viên"
NEN, CHU, NAVY, PHU, DO, TRANG, VANG_NHAT = "#faf6ee", "#2a2620", "#1d3557", "#625b51", "#b42318", "#ffffff", "#fff3d1"
THAN = DanhSachPhong("Noto Sans", "sans-serif")
TIEU_DE = DanhSachPhong("Quicksand", "sans-serif")
SO_THE = 4 if nang_cao else 3


def so_tien(chu):
    m = re.search(r"([0-9][0-9.]*) đồng", chu)
    return int(m.group(1).replace(".", "")) if m else None


def nhan_va_gia(ten_muc):
    """Nhãn SALE 30% chỉ nằm trong thẻ có giá gốc; thẻ có giá gốc thì có nhãn; giá giảm bằng 70% giá gốc."""
    loi = []
    for the in k.trang.tim("article"):
        lop = lambda n: n.tt.get("class", "").split()
        nhan = [n for n in the.tim("p") if "badge" in lop(n) and "SALE 30%" in n.chu()]
        goc = [n for n in the.tim("p") if "price-old" in lop(n)]
        gia = [n for n in the.tim("p") if "price" in lop(n)]
        ten = (the.tim("h3") or [the])[0].chu()[:40]
        if nhan and not goc:
            loi.append(f"Thẻ \"{ten}\" có nhãn SALE 30% nhưng không có giá gốc: sản phẩm này không giảm giá.")
        if goc and not nhan:
            loi.append(f"Thẻ \"{ten}\" có giá gốc gạch ngang nhưng chưa có nhãn SALE 30%.")
        if goc and gia:
            a, b = so_tien(goc[0].chu()), so_tien(gia[0].chu())
            if a is None or b is None or b * 10 != a * 7:
                loi.append(f"Thẻ \"{ten}\": giá gốc {goc[0].chu()}, giá giảm {gia[0].chu()}; giảm 30% thì giá giảm bằng 70% giá gốc.")
    return k._ghi(not loi, ten_muc, loi)


# ----- Phần 1 -----
k.nhom("Phần 1 - Khởi tạo: nối CSS, nhúng phông, gắn lớp")
k.co_tep("css/style.css", "Có thư mục css chứa tệp style.css")
k.ten_tep_du_an()
k.bo_khung(tieu_de=TIEU_DE_TRANG)
k.lien_ket_css()
k.quy_tac("body", {"background-color": NEN}, f"Quy tắc thử: body có nền {NEN} (thấy được là tệp CSS đã nối)")
k.google_fonts({"Noto Sans": [400, 700], "Quicksand": [700]}, "Nhúng Google Fonts: Noto Sans 400, 700; Quicksand 700; có kết nối trước",
               preconnect=True)
k.thu_tu_link("https://fonts.googleapis.com/css2", "css/style.css", "Thẻ link nhúng phông đứng trước thẻ link nối css/style.css")
DAN_Y = [(1, "Đèn bàn học dịu mắt cho mùa ôn thi"), (2, "Sản phẩm"), (3, "Đèn kẹp bàn Đom Đóm K1"), (3, "Đèn gập Đom Đóm G2"),
         (3, "Đèn kệ sách Đom Đóm S3")]
if nang_cao:
    DAN_Y.append((3, "Đèn ngủ Đom Đóm N4"))
DAN_Y += [(2, "Vì sao sinh viên chọn Đom Đóm"), (2, "Liên hệ")]
k.dan_y(DAN_Y)
k.vung("header", "Phần đầu trang (header) ngay trong body, chứa thanh điều hướng", chua=("nav",))
k.nav_co_lien_ket("Thanh điều hướng có 3 liên kết tới các mục", so_it_nhat=3,
                  cac_lien_ket=[("Sản phẩm", "#san-pham"), ("Vì sao chọn", "#vi-sao"), ("Liên hệ", "#lien-he")])
k.co_lop("site-name", "Tên tiệm là đoạn văn mang lớp site-name", the="p", chua_chu="Đèn Đom Đóm")
k.co_lop("intro", "Phần giới thiệu là section mang lớp intro", the="section")
k.co_lop("intro-title", "Tiêu đề trang là h1 mang lớp intro-title", the="h1")
k.co_lop("intro-text", "Câu giới thiệu mang lớp intro-text", the="p", chua_chu="Ánh sáng vàng ấm")
k.co_lop("product-card", f"{SO_THE} thẻ sản phẩm là article mang lớp product-card", the="article", so=SO_THE)
k.thuoc_muc("Sản phẩm", "article", f"{SO_THE} thẻ sản phẩm nằm trong mục Sản phẩm", so=SO_THE)
k.co_lop("product-name", f"Tên sản phẩm là h3 mang lớp product-name ({SO_THE} thẻ)", the="h3", so=SO_THE)
k.co_lop("product-desc", f"Câu mô tả mang lớp product-desc ({SO_THE} thẻ)", the="p", so=SO_THE)
k.co_lop("price-old", "Hai dòng giá gốc mang lớp price-old", the="p", so=2)
k.co_lop("price", f"Dòng giá bán mang lớp price ({SO_THE} thẻ)", the="p", so=SO_THE)
k.co_lop("reason-list", "Danh sách lý do là ul mang lớp reason-list", the="ul")
for anh in ("den-kep-k1.png", "den-gap-g2.png", "den-ke-s3.png") + (("den-ngu-n4.png",) if nang_cao else ()):
    k.anh(f"images/{anh}", f"Ảnh {anh}", goc=(560, 350), rong=280)
k.ten_lop_quy_uoc()

# ----- Phần 2 -----
if toi >= 2:
    k.nhom("Phần 2 - Đặt lại hộp (quy tắc *) và bộ nhận diện")
    k.css_reset()
    k.quy_tac("body", {"font-family": THAN, "font-size": "1rem", "line-height": "1.6", "color": CHU, "background-color": NEN},
              "Thân trang: Noto Sans 1rem, dòng cao 1.6, chữ chính, nền trang")
    k.quy_tac(".site-name", {"font-family": TIEU_DE, "font-size": "1.375rem", "font-weight": "700", "color": NAVY},
              "Tên tiệm: Quicksand 1.375rem, 700, xanh đêm")
    k.quy_tac("nav a", {"font-weight": "700", "text-decoration": "none", "color": NAVY}, "Liên kết điều hướng: 700, bỏ gạch chân, xanh đêm")
    k.quy_tac(".intro-title", {"font-family": TIEU_DE, "font-size": "1.75rem", "line-height": "1.3", "color": NAVY},
              "Tiêu đề trang: Quicksand 1.75rem, dòng cao 1.3, xanh đêm")
    k.quy_tac(".intro-text", {"font-size": "1.125rem"}, "Câu giới thiệu: 1.125rem")
    k.quy_tac("h2", {"font-family": TIEU_DE, "font-size": "1.5rem", "color": NAVY}, "Tiêu đề mục: Quicksand 1.5rem, xanh đêm")
    k.quy_tac(("footer", "footer p"), {"font-size": "0.875rem", "color": PHU}, "Chân trang: 0.875rem, chữ phụ")
    k.co_chu_rem()
    k.phong_dung_ma_nhung()
    k.phong_co_du_phong()
    k.mau_hex()

# ----- Phần 3 -----
if toi >= 3:
    k.nhom("Phần 3 - Đặt lại khoảng cách, bố cục theo luồng")
    k.quy_tac("header", {"padding": BonPhia("0.75rem 1rem"), "border-bottom": Vien("3px solid #f4b400"), "background-color": TRANG},
              "Phần đầu trang: đệm 0.75rem 1rem, viền dưới 3px liền vàng, nền trắng")
    k.quy_tac("nav a", {"margin-right": DoDai("1rem")}, "Liên kết điều hướng: lề phải 1rem")
    k.quy_tac("main", {"width": "90%", "margin": BonPhia("0 auto")}, "Nội dung chính: rộng 90%, căn giữa bằng margin: 0 auto")
    k.quy_tac("section", {"margin-top": DoDai("2rem")}, "Mỗi mục: lề trên 2rem")
    k.quy_tac("h2", {"margin-bottom": DoDai("1rem")}, "Tiêu đề mục: lề dưới 1rem")
    k.quy_tac(".intro", {"padding": BonPhia("1.5rem 1.25rem"), "border-radius": DoDai("12px"), "background-color": VANG_NHAT},
              "Phần giới thiệu: đệm 1.5rem 1.25rem, bo góc 12px, nền vàng nhạt")
    k.quy_tac(".intro-text", {"margin-top": DoDai("0.5rem")}, "Câu giới thiệu: lề trên 0.5rem")
    k.quy_tac(".reason-list", {"padding-left": DoDai("1.25rem")}, "Danh sách lý do: đệm trái 1.25rem (đặt lại sau quy tắc *)")
    k.quy_tac("footer", {"width": "90%", "margin": BonPhia("2rem auto 0"), "padding": BonPhia("1rem 0")},
              "Chân trang: rộng 90%, lề 2rem auto 0, đệm 1rem 0")

# ----- Phần 4 -----
if toi >= 4:
    k.nhom("Phần 4 - Thẻ sản phẩm: bề rộng, viền, bo góc, đệm, bóng đổ")
    k.quy_tac(".product-card", {"width": DoDai("21rem"), "margin": BonPhia("0 auto 1.5rem"), "padding": BonPhia("1.25rem"),
                                "border": Vien("1px solid #e6dfd2"), "border-radius": DoDai("12px"),
                                "box-shadow": Bong("0 2px 8px rgba(29, 53, 87, 0.15)"), "background-color": TRANG},
              "Quy tắc .product-card: rộng 21rem, lề 0 auto 1.5rem, đệm 1.25rem, viền 1px, bo góc 12px, bóng đổ, nền trắng")
    k.quy_tac(".product-name", {"margin-top": DoDai("0.75rem"), "font-family": TIEU_DE, "font-size": "1.25rem", "color": NAVY},
              "Tên sản phẩm: lề trên 0.75rem, Quicksand 1.25rem, xanh đêm")
    k.quy_tac(".product-desc", {"margin": BonPhia("0.25rem 0 0.75rem"), "font-size": "0.9375rem", "color": PHU},
              "Câu mô tả: lề 0.25rem 0 0.75rem, 0.9375rem, chữ phụ")
    k.quy_tac(".price-old", {"font-size": "0.9375rem", "text-decoration": "line-through", "color": PHU},
              "Giá gốc: 0.9375rem, gạch ngang, chữ phụ")
    k.quy_tac(".price", {"font-size": "1.25rem", "font-weight": "700", "color": DO}, "Giá bán: 1.25rem, 700, đỏ son")
    k.be_rong_ngoai(".product-card", 351, "Ước lượng ở 390 px: mỗi thẻ rộng tính đến viền không quá 351 px (vùng nội dung của main)", so=3)

# ----- Phần 5 -----
if toi >= 5:
    k.nhom("Phần 5 - Nhãn SALE 30% ở góc thẻ")
    k.co_lop("badge", "Hai nhãn SALE 30% là đoạn văn mang lớp badge", the="p", chua_chu="SALE 30%", so=2)
    nhan_va_gia("Nhãn chỉ ở thẻ có giá gốc; giá giảm bằng 70% giá gốc")
    k.quy_tac(".product-card", {"position": "relative"}, "Thẻ sản phẩm làm điểm tựa: position: relative")
    k.quy_tac(".badge", {"position": "absolute", "top": DoDai("0.75rem"), "right": DoDai("0.75rem"), "margin": BonPhia("0"),
                         "padding": BonPhia("0.25rem 0.625rem"), "border-radius": DoDai("1rem"), "font-size": "0.8125rem",
                         "font-weight": "700", "color": TRANG, "background-color": DO},
              "Quy tắc .badge: absolute, top 0.75rem, right 0.75rem, margin 0, đệm 0.25rem 0.625rem, bo góc 1rem, 0.8125rem, 700, trắng trên đỏ son")
    k.diem_tua("p.badge", ".product-card", "Điểm tựa của mỗi nhãn là chính thẻ sản phẩm chứa nó", so=2)
    k.tuong_phan_quy_tac(".badge", 4.5, "Chữ nhãn đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

# ----- Phần 6 -----
if toi >= 6:
    k.nhom("Phần 6 - Phần đầu trang dính khi cuộn")
    k.quy_tac("header", {"position": "sticky", "top": DoDai("0"), "z-index": "10", "background-color": TRANG},
              "Phần đầu trang: position sticky, top 0, z-index 10, nền trắng")
    k.kieu_thang_s08("header", {"position": "sticky"}, "Phần đầu trang: quy tắc thắng cho position là sticky")

# ----- Phần Nâng cao -----
if nang_cao:
    k.nhom("Phần Nâng cao - Thẻ hết hàng, nút lên đầu trang")
    k.co_lop("badge-soldout", "Nhãn Hết hàng mang lớp badge-soldout", the="p", chua_chu="Hết hàng")
    loi = [f"{n.ten_goi()} có lớp badge-soldout nhưng thiếu lớp gốc badge: vị trí, đệm, chữ của nhãn nằm ở .badge; viết class=\"badge badge-soldout\"."
           for n in k.trang.tim("p") if "badge-soldout" in n.tt.get("class", "").split() and "badge" not in n.tt.get("class", "").split()]
    k._ghi(not loi, "Nhãn Hết hàng mang hai lớp: badge và badge-soldout", loi)
    k.quy_tac(".badge-soldout", {"right": "auto", "left": DoDai("0.75rem"), "background-color": PHU},
              "Quy tắc .badge-soldout: right auto, left 0.75rem, nền chữ phụ")
    k.kieu_thang_s08("p.badge-soldout", {"right": "auto", "left": DoDai("0.75rem"), "background-color": PHU},
                     "Nhãn Hết hàng: quy tắc thắng đưa nhãn sang góc trái")
    k.co_lop("back-to-top", "Nút Lên đầu trang là liên kết mang lớp back-to-top", the="a")
    k.quy_tac(".back-to-top", {"position": "fixed", "right": DoDai("1rem"), "bottom": DoDai("1rem"), "z-index": "20",
                               "padding": BonPhia("0.5rem 0.875rem"), "border-radius": DoDai("1.5rem"), "font-size": "0.875rem",
                               "font-weight": "700", "text-decoration": "none", "color": TRANG, "background-color": NAVY},
              "Quy tắc .back-to-top: fixed, right 1rem, bottom 1rem, z-index 20, đệm 0.5rem 0.875rem, bo góc 1.5rem, chữ trắng trên xanh đêm")

# ----- Quy tắc chung, phần nào cũng kiểm -----
k.nhom("Quy tắc chung (phần nào cũng kiểm)")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.khong_css_trong_trang()
k.head_dung_cho()
k.mot_main()
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_anh_va_lien_ket()
k.kiem_tep_css_s08()

dat = k.ket_luan(thoat=False)
if not nang_cao and toi < 6:
    pass
sys.exit(0 if dat else 1)
