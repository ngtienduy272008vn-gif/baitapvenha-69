"""Bài tập Session 10 - kiểm dự án "Ô Mưa Phùn" (index.html, css/style.css, images/) theo từng phần.

    python kiem_tra.py 1          kiểm phần 1
    python kiem_tra.py 4          kiểm từ phần 1 đến phần 4
    python kiem_tra.py            kiểm đúng phần của bài này (như gõ 2)
    python kiem_tra.py nang-cao   kiểm cả năm phần cùng phần Nâng cao

Mặc định kiểm thư mục dự án starter/ (trang starter/index.html, tệp starter/css/style.css). Kiểm dự án khác: thêm đường
dẫn tới trang vào cuối lệnh, ví dụ  python kiem_tra.py 4 duong/dan/index.html
"""
import sys
from pathlib import Path

goc = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(goc / "tools" if (goc / "tools").is_dir() else goc / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BoGoc, DanhSachPhong, Dem, Vien
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py và kiem_html.py. Giữ nguyên thư mục tools nằm cạnh thư mục practice-lab.")

# ----- đọc số phần ở đầu lệnh -----
CAC_CHANG = ("1", "2", "3", "4", "5", "nang-cao")
doi_so = sys.argv[1:]
chang = "2"  # mặc định: phần của bài này
if doi_so and doi_so[0] in CAC_CHANG:
    chang = doi_so.pop(0)
elif doi_so and not doi_so[0].lower().endswith((".html", ".htm")):
    sys.exit(f"Không hiểu \"{doi_so[0]}\". Sau kiem_tra.py ghi một trong: 1, 2, 3, 4, 5, nang-cao.")
sys.argv[1:] = doi_so
nang_cao = chang == "nang-cao"
toi = 5 if nang_cao else int(chang)

k = BaiKiemCss(__file__, "Bài tập Session 10, " + ("phần 1 đến 5 và phần Nâng cao" if nang_cao else "phần 1" if toi == 1 else f"phần 1 đến {toi}"))

# ----- bản thiết kế (design-handoff/thiet_ke.md) -----
TIEU_DE_TRANG = "Ô Mưa Phùn - Đồ đi mưa cho sinh viên"
NEN, CHU, XANH, TRANG, VIEN, VANG, DO, CHU_PHU, NEN_CHAN, CHU_CHAN = (
    "#f4f7fa", "#1c2a36", "#1f5f8b", "#ffffff", "#d3dde6", "#ffd23f", "#b23a12", "#566573", "#16354f", "#dbe7f0")
PHONG_THAN = DanhSachPhong("Mulish", "sans-serif")
PHONG_TIEU_DE = DanhSachPhong("Quicksand", "sans-serif")
ANH = ["o-gap-may-xam", "o-can-dai-la-chuoi", "ao-mua-canh-doi", "ao-mua-bo", "boc-giay", "tui-trum-ba-lo", "o-mini-bo-tui",
       "tui-chong-nuoc-dien-thoai"]
KHONG = ("0", "0px")

# ----- Phần 1 -----
k.nhom("Phần 1 - Khởi tạo và bộ nhận diện")
k.co_tep("css/style.css", "Có thư mục css chứa tệp style.css")
thieu = [f"images/{a}.png" for a in ANH if not (k.tep.parent / "images" / f"{a}.png").is_file()]
k._ghi(not thieu, "Có thư mục images chứa đủ 8 ảnh sản phẩm",
       [f"Chưa thấy {', '.join(thieu[:3])}{' ...' if len(thieu) > 3 else ''} tính từ thư mục chứa trang. Chép cả thư mục images từ design-handoff/ vào starter/."])
k.ten_tep_du_an()
k.bo_khung(tieu_de=TIEU_DE_TRANG)
k.lien_ket_css()
k.google_fonts({"Quicksand": [700], "Mulish": [400, 700]}, "Nhúng Google Fonts: Quicksand 700; Mulish 400, 700; có kết nối trước", preconnect=True)
k.thu_tu_link("https://fonts.googleapis.com/css2", "css/style.css", "Thẻ link nhúng phông đứng trước thẻ link nối css/style.css")
k.quy_tac("*", {"box-sizing": "border-box"}, "Quy tắc *: cách tính kích thước border-box")
k.quy_tac("body", {"margin": KHONG, "font-family": PHONG_THAN, "font-size": "1rem", "line-height": "1.6", "color": CHU, "background-color": NEN},
          "Thân trang: lề 0, Mulish 1rem, dòng cao 1.6, chữ chính, nền trang")
k.quy_tac_nhom(["h1", "h2", "h3"], {"font-family": PHONG_TIEU_DE, "color": XANH}, "Tiêu đề h1, h2, h3: Quicksand, xanh mưa")
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.mau_hex()

# ----- Phần 2 -----
if toi >= 2:
    k.nhom("Phần 2 - Thanh điều hướng")
    HOP_DAU = {"flex-wrap": "wrap", "justify-content": "space-between", "align-items": "center", "gap": "16px"}
    k.quy_tac(".site-header", dict({"display": "flex"}, **HOP_DAU, padding=Dem("16px 24px"), **{"border-bottom": Vien("1px solid #d3dde6"),
                                                                                            "background-color": TRANG}),
              "Quy tắc .site-header: flex, xuống dòng, space-between, căn giữa dọc, gap 16px, đệm 16px 24px, viền dưới, nền trắng")
    k.hop_linh_hoat(".site-header", "Phần đầu trang là hộp linh hoạt có đúng ba con: logo, menu, nhóm tìm kiếm và giỏ hàng",
                    mong=HOP_DAU, con=("a.logo", "nav.main-nav", "div.shop-tools"), so_con=3)
    k.quy_tac(".logo", {"font-family": PHONG_TIEU_DE, "font-size": "1.5rem", "font-weight": "700", "text-decoration": "none", "color": XANH},
              "Quy tắc .logo: Quicksand 1.5rem, 700, bỏ gạch chân, xanh mưa")
    k.quy_tac(".main-nav ul", {"display": "flex", "gap": "16px", "margin": KHONG, "padding": KHONG, "list-style": "none"},
              "Quy tắc .main-nav ul: flex, gap 16px, lề 0, đệm 0, bỏ dấu đầu dòng")
    k.hop_linh_hoat(".main-nav ul", "Danh sách menu là hộp linh hoạt chứa 4 mục", mong={"gap": "16px"}, con="li", so_con=4)
    k.quy_tac(".main-nav a", {"font-weight": "700", "text-decoration": "none", "color": XANH}, "Quy tắc .main-nav a: 700, bỏ gạch chân, xanh mưa")
    k.quy_tac(".shop-tools", {"display": "flex", "flex-wrap": "wrap", "align-items": "center", "gap": "16px"},
              "Quy tắc .shop-tools: flex, xuống dòng, căn giữa dọc, gap 16px")
    k.hop_linh_hoat(".shop-tools", "Nhóm tìm kiếm và giỏ hàng là hộp linh hoạt chứa biểu mẫu và nút Giỏ hàng",
                    mong={"flex-wrap": "wrap", "align-items": "center", "gap": "16px"}, con=("form.search-form", "a.cart-link"), so_con=2)
    k.bieu_mau("Biểu mẫu tìm kiếm gửi tới /tim-kiem bằng GET", action="/tim-kiem", method="get")
    k.o_nhap("tu_khoa", "Ô tìm kiếm: kiểu text, nhãn Tìm gắn đúng, bắt buộc nhập, có gợi ý", kieu="text", nhan="Tìm", bat_buoc=True, co_goi_y=True)
    k.nut("submit", "Tìm", "Biểu mẫu có nút gửi chữ Tìm")
    k.quy_tac(".search-form", {"display": "flex", "align-items": "center", "gap": "8px"}, "Quy tắc .search-form: flex, căn giữa dọc, gap 8px")
    k.quy_tac(".cart-link", {"padding": Dem("8px 16px"), "border-radius": BoGoc("20px"), "font-weight": "700", "text-decoration": "none",
                             "color": CHU, "background-color": VANG},
              "Quy tắc .cart-link: đệm 8px 16px, bo góc 20px, 700, bỏ gạch chân, chữ chính, nền vàng")
    k.khong_dat_thuoc_tinh(".site-header *", ["position", "top", "right", "bottom", "left", "float"],
                           "Không định vị, không float trong phần đầu trang (dàn bằng Flexbox)",
                           "Ba khối của phần đầu trang đặt chỗ bằng justify-content và align-items của hộp cha.")
    k.tuong_phan_quy_tac(".cart-link", 4.5, "Chữ nút Giỏ hàng đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

# ----- Phần 3 -----
if toi >= 3:
    k.nhom("Phần 3 - Thẻ sản phẩm")
    k.quy_tac("main", {"padding": Dem("32px 24px")}, "Quy tắc main: đệm 32px 24px")
    k.quy_tac(".product-card", {"padding": Dem("16px"), "border": Vien("1px solid #d3dde6"), "border-radius": BoGoc("12px"), "background-color": TRANG},
              "Quy tắc .product-card: đệm 16px, viền 1px liền viền nhạt, bo góc 12px, nền trắng")
    k.quy_tac(".product-card img", {"width": "100%", "height": "auto"}, "Quy tắc .product-card img: rộng 100%, cao auto (giữ tỷ lệ 4 : 3)")
    k.quy_tac(".product-name", {"margin": Dem("12px 0 4px"), "font-size": "1.125rem"}, "Quy tắc .product-name: lề 12px 0 4px, 1.125rem")
    k.quy_tac(".product-desc", {"margin": KHONG, "font-size": "0.9375rem", "color": CHU_PHU}, "Quy tắc .product-desc: lề 0, 0.9375rem, chữ phụ")
    k.quy_tac(".product-price", {"margin": Dem("8px 0 0"), "font-size": "1.125rem", "font-weight": "700", "color": DO},
              "Quy tắc .product-price: lề 8px 0 0, 1.125rem, 700, đỏ gạch")
    k.kieu_thang_s10("h3.product-name", {"font-family": PHONG_TIEU_DE, "color": XANH}, "Tám tên sản phẩm: quy tắc thắng cho Quicksand, xanh mưa", so=8)
    k.tuong_phan_quy_tac(".product-card p", 4.5, "Chữ trong thẻ sản phẩm đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

# ----- Phần 4 -----
if toi >= 4:
    k.nhom("Phần 4 - Lưới tám thẻ sản phẩm")
    k.quy_tac(".product-grid", {"display": "flex", "flex-wrap": "wrap", "gap": "24px"}, "Quy tắc .product-grid: flex, xuống dòng, gap 24px")
    k.hop_linh_hoat(".product-grid", "Lưới là hộp linh hoạt có đúng 8 con là thẻ sản phẩm", mong={"flex-wrap": "wrap", "gap": "24px"},
                    con="article.product-card", so_con=8)
    k.phan_tu_co_gian(".product-card", "Tám thẻ co giãn: hệ số giãn 1, kích thước cơ sở 240px", co_so="240px", so=8)
    k.khong_dat_thuoc_tinh(".product-card", ["width", "margin", "margin-top", "margin-right", "margin-bottom", "margin-left"],
                           "Thẻ không có bề rộng cố định, không có lề (khoảng cách là gap của lưới)",
                           "Bề rộng thẻ do kích thước cơ sở và hệ số giãn quyết định; khoảng cách giữa các thẻ là gap ở .product-grid.")

# ----- Phần 5 -----
if toi >= 5:
    k.nhom("Phần 5 - Chân trang bốn cột")
    k.quy_tac(".site-footer", {"padding": Dem("40px 24px 24px"), "color": CHU_CHAN, "background-color": NEN_CHAN},
              "Quy tắc .site-footer: đệm 40px 24px 24px, chữ chân trang, nền chân trang")
    k.quy_tac(".footer-columns", {"display": "flex", "flex-wrap": "wrap", "gap": "24px"}, "Quy tắc .footer-columns: flex, xuống dòng, gap 24px")
    k.hop_linh_hoat(".footer-columns", "Hàng cột là hộp linh hoạt có đúng 4 con là cột", mong={"flex-wrap": "wrap", "gap": "24px"},
                    con="section.footer-col", so_con=4)
    k.phan_tu_co_gian(".footer-col", "Bốn cột co giãn: hệ số giãn 1, kích thước cơ sở 150px", co_so="150px", so=4)
    k.khong_dat_thuoc_tinh(".footer-col", ["width"], "Cột không có bề rộng cố định",
                           "Bề rộng cột do kích thước cơ sở và hệ số giãn quyết định.")
    k.quy_tac(".footer-col h2", {"margin": Dem("0 0 8px"), "font-size": "1.125rem", "color": TRANG}, "Quy tắc .footer-col h2: lề 0 0 8px, 1.125rem, trắng")
    k.quy_tac(".footer-col ul", {"margin": KHONG, "padding": KHONG, "list-style": "none"}, "Quy tắc .footer-col ul: lề 0, đệm 0, bỏ dấu đầu dòng")
    k.quy_tac(".footer-col a", {"color": VANG}, "Quy tắc .footer-col a: vàng áo mưa")
    k.quy_tac(".copyright", {"margin": Dem("24px 0 0"), "font-size": "0.875rem", "text-align": "center"}, "Quy tắc .copyright: lề 24px 0 0, 0.875rem, căn giữa")
    k.kieu_thang_s10("section.footer-col h2", {"color": TRANG}, "Bốn tiêu đề cột: quy tắc thắng cho chữ trắng (không bị h1, h2, h3 đè)", so=4)
    k.tuong_phan_quy_tac(".site-footer p", 4.5, "Chữ ở chân trang đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")
    k.tuong_phan_quy_tac(".footer-col a", 4.5, "Liên kết ở chân trang đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

# ----- Phần Nâng cao -----
if nang_cao:
    k.nhom("Phần Nâng cao - Giá và tình trạng hàng, dòng cuối chân trang")
    k.co_lop("product-meta", "Tám hàng giá là div mang lớp product-meta", the="div", so=8)
    k.co_lop("stock", "Tám dòng tình trạng là đoạn văn mang lớp stock", the="p", so=8)
    k.co_phan_tu(".product-meta p.product-price", 8, "Giá nằm trong hàng product-meta của từng thẻ")
    k.co_lop("footer-bottom", "Dòng cuối chân trang là div mang lớp footer-bottom", the="div")
    k.co_phan_tu(".footer-bottom a.back-to-top", 1, "Liên kết Về đầu trang (lớp back-to-top) nằm trong footer-bottom")
    k.lien_ket("Về đầu trang", "Liên kết Về đầu trang trỏ tới #dau-trang", href="#dau-trang")
    k.quy_tac(".product-meta", {"display": "flex", "flex-wrap": "wrap", "justify-content": "space-between", "align-items": "center", "gap": "8px",
                                "margin": Dem("8px 0 0")}, "Quy tắc .product-meta: flex, xuống dòng, space-between, căn giữa dọc, gap 8px, lề 8px 0 0")
    k.hop_linh_hoat(".product-meta", "Tám hàng giá là hộp linh hoạt: giá sát trái, tình trạng sát phải",
                    mong={"flex-wrap": "wrap", "justify-content": "space-between", "align-items": "center", "gap": "8px"},
                    con=("p.product-price", "p.stock"), so_con=2)
    k.quy_tac(".product-meta .product-price", {"margin": KHONG}, "Quy tắc .product-meta .product-price: lề 0")
    k.quy_tac(".stock", {"margin": KHONG, "padding": Dem("2px 8px"), "border-radius": BoGoc("8px"), "font-size": "0.8125rem", "font-weight": "700",
                         "color": "#1d5b3a", "background-color": "#e3f2e9"}, "Quy tắc .stock: lề 0, đệm 2px 8px, bo góc 8px, 0.8125rem, 700, xanh lá")
    k.quy_tac(".footer-bottom", {"display": "flex", "flex-wrap": "wrap", "justify-content": "space-between", "align-items": "center", "gap": "8px",
                                 "margin": Dem("24px 0 0"), "padding": Dem("16px 0 0"), "border-top": Vien("1px solid #2f5677")},
              "Quy tắc .footer-bottom: flex, xuống dòng, space-between, căn giữa dọc, gap 8px, lề và đệm trên, viền trên")
    k.hop_linh_hoat(".footer-bottom", "Dòng cuối chân trang là hộp linh hoạt: bản quyền trái, Về đầu trang phải",
                    mong={"justify-content": "space-between", "align-items": "center"}, con=("p.copyright", "a.back-to-top"), so_con=2)
    k.quy_tac(".footer-bottom .copyright", {"margin": KHONG}, "Quy tắc .footer-bottom .copyright: lề 0")
    k.quy_tac(".back-to-top", {"font-weight": "700", "color": VANG}, "Quy tắc .back-to-top: 700, vàng áo mưa")
    k.tuong_phan_quy_tac(".stock", 4.5, "Chữ tình trạng hàng đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

# ----- Quy tắc chung, phần nào cũng kiểm -----
k.nhom("Quy tắc chung (phần nào cũng kiểm)")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.khong_css_trong_trang()
k.head_dung_cho()
k.mot_main()
k.dan_y([(1, "Đồ đi mưa cho sinh viên, giao tới ký túc xá"), (2, "Sản phẩm nổi bật")] + [(3, t) for t in ("Ô gấp Mây Xám", "Ô cán dài Lá Chuối", "Áo mưa cánh dơi", "Bộ áo quần mưa", "Bọc giày đi mưa",
                                                                            "Tấm trùm ba lô", "Ô mini bỏ túi", "Túi chống nước điện thoại")]
        + [(2, "Ô Mưa Phùn"), (2, "Mua hàng"), (2, "Cửa hàng"), (2, "Liên hệ")])
k.co_lop("product-card", "Trang giữ đủ 8 thẻ sản phẩm (article.product-card)", the="article", so=8)
k.co_lop("footer-col", "Trang giữ đủ 4 cột chân trang (section.footer-col)", the="section", so=4)
k.thu_tu_noi_dung(["Ô Mưa Phùn", "Sản phẩm", "Giỏ hàng (2)", "Đồ đi mưa cho sinh viên", "Ô gấp Mây Xám", "129.000 đồng", "Túi chống nước điện thoại",
                   "35.000 đồng", "Cách đặt hàng", "Đổi trả trong 7 ngày", "Số 8 ngõ Mưa Bay", "0987 654 321", "Giá đã gồm thuế"],
                  "Nội dung của trang giữ nguyên, đúng thứ tự")
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_anh_va_lien_ket()
k.kiem_tep_css_s10()

dat = k.ket_luan(thoat=False)
if not nang_cao and toi < 5:
    pass
sys.exit(0 if dat else 1)
