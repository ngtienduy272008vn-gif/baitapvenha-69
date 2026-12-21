"""Bài tập Session 07 - kiểm dự án "Tiệm In Mực Tím" (index.html, css/style.css, images/) theo từng phần.

    python kiem_tra.py 1          kiểm phần 1
    python kiem_tra.py 4          kiểm từ phần 1 đến phần 4
    python kiem_tra.py            kiểm đúng phần của bài này (như gõ 3)
    python kiem_tra.py nang-cao   kiểm cả sáu phần cùng phần Nâng cao

Mặc định kiểm thư mục dự án starter/ (trang starter/index.html, tệp starter/css/style.css). Kiểm dự án khác: thêm đường
dẫn tới trang vào cuối lệnh, ví dụ  python kiem_tra.py 4 duong/dan/index.html
"""
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(GOC / ("tools" if (GOC / "tools").is_dir() else "cong_cu")))
try:
    from kiem_css import BaiKiemCss, BoGoc, DanhSachPhong, Dem, Vien
except ImportError:
    sys.exit("Không thấy tools/kiem_css.py và kiem_html.py. Giữ nguyên thư mục tools nằm cạnh thư mục practice-lab.")

# ----- đọc số phần ở đầu lệnh -----
CAC_CHANG = ("1", "2", "3", "4", "5", "6", "nang-cao")
doi_so = sys.argv[1:]
chang = "3"  # mặc định: phần của bài này
if doi_so and doi_so[0] in CAC_CHANG:
    chang = doi_so.pop(0)
elif doi_so and not doi_so[0].lower().endswith((".html", ".htm")):
    sys.exit(f"Không hiểu \"{doi_so[0]}\". Sau kiem_tra.py ghi một trong: 1, 2, 3, 4, 5, 6, nang-cao.")
sys.argv[1:] = doi_so
nang_cao = chang == "nang-cao"
toi = 6 if nang_cao else int(chang)

k = BaiKiemCss(__file__, "Bài tập Session 07, " + ("phần 1 đến 6 và phần Nâng cao" if nang_cao else "phần 1" if toi == 1 else f"phần 1 đến {toi}"))

# ----- bản thiết kế (design-handoff/thiet_ke.md) -----
TIEU_DE_TRANG = "Tiệm In Mực Tím - In tài liệu cho sinh viên"
TIEU_DE_LON = "In giáo trình, đồ án lấy ngay trong 15 phút"
NEN, CHU, TIM, TRANG, TIM_NHAT, VANG, CHU_VANG, NEN_TRICH, CHU_PHU = (
    "#faf7fc", "#2a2433", "#4b2a75", "#ffffff", "#e7dcf4", "#ffc845", "#2a1846", "#f1eaf8", "#5d5666")
PHONG_THAN = DanhSachPhong("Source Sans 3", "sans-serif")
PHONG_TIEU_DE = DanhSachPhong("Montserrat", "sans-serif")

# ----- Phần 1 -----
k.nhom("Phần 1 - Khởi tạo dự án")
k.co_tep("css/style.css", "Có thư mục css chứa tệp style.css")
k.co_tep("images/quay-in.png", "Có thư mục images chứa ảnh quay-in.png", "Chép ảnh từ design-handoff/ vào images/.")
k.ten_tep_du_an()
k.bo_khung(tieu_de=TIEU_DE_TRANG)

# ----- Phần 2 -----
DAN_Y = [(1, TIEU_DE_LON), (2, "Dịch vụ")]
if nang_cao:
    DAN_Y.append((2, "Bảng giá"))
DAN_Y += [(2, "Khách nói gì"), (2, "Liên hệ")]
LIEN_KET_NAV = [("Dịch vụ", "#dich-vu"), ("Khách nói gì", "#nhan-xet"), ("Liên hệ", "#lien-he")]
if nang_cao:
    LIEN_KET_NAV.insert(1, ("Bảng giá", "#bang-gia"))
if toi >= 2:
    k.nhom("Phần 2 - Nối tệp CSS, khung trang và tên lớp")
    k.lien_ket_css()
    k.quy_tac("body", {"background-color": NEN}, f"Quy tắc thử: body có nền {NEN} (thấy được là tệp CSS đã nối)")
    k.vung("header", "Phần đầu trang (header) ngay trong body, chứa thanh điều hướng", chua=("nav",))
    k.nav_co_lien_ket(f"Thanh điều hướng có {len(LIEN_KET_NAV)} liên kết tới các mục", so_it_nhat=len(LIEN_KET_NAV), cac_lien_ket=LIEN_KET_NAV)
    k.mot_main()
    k.vung("footer", "Chân trang (footer) ngay trong body")
    k.thu_tu_vung(["header", "main", "footer"], "Các vùng theo thứ tự: header, main, footer")
    k.dan_y(DAN_Y)
    k.co_lop("site-name", "Tên tiệm là đoạn văn mang lớp site-name", the="p", chua_chu="Tiệm In Mực Tím")
    k.co_lop("hero", "Khối tiêu đề lớn là section mang lớp hero", the="section")
    k.co_lop("hero-title", "Tiêu đề lớn là h1 mang lớp hero-title", the="h1")
    k.co_lop("hero-subtitle", "Câu dẫn là đoạn văn mang lớp hero-subtitle", the="p", chua_chu="Gửi tệp trước khi tới")
    k.bien_the("btn", ["btn-primary", "btn-secondary"], "Bốn nút: mỗi nút mang lớp btn và đúng một biến thể (2 nút chính, 2 nút phụ)",
               so_it_nhat={"btn-primary": 2, "btn-secondary": 2})
    k.co_phan_tu(".hero a.btn", 2, "Hai nút nằm trong khối tiêu đề lớn")
    k.thuoc_muc("Liên hệ", "a", "Hai nút còn lại nằm trong mục Liên hệ", so=2)
    k.anh("images/quay-in.png", "Ảnh quầy in", goc=(640, 400), rong=320)
    k.danh_sach("ul", ["In đen trắng và in màu khổ A4, A3.", "Đóng gáy lò xo, đóng bìa cứng cho đồ án.", "Ép plastic thẻ sinh viên.",
                       "Scan tài liệu, gửi lại qua thư điện tử."], "Bốn dịch vụ là danh sách không thứ tự")
    k.co_lop("quote-card", "Câu trích là blockquote mang lớp quote-card", the="blockquote", so=2 if nang_cao else 1)
    k.thuoc_muc("Khách nói gì", "blockquote", "Câu trích nằm trong mục Khách nói gì")
    k.co_lop("quote-author", "Dòng tác giả là đoạn văn mang lớp quote-author", the="p", so=2 if nang_cao else 1)
    k.khong_nam_trong("quote-author", "blockquote", "Dòng tác giả đứng ngoài blockquote, ngay sau nó",
                      "theo chuẩn HTML, phần ghi nguồn đặt bên ngoài câu trích.")
    k.noi_dung("Tiệm In Mực Tím nhận tệp PDF, Word và ảnh. Bản in giữ tại quầy trong 7 ngày.", "p", "Câu chân trang là đoạn văn trong footer", trong="footer")
    k.ten_lop_quy_uoc()

# ----- Phần 3 -----
if toi >= 3:
    k.nhom("Phần 3 - Bộ nhận diện: màu và phông")
    k.google_fonts({"Montserrat": [700], "Source Sans 3": [400, 700]}, "Nhúng Google Fonts: Montserrat 700; Source Sans 3 400, 700; có kết nối trước",
                   preconnect=True)
    k.thu_tu_link("https://fonts.googleapis.com/css2", "css/style.css", "Thẻ link nhúng phông đứng trước thẻ link nối css/style.css")
    k.quy_tac("body", {"font-family": PHONG_THAN, "font-size": "16px", "line-height": "1.6", "color": CHU, "background-color": NEN},
              "Thân trang: Source Sans 3 16px, dòng cao 1.6, chữ chính, nền trang")
    k.quy_tac(".site-name", {"font-family": PHONG_TIEU_DE, "font-size": "20px", "font-weight": "700", "color": TIM},
              "Tên tiệm: Montserrat 20px, 700, tím mực")
    k.quy_tac("nav a", {"font-weight": "700", "text-decoration": "none", "color": TIM}, "Liên kết điều hướng: 700, bỏ gạch chân, tím mực")
    k.quy_tac("h2", {"font-family": PHONG_TIEU_DE, "font-size": "24px", "color": TIM}, "Tiêu đề mục: Montserrat 24px, tím mực")
    k.quy_tac(("footer", "footer p"), {"font-size": "14px", "color": CHU_PHU}, "Chân trang: 14px, chữ phụ")
    k.phong_dung_ma_nhung()
    k.phong_co_du_phong()
    k.mau_hex()

# ----- Phần 4 -----
if toi >= 4:
    k.nhom("Phần 4 - Khối tiêu đề lớn (hero)")
    k.quy_tac(".hero", {"padding": Dem("40px 24px"), "border-radius": BoGoc("16px"), "text-align": "center", "background-color": TIM},
              "Quy tắc .hero: đệm 40px 24px, bo góc 16px, căn giữa, nền tím mực")
    k.quy_tac(".hero-title", {"font-family": PHONG_TIEU_DE, "font-size": "32px", "line-height": "1.25", "color": TRANG},
              "Quy tắc .hero-title: Montserrat 32px, dòng cao 1.25, chữ trắng")
    k.quy_tac(".hero-subtitle", {"font-size": "18px", "color": TIM_NHAT}, "Quy tắc .hero-subtitle: 18px, tím nhạt")
    k.kieu_thang("h1.hero-title", {"color": TRANG, "font-size": "32px"}, "Tiêu đề lớn: quy tắc thắng cho chữ trắng 32px")
    k.tuong_phan_quy_tac(".hero-subtitle", 4.5, "Câu dẫn trên nền tím đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

# ----- Phần 5 -----
if toi >= 5:
    k.nhom("Phần 5 - Nút chính và nút phụ")
    k.quy_tac(".btn", {"padding": Dem("10px 22px"), "border-radius": BoGoc("8px"), "font-weight": "700", "text-decoration": "none"},
              "Quy tắc .btn: đệm 10px 22px, bo góc 8px, 700, bỏ gạch chân")
    k.quy_tac(".btn-primary", {"border": Vien("2px solid #ffc845"), "color": CHU_VANG, "background-color": VANG},
              "Quy tắc .btn-primary: viền 2px liền vàng, chữ tím than, nền vàng")
    k.quy_tac(".btn-secondary", {"border": Vien("2px solid #4b2a75"), "color": TIM, "background-color": TRANG},
              "Quy tắc .btn-secondary: viền 2px liền tím mực, chữ tím mực, nền trắng")
    CHUNG = {"padding": Dem("10px 22px"), "border-radius": BoGoc("8px"), "font-weight": "700", "text-decoration": "none"}
    k.kieu_thang("a.btn-primary", dict(CHUNG, border=Vien("2px solid #ffc845"), color=CHU_VANG, **{"background-color": VANG}),
                 "Hai nút chính: quy tắc thắng đúng bản thiết kế ở cả hai nơi", so=2)
    k.kieu_thang("a.btn-secondary", dict(CHUNG, border=Vien("2px solid #4b2a75"), color=TIM, **{"background-color": TRANG}),
                 "Hai nút phụ: quy tắc thắng đúng bản thiết kế ở cả hai nơi", so=2)
    k.tuong_phan_quy_tac("a.btn", 4.5, "Chữ trên mọi nút đạt tương phản từ 4,5 : 1 (ước lượng trên mã)")

# ----- Phần 6 -----
if toi >= 6:
    k.nhom("Phần 6 - Khối trích dẫn")
    k.quy_tac(".quote-card", {"padding": Dem("16px 24px"), "border-left": Vien("6px solid #4b2a75"), "border-radius": BoGoc("8px"),
                              "font-size": "20px", "line-height": "1.5", "background-color": NEN_TRICH},
              "Quy tắc .quote-card: đệm 16px 24px, viền trái 6px liền tím mực, bo góc 8px, 20px, dòng cao 1.5, nền trích dẫn")
    k.quy_tac(".quote-author", {"padding": Dem("0 40px"), "font-size": "15px", "font-weight": "700", "text-align": "right", "color": CHU_PHU},
              "Quy tắc .quote-author: đệm 0 40px, 15px, 700, căn phải, chữ phụ")
    k.kieu_thang("blockquote.quote-card p", {"font-size": "20px", "line-height": "1.5"}, "Câu trích hiện cỡ 20px, dòng cao 1.5 (không bị quy tắc khác đè)",
                 so=2 if nang_cao else 1)

# ----- Phần Nâng cao -----
if nang_cao:
    k.nhom("Phần Nâng cao - Bảng giá, câu trích thứ hai")
    k.noi_dung("Bảng giá", "h2", "Mục Bảng giá là một section có tiêu đề", trong="section")
    k.bang("Bảng giá", dau=[["#Dịch vụ", "#Giá"]],
           than=[["In đen trắng A4, một mặt", "500 đồng"], ["In màu A4, một mặt", "3.000 đồng"],
                 ["Đóng gáy lò xo", "10.000 đồng"], ["Ép plastic thẻ sinh viên", "5.000 đồng"]])
    k.thuoc_muc("Bảng giá", "table", "Bảng giá nằm trong mục Bảng giá")
    k.co_lop("price-table", "Bảng giá mang lớp price-table", the="table")
    k.co_lop("price", "Bốn ô giá mang lớp price", the="td", so=4)
    k.quy_tac(".price-table th", {"padding": Dem("8px 12px"), "text-align": "left", "color": TRANG, "background-color": TIM},
              "Quy tắc .price-table th: đệm 8px 12px, căn trái, chữ trắng, nền tím mực")
    k.quy_tac(".price-table td", {"padding": Dem("8px 12px"), "background-color": TRANG}, "Quy tắc .price-table td: đệm 8px 12px, nền trắng")
    k.quy_tac(".price", {"font-weight": "700", "color": TIM}, "Quy tắc .price: 700, tím mực")
    k.kieu_thang("td.price", {"font-weight": "700", "color": TIM}, "Bốn ô giá: quy tắc thắng cho 700, tím mực", so=4)
    k.thu_tu_noi_dung(["Tối trước hạn nộp đồ án", "Lã Minh Khuê", "Quầy có sẵn máy tính", "Đinh Gia Hân"],
                      "Hai câu trích, mỗi câu kèm dòng tác giả, đúng thứ tự")

# ----- Quy tắc chung, phần nào cũng kiểm -----
k.nhom("Quy tắc chung (phần nào cũng kiểm)")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.khong_css_trong_trang()
if toi >= 2:
    k.head_dung_cho()
    k.section_co_tieu_de()
    k.lien_ket_trong_trang()
    k.moi_anh_va_lien_ket()
    k.moi_bang()
    k.kiem_tep_css_s06()

dat = k.ket_luan(thoat=False)
if not nang_cao and toi < 6:
    pass
sys.exit(0 if dat else 1)
