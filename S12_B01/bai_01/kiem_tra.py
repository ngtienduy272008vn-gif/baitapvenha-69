"""Bài tập Session 12 - kiểm dự án "Góc Phím Chuột" (index.html, css/style.css, images/) theo từng phần.

    python kiem_tra.py 1          kiểm phần 1
    python kiem_tra.py 4          kiểm từ phần 1 đến phần 4
    python kiem_tra.py            kiểm đúng phần của bài này (như gõ 1)
    python kiem_tra.py nang-cao   kiểm phần Nâng cao (dự án Ô Mưa Phùn trong thư mục nang_cao/)

Mặc định kiểm thư mục dự án starter/ (trang starter/index.html, tệp starter/css/style.css); phần Nâng cao kiểm nang_cao/.
Kiểm dự án khác: thêm đường dẫn tới trang vào cuối lệnh, ví dụ  python kiem_tra.py 4 duong/dan/index.html
Script đọc cả quy tắc trong khối @media và xét tệp CSS ở từng bề rộng 390, 768, 1024, 1280 px như trình duyệt chọn quy tắc.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, BoGoc, DanhSachPhong, Dem, Vien, chuan_bo_chon
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục Bai thuc hanh.")

# ----- đọc số phần ở đầu lệnh -----
CAC_CHANG = ("1", "2", "3", "4", "5", "nang-cao")
doi_so = sys.argv[1:]
chang = "1"  # mặc định: phần của bài này
if doi_so and doi_so[0] in CAC_CHANG:
    chang = doi_so.pop(0)
elif doi_so and not doi_so[0].lower().endswith((".html", ".htm")):
    sys.exit(f"Không hiểu \"{doi_so[0]}\". Sau kiem_tra.py ghi một trong: 1, 2, 3, 4, 5, nang-cao.")
sys.argv[1:] = doi_so
nang_cao = chang == "nang-cao"
toi = 0 if nang_cao else int(chang)
BON = (390, 768, 1024, 1280)
KHONG = ("0", "0px")

if nang_cao:
    # ----- Phần Nâng cao: trả lời lời hẹn của lab Session 10 trên dự án Ô Mưa Phùn -----
    k = BaiKiemCss(__file__, "Bài tập Session 12, phần Nâng cao (dự án Ô Mưa Phùn)", mac_dinh="nang_cao/index.html")
    k.nhom("Phần Nâng cao - Ô Mưa Phùn theo hai điểm ngắt")
    k.co_tep("css/style.css", "Có tệp css/style.css")
    k.the_viewport_s11()
    k.uu_tien_dien_thoai_s11(it_nhat=2)
    k.co_khoi_s11("Hai khối @media: (min-width: 768px) và (min-width: 1024px)", (768, 1024))
    k.diem_ngat_s11()
    k.thu_tu_truy_van_s11()
    k.khoi_sau_goc_s11()
    with k.be_rong(390):
        k.co_so_s11(".product-card", "Quy tắc gốc: thẻ có kích thước cơ sở 100% (một thẻ mỗi dòng trên điện thoại)", "100%", so=8)
    k.quy_tac_khoi_s12(768, ".product-card", {"flex-basis": "40%"}, "Khối 768 px: thẻ có kích thước cơ sở 40% (hai thẻ mỗi dòng)")
    k.quy_tac_khoi_s12(1024, ".product-card", {"flex-basis": "20%"}, "Khối 1024 px: thẻ có kích thước cơ sở 20% (bốn thẻ mỗi dòng)")
    k.uoc_so_moi_dong_s11(".product-grid", ".product-card", "Ước theo mã: 1, 2, 2, 4, 4 thẻ mỗi dòng ở 390, 768, 1000, 1024, 1280 px",
                          {390: (342, 1), 768: (720, 2), 1000: (952, 2), 1024: (976, 4), 1280: (1232, 4)})
    for w in BON:
        with k.be_rong(w):
            k.phan_tu_co_gian(".product-card", f"Ở {w} px thẻ có hệ số giãn từ 1 (dòng lấp kín bề ngang)", so=8)
    k.quy_tac_khoi_s12(768, ".shop-tools", {"flex-basis": "100%", "justify-content": "flex-end"},
                       "Khối 768 px: nhóm tìm kiếm và giỏ hàng chiếm trọn dòng riêng, các con dồn sát phải")
    k.quy_tac_khoi_s12(1024, ".shop-tools", {"flex-basis": "auto"}, "Khối 1024 px: nhóm tìm kiếm và giỏ hàng trả về kích thước cơ sở auto")
    k.khong_dat_thuoc_tinh(".shop-tools", ["margin", "margin-left", "margin-right"], "Không đẩy nhóm bên phải bằng lề",
                           "Bản vẽ ghi cách xếp của hộp; dùng flex-basis và justify-content.")
    with k.be_rong(1280):
        k.hop_linh_hoat(".site-header", "Ở 1280 px phần đầu trang vẫn là hộp linh hoạt ba con như Session 10",
                        mong={"flex-wrap": "wrap", "justify-content": "space-between", "align-items": "center"},
                        con=("a.logo", "nav.main-nav", "div.shop-tools"), so_con=3)
    k.nhom("Quy tắc chung")
    k.dong_the()
    k.long_nhau()
    k.khong_dung_s05()
    k.khong_css_trong_trang()
    k.co_lop("product-card", "Trang giữ đủ 8 thẻ sản phẩm", the="article", so=8)
    k.moi_anh_va_lien_ket()
    k.kiem_tep_css_s12()
    k.mau_hex()
    k.phong_dung_ma_nhung()
    k.phong_co_du_phong()
    sys.exit(0 if k.ket_luan(thoat=False) else 1)

k = BaiKiemCss(__file__, "Bài tập Session 12, " + ("phần 1" if toi == 1 else f"phần 1 đến {toi}"))

# ----- bản thiết kế (ban_giao_thiet_ke/thiet_ke.md) -----
TIEU_DE_TRANG = "Góc Phím Chuột - Phụ kiện máy tính cho sinh viên"
NEN, CHU, XANH, TRANG, VIEN, CAM, DO, CHU_PHU, XANH_NHAT = (
    "#f4f6f9", "#1b2230", "#1d4ed8", "#ffffff", "#d6dce5", "#ffb020", "#b42318", "#5a6474", "#e8eefc")
PHONG_THAN = DanhSachPhong("Roboto", "sans-serif")
PHONG_TIEU_DE = DanhSachPhong("Montserrat", "sans-serif")
ANH = ["chuot-khong-day", "ban-phim-co", "tai-nghe-chup", "gia-do-laptop", "de-tan-nhiet", "bo-chia-cong", "lot-chuot-lon", "tui-chong-soc"]
# khai báo đặc trưng của phần Bố cục cũ (tệp khởi đầu): phần 1 xóa cả phần này
KHAI_BAO_CU = [(".site-header", "padding", "16px 40px"), (".main-nav ul", "gap", "24px"), (".main-nav a", "font-size", "0.875rem"),
               (".cart-link", "padding", "4px 12px"), ("main", "padding", "32px 40px"), (".filter-panel", "flex", "0 0 240px"),
               (".product-grid", "gap", "24px"), (".product-card", "flex", "0 0 200px"), (".product-card img", "width", "100%"),
               (".add-link", "padding", "4px 8px")]

# ----- Phần 1 -----
k.nhom("Phần 1 - Đo trang cũ, thẻ viewport, xóa bố cục cũ, quy tắc ảnh")
k.co_tep("css/style.css", "Có thư mục css chứa tệp style.css")
thieu = [f"images/{a}.png" for a in ANH if not (k.tep.parent / "images" / f"{a}.png").is_file()]
k._ghi(not thieu, "Có thư mục images chứa đủ 8 ảnh sản phẩm",
       [f"Chưa thấy {', '.join(thieu[:3])}{' ...' if len(thieu) > 3 else ''} tính từ thư mục chứa trang."])
k.ten_tep_du_an()
k.bo_khung(tieu_de=TIEU_DE_TRANG)
k.the_viewport_s11()
k.lien_ket_css()
k.google_fonts({"Montserrat": [700], "Roboto": [400, 700]}, "Nhúng Google Fonts giữ nguyên: Montserrat 700; Roboto 400, 700", preconnect=True)
k.quy_tac_khoi_s12(None, "*", {"box-sizing": "border-box"}, "Bộ nhận diện giữ nguyên: quy tắc *, border-box")
k.quy_tac_khoi_s12(None, "body", {"margin": KHONG, "font-family": PHONG_THAN, "font-size": "1rem", "line-height": "1.6", "color": CHU,
                                  "background-color": NEN}, "Bộ nhận diện giữ nguyên: thân trang Roboto 1rem, dòng cao 1.6, chữ chính, nền trang")
k.quy_tac_nhom(["h1", "h2", "h3"], {"font-family": PHONG_TIEU_DE, "color": XANH}, "Bộ nhận diện giữ nguyên: tiêu đề Montserrat, xanh điện")
if k.css is None:
    k._chua_co_css("Đã xóa phần Bố cục cũ (không còn khai báo cố định của bản cho máy tính)")
else:
    with k.be_rong(None):
        con = []
        for chon, tt, gt in KHAI_BAO_CU:
            for q in k.css.cac_quy_tac_kieu():
                if chuan_bo_chon(chon) in q.cac_bo_chon:
                    con += [f"Dòng {kb.dong}: {chon} {{ {tt}: {kb.gia_tri}; }} là khai báo của bản cũ." for kb in q.khai_bao
                            if kb.thuoc_tinh == tt and " ".join(kb.gia_tri.lower().split()) == gt]
    if "Bố cục cũ" in k.css.nguon:
        con.insert(0, "Tệp còn dòng chú thích \"Bố cục cũ\": xóa cả phần từ dòng chú thích đó tới hết các quy tắc của nó.")
    k._ghi(not con, "Đã xóa phần Bố cục cũ (không còn khai báo cố định của bản cho máy tính)",
           con[:4] + ([f"... và {len(con) - 4} chỗ khác."] if len(con) > 4 else []))
k.quy_tac_khoi_s12(None, "img", {"max-width": "100%", "height": "auto"}, "Quy tắc gốc img: max-width 100%, height auto")
k.anh_co_gian_s11(chon="img")
k.anh_giu_cho_s11()
k.mau_hex()
k.phong_dung_ma_nhung()
k.phong_co_du_phong()

# ----- Phần 2 -----
if toi >= 2:
    k.nhom("Phần 2 - Quy tắc gốc: phần đầu trang và điều hướng xếp dọc, vùng chạm")
    k.quy_tac_khoi_s12(None, ".site-header", {"display": "flex", "flex-direction": "column", "gap": "12px", "padding": Dem("12px 16px"),
                                              "border-bottom": Vien("1px solid #d6dce5"), "background-color": TRANG},
                       "Quy tắc gốc .site-header: flex, xếp dọc, gap 12px, đệm 12px 16px, viền dưới, nền trắng")
    with k.be_rong(390):
        k.hop_linh_hoat(".site-header", "Ở 390 px phần đầu trang là hộp linh hoạt xếp dọc, có ba con: logo, menu, giỏ hàng",
                        mong={"flex-direction": "column"}, con=("a.logo", "nav.main-nav", "a.cart-link"), so_con=3)
    k.quy_tac_khoi_s12(None, ".main-nav ul", {"display": "flex", "flex-direction": "column", "gap": "4px", "margin": KHONG, "padding": KHONG,
                                              "list-style": "none"},
                       "Quy tắc gốc .main-nav ul: flex, xếp dọc, gap 4px, lề 0, đệm 0, bỏ dấu đầu dòng")
    with k.be_rong(390):
        k.hop_linh_hoat(".main-nav ul", "Ở 390 px danh sách menu là hộp linh hoạt xếp dọc chứa 4 mục", mong={"flex-direction": "column"},
                        con="li", so_con=4)
    k.quy_tac_khoi_s12(None, ".main-nav a", {"display": "block", "padding": Dem("10px 12px"), "border-radius": BoGoc("8px"), "font-weight": "700",
                                             "text-decoration": "none", "color": XANH, "background-color": XANH_NHAT},
                       "Quy tắc gốc .main-nav a: khối, đệm 10px 12px, bo góc 8px, 700, bỏ gạch chân, xanh điện trên nền xanh nhạt")
    k.quy_tac_khoi_s12(None, ".cart-link", {"display": "block", "padding": Dem("10px 16px"), "border-radius": BoGoc("8px"), "font-weight": "700",
                                            "text-align": "center", "text-decoration": "none", "color": CHU, "background-color": CAM},
                       "Quy tắc gốc .cart-link: khối, đệm 10px 16px, bo góc 8px, 700, căn giữa, bỏ gạch chân, chữ chính trên nền cam")
    k.vung_cham_s12(".main-nav a", "Vùng chạm của bốn liên kết menu cao từ 44 px (ước trên mã, 390 px)", cac_be_rong=(390,))
    k.vung_cham_s12(".cart-link", "Vùng chạm của nút Giỏ hàng cao từ 44 px (ước trên mã, 390 px)", cac_be_rong=(390,))
    k.tuong_phan_quy_tac(".main-nav a", 4.5, "Chữ liên kết menu đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")
    k.tuong_phan_quy_tac(".cart-link", 4.5, "Chữ nút Giỏ hàng đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")
    k.khong_dat_thuoc_tinh(".site-header *", ["position", "top", "right", "bottom", "left", "float", "width"],
                           "Không định vị, không bề rộng cố định trong phần đầu trang",
                           "Phần đầu trang xếp bằng Flexbox; bề rộng cố định dễ làm tràn ở màn hình hẹp.")

# ----- Phần 3 -----
if toi >= 3:
    k.nhom("Phần 3 - Quy tắc gốc: khung lọc ẩn, lưới một cột, nút Thêm vào giỏ")
    k.quy_tac_khoi_s12(None, "main", {"padding": Dem("16px")}, "Quy tắc gốc main: đệm 16px")
    k.quy_tac_khoi_s12(None, ".filter-panel", {"display": "none", "padding": Dem("16px"), "border": Vien("1px solid #d6dce5"),
                                               "border-radius": BoGoc("12px"), "background-color": TRANG},
                       "Quy tắc gốc .filter-panel: ẩn (display: none), đệm 16px, viền 1px, bo góc 12px, nền trắng")
    k.an_hien_s12(".filter-panel", {390: False}, "Ở 390 px khung lọc ẩn")
    k.quy_tac_khoi_s12(None, ".product-grid", {"display": "flex", "flex-wrap": "wrap", "gap": "16px"}, "Quy tắc gốc .product-grid: flex, xuống dòng, gap 16px")
    with k.be_rong(390):
        k.hop_linh_hoat(".product-grid", "Ở 390 px lưới là hộp linh hoạt có đúng 8 con là thẻ sản phẩm", mong={"flex-wrap": "wrap", "gap": "16px"},
                        con="article.product-card", so_con=8)
        k.co_so_s11(".product-card", "Ở 390 px thẻ có kích thước cơ sở 100%", "100%", so=8)
        k.phan_tu_co_gian(".product-card", "Ở 390 px thẻ có hệ số giãn từ 1", so=8)
    k.quy_tac_khoi_s12(None, ".product-card", {"padding": Dem("12px"), "border": Vien("1px solid #d6dce5"), "border-radius": BoGoc("12px"),
                                               "background-color": TRANG},
                       "Quy tắc gốc .product-card: đệm 12px, viền 1px liền viền nhạt, bo góc 12px, nền trắng")
    k.khong_dat_thuoc_tinh(".product-card", ["width", "margin", "margin-top", "margin-right", "margin-bottom", "margin-left"],
                           "Thẻ không có bề rộng cố định, không có lề (khoảng cách là gap của lưới)",
                           "Bề rộng thẻ do kích thước cơ sở và hệ số giãn quyết định; khoảng cách giữa các thẻ là gap ở .product-grid.")
    k.quy_tac_khoi_s12(None, ".add-link", {"display": "block", "padding": Dem("10px 16px"), "border-radius": BoGoc("8px"), "font-weight": "700",
                                           "text-align": "center", "text-decoration": "none", "color": TRANG, "background-color": XANH},
                       "Quy tắc gốc .add-link: khối, đệm 10px 16px, bo góc 8px, 700, căn giữa, bỏ gạch chân, chữ trắng trên nền xanh điện")
    k.vung_cham_s12(".add-link", "Vùng chạm của tám nút Thêm vào giỏ cao từ 44 px (ước trên mã, 390 px)", cac_be_rong=(390,))
    k.tuong_phan_quy_tac(".add-link", 4.5, "Chữ nút Thêm vào giỏ đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")
    k.tuong_phan_quy_tac(".product-card p", 4.5, "Chữ trong thẻ sản phẩm đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

# ----- Phần 4 -----
if toi >= 4:
    k.nhom("Phần 4 - Khối @media (min-width: 768px): lề rộng hơn, lưới hai cột")
    k.uu_tien_dien_thoai_s11()
    k.diem_ngat_s11()
    k.khoi_sau_goc_s11()
    k.quy_tac_khoi_s12(768, ".site-header", {"padding": Dem("12px 32px")}, "Khối 768 px: .site-header đệm 12px 32px")
    k.quy_tac_khoi_s12(768, "main", {"padding": Dem("24px 32px")}, "Khối 768 px: main đệm 24px 32px")
    k.quy_tac_khoi_s12(768, ".product-card", {"flex-basis": "40%"}, "Khối 768 px: thẻ có kích thước cơ sở 40%")
    k.an_hien_s12(".filter-panel", {768: False}, "Ở 768 px khung lọc vẫn ẩn")
    k.uoc_so_moi_dong_s11(".product-grid", ".product-card", "Ước theo mã: 1, 2 thẻ mỗi dòng ở 390, 768 px",
                          {390: (358, 1), 768: (704, 2)})
    with k.be_rong(768):
        k.hop_linh_hoat(".site-header", "Ở 768 px phần đầu trang vẫn xếp dọc (điều hướng dàn ngang từ 1024 px)", mong={"flex-direction": "column"})

# ----- Phần 5 -----
if toi >= 5:
    k.nhom("Phần 5 - Khối @media (min-width: 1024px): điều hướng ngang, khung lọc, lưới bốn cột")
    k.co_khoi_s11("Đúng hai khối @media: (min-width: 768px) và (min-width: 1024px)", (768, 1024))
    k.uu_tien_dien_thoai_s11(it_nhat=2)
    k.thu_tu_truy_van_s11()
    k.quy_tac_khoi_s12(1024, ".site-header", {"flex-direction": "row", "justify-content": "space-between", "align-items": "center"},
                       "Khối 1024 px: .site-header xếp hàng ngang, space-between, căn giữa dọc")
    k.quy_tac_khoi_s12(1024, ".main-nav ul", {"flex-direction": "row", "gap": "8px"}, "Khối 1024 px: .main-nav ul xếp hàng ngang, gap 8px")
    k.quy_tac_khoi_s12(1024, ".page-layout", {"display": "flex", "align-items": "flex-start", "gap": "32px"},
                       "Khối 1024 px: .page-layout flex, căn đầu theo chiều dọc, gap 32px")
    k.quy_tac_khoi_s12(1024, ".filter-panel", {"display": "block", "flex": "0 0 220px"},
                       "Khối 1024 px: .filter-panel hiện (display: block), không giãn, không co, cơ sở 220px")
    k.quy_tac_khoi_s12(1024, ".products", {"flex": ("1", "1 1 0%", "1 1 0", "1 1 0px")}, "Khối 1024 px: .products giãn lấp phần còn lại (flex: 1)")
    k.quy_tac_khoi_s12(1024, ".product-card", {"flex-basis": "20%"}, "Khối 1024 px: thẻ có kích thước cơ sở 20%")
    k.an_hien_s12(".filter-panel", {390: False, 768: False, 1024: True, 1280: True}, "Khung lọc ẩn ở 390, 768 px; hiện ở 1024, 1280 px")
    for w in (1024, 1280):
        with k.be_rong(w):
            k.hop_linh_hoat(".site-header", f"Ở {w} px phần đầu trang xếp hàng ngang: logo trái, menu, giỏ hàng phải, căn giữa dọc",
                            mong={"flex-direction": "row", "justify-content": "space-between", "align-items": "center"},
                            con=("a.logo", "nav.main-nav", "a.cart-link"), so_con=3)
            k.hop_linh_hoat(".page-layout", f"Ở {w} px vùng nội dung là hộp linh hoạt hai con: khung lọc, mục sản phẩm",
                            con=("aside.filter-panel", "section.products"), so_con=2)
    k.uoc_so_moi_dong_s11(".product-grid", ".product-card", "Ước theo mã: 1, 2, 4, 4 thẻ mỗi dòng ở 390, 768, 1024, 1280 px",
                          {390: (358, 1), 768: (704, 2), 1024: (708, 4), 1280: (964, 4)})
    for w in BON:
        with k.be_rong(w):
            k.phan_tu_co_gian(".product-card", f"Ở {w} px thẻ có hệ số giãn từ 1 (dòng lấp kín bề ngang)", so=8)
    for chon, ten in ((".main-nav a", "bốn liên kết menu"), (".cart-link", "nút Giỏ hàng"), (".add-link", "tám nút Thêm vào giỏ")):
        k.vung_cham_s12(chon, f"Vùng chạm của {ten} cao từ 44 px ở cả bốn bề rộng (ước trên mã)")

# ----- Quy tắc chung, phần nào cũng kiểm -----
k.nhom("Quy tắc chung (phần nào cũng kiểm)")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.khong_css_trong_trang()
k.head_dung_cho()
k.mot_main()
k.dan_y([(1, "Phụ kiện máy tính cho sinh viên, giao tận phòng"), (2, "Lọc sản phẩm"), (2, "Sản phẩm bán chạy")]
        + [(3, t) for t in ("Chuột không dây Gõ Êm", "Bàn phím cơ 87 phím", "Tai nghe chụp tai có mic", "Giá đỡ laptop nhôm",
                            "Đế tản nhiệt hai quạt", "Bộ chia cổng USB-C 5 trong 1", "Lót chuột cỡ lớn", "Túi chống sốc laptop 14 inch")]
        + [(2, "Khuyến mãi"), (2, "Bảo hành"), (2, "Liên hệ")])
k.co_lop("product-card", "Trang giữ đủ 8 thẻ sản phẩm (article.product-card)", the="article", so=8)
k.co_lop("filter-panel", "Trang giữ khung lọc (aside.filter-panel)", the="aside")
k.thu_tu_noi_dung(["Góc Phím Chuột", "Sản phẩm", "Giỏ hàng (0)", "Phụ kiện máy tính cho sinh viên", "Lọc sản phẩm", "Loại hàng", "Mức giá",
                   "Sắp xếp", "Chuột không dây Gõ Êm", "159.000 đồng", "Thêm vào giỏ", "Túi chống sốc laptop 14 inch", "149.000 đồng",
                   "Giảm 10%", "bảo hành 6 tháng", "0934 567 890", "Giá đã gồm thuế"],
                  "Nội dung của trang giữ nguyên, đúng thứ tự")
k.section_co_tieu_de()
k.lien_ket_trong_trang()
k.moi_anh_va_lien_ket()
k.kiem_tep_css_s12()

dat = k.ket_luan(thoat=False)
if toi < 5:
    pass
sys.exit(0 if dat else 1)
