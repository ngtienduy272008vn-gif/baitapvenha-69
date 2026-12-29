"""kiem_css.py - phần kiểm CSS cho bài tập IT-104, thêm ở Session 05 (CSS cơ bản: cú pháp, định dạng, bộ chọn, Google Fonts).

Mô-đun này đứng cạnh kiem_html.py và KHÔNG sửa kiem_html.py: lớp BaiKiemCss kế thừa BaiKiem (mọi hàm kiểm HTML cũ
giữ nguyên hành vi) và thêm các hàm kiểm tệp CSS ngoài, thẻ link, mã nhúng Google Fonts.

Session 06 (buổi thực hành) thêm, không đổi hành vi hàm cũ: gia_tri_hop_le_s06, pham_vi_s06, kiem_tep_css_s06 (cho phép padding,
border, border-left, border-radius ở dạng đơn giản), ten_tep_du_an, ten_lop_quy_uoc, bien_the, khong_nam_trong, co_phan_tu, gia_tri_thang, kieu_thang
(quy tắc nào thắng theo độ ưu tiên, thứ tự viết, kế thừa: tính trên mã đã viết), tuong_phan_quy_tac; ở mức mô-đun:
kiem_gia_tri_s06, pham_vi_gia_tri_s06, do_uu_tien, khop_phan_tu và ba lớp giá trị mong đợi Dem, Vien, BoGoc.

Session 10 (buổi thực hành: bố cục Flexbox) thêm ở cuối tệp, không đổi hành vi hàm cũ: gia_tri_hop_le_s10, pham_vi_s10,
kiem_tep_css_s10 (phạm vi tới Session 09: mô hình hộp, định vị, đơn vị tương đối, box-shadow, Flexbox), gia_tri_thang_s10,
gia_tri_flex_s10, gia_tri_gap_s10, kieu_thang_s10, hop_linh_hoat (display: flex đúng phần tử cha, thuộc tính của hộp, số con
trực tiếp), phan_tu_co_gian (hệ số giãn, kích thước cơ sở), khong_dat_thuoc_tinh; ở mức mô-đun: kiem_gia_tri_s10,
pham_vi_gia_tri_s10, px_s10.

Chỉ dùng thư viện chuẩn của Python (từ bản 3.10). Sinh viên chạy kiem_tra.py của từng bài:  python kiem_tra.py

Công cụ đọc tệp CSS ĐÚNG NHƯ ĐÃ VIẾT (bỏ chú thích, tách quy tắc, bộ chọn, khai báo) và so giá trị theo nghĩa:
#1F4E78, #1f4e78 và rgb(31, 78, 120) là cùng một màu; #fff và #ffffff là một; bold và 700 là một.
Công cụ KHÔNG dựng trang như trình duyệt nên không biết:
- màu, cỡ chữ cuối cùng của một phần tử (kiểu tính toán) khi nhiều quy tắc cùng nhắm phần tử đó;
- quy tắc nào thắng theo độ ưu tiên và thứ tự viết (từ Session 06, kieu_thang ước lượng điều này trên mã đã viết);
- phông nào thật sự được dùng để vẽ chữ, tệp phông nào được tải về.
Những điều đó xem bằng DevTools của trình duyệt (F12, thẻ Elements, ngăn Styles và Computed, mục Rendered Fonts; thẻ Network).
"""
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from kiem_html import BaiKiem, Trang, chuan

TEP_CSS_MAC_DINH = "css/style.css"

# ----- phạm vi Session 05 -----
THUOC_TINH_DA_HOC_S05 = ("color", "background-color", "font-family", "font-size", "font-weight", "font-style",
                         "line-height", "text-align", "text-decoration", "text-transform")
# thuộc tính có thật nhưng chưa học (để báo đúng: "chưa học" thay vì "không có thuộc tính này")
THUOC_TINH_CHUA_HOC_S05 = {
    "margin", "margin-top", "margin-right", "margin-bottom", "margin-left", "padding", "padding-top", "padding-right",
    "padding-bottom", "padding-left", "border", "border-top", "border-right", "border-bottom", "border-left", "border-color",
    "border-style", "border-width", "border-radius", "width", "height", "min-width", "max-width", "min-height", "max-height",
    "box-sizing", "display", "position", "top", "right", "bottom", "left", "z-index", "float", "clear", "overflow",
    "flex", "flex-direction", "flex-wrap", "justify-content", "align-items", "align-content", "gap", "grid",
    "grid-template-columns", "grid-template-rows", "background", "background-image", "background-position",
    "background-size", "background-repeat", "font", "font-variant", "letter-spacing", "word-spacing", "white-space",
    "text-indent", "text-shadow", "box-shadow", "opacity", "visibility", "transition", "transform", "animation",
    "cursor", "list-style", "list-style-type", "outline", "vertical-align", "text-decoration-line",
    "text-decoration-color", "text-decoration-style", "text-underline-offset", "content", "filter", "order",
}
DON_VI_CHUA_HOC = ("em", "rem", "%", "vw", "vh", "vmin", "vmax", "pt", "pc", "cm", "mm", "in", "ex", "ch")
HO_PHONG_CHUNG = ("serif", "sans-serif", "monospace", "cursive", "fantasy", "system-ui", "ui-serif", "ui-sans-serif",
                  "ui-monospace", "math", "emoji")
PHONG_CO_SAN = ("arial", "georgia", "times new roman", "verdana", "tahoma", "trebuchet ms", "courier new", "segoe ui",
                "helvetica", "times", "courier", "calibri", "cambria", "consolas", "palatino linotype", "garamond")
TU_KHOA_CHUNG = ("inherit", "initial", "unset", "revert", "revert-layer")
GIA_TRI_HOP_LE = {
    "font-style": ("normal", "italic", "oblique"),
    "text-align": ("left", "right", "center", "justify", "start", "end"),
    "text-transform": ("none", "uppercase", "lowercase", "capitalize"),
}
CO_CHU_TU_KHOA = ("xx-small", "x-small", "small", "medium", "large", "x-large", "xx-large", "xxx-large", "smaller", "larger")
TEN_THE_HTML = set("""html head body title meta link style script noscript template base header nav main section article aside
footer h1 h2 h3 h4 h5 h6 hgroup p br hr ul ol li dl dt dd a img picture source figure figcaption table caption colgroup col
thead tbody tfoot tr th td blockquote q cite em strong b i u s small mark span div pre code kbd samp var sub sup abbr time
address del ins form input button select option optgroup textarea label fieldset legend datalist output progress meter
details summary dialog iframe video audio track embed object canvas svg map area wbr data bdi bdo ruby rt rp search menu""".split())

MAU_CO_TEN = dict(zip(*[iter("""aliceblue f0f8ff antiquewhite faebd7 aqua 00ffff aquamarine 7fffd4 azure f0ffff beige f5f5dc
bisque ffe4c4 black 000000 blanchedalmond ffebcd blue 0000ff blueviolet 8a2be2 brown a52a2a burlywood deb887 cadetblue 5f9ea0
chartreuse 7fff00 chocolate d2691e coral ff7f50 cornflowerblue 6495ed cornsilk fff8dc crimson dc143c cyan 00ffff darkblue 00008b
darkcyan 008b8b darkgoldenrod b8860b darkgray a9a9a9 darkgreen 006400 darkgrey a9a9a9 darkkhaki bdb76b darkmagenta 8b008b
darkolivegreen 556b2f darkorange ff8c00 darkorchid 9932cc darkred 8b0000 darksalmon e9967a darkseagreen 8fbc8f
darkslateblue 483d8b darkslategray 2f4f4f darkslategrey 2f4f4f darkturquoise 00ced1 darkviolet 9400d3 deeppink ff1493
deepskyblue 00bfff dimgray 696969 dimgrey 696969 dodgerblue 1e90ff firebrick b22222 floralwhite fffaf0 forestgreen 228b22
fuchsia ff00ff gainsboro dcdcdc ghostwhite f8f8ff gold ffd700 goldenrod daa520 gray 808080 green 008000 greenyellow adff2f
grey 808080 honeydew f0fff0 hotpink ff69b4 indianred cd5c5c indigo 4b0082 ivory fffff0 khaki f0e68c lavender e6e6fa
lavenderblush fff0f5 lawngreen 7cfc00 lemonchiffon fffacd lightblue add8e6 lightcoral f08080 lightcyan e0ffff
lightgoldenrodyellow fafad2 lightgray d3d3d3 lightgreen 90ee90 lightgrey d3d3d3 lightpink ffb6c1 lightsalmon ffa07a
lightseagreen 20b2aa lightskyblue 87cefa lightslategray 778899 lightslategrey 778899 lightsteelblue b0c4de lightyellow ffffe0
lime 00ff00 limegreen 32cd32 linen faf0e6 magenta ff00ff maroon 800000 mediumaquamarine 66cdaa mediumblue 0000cd
mediumorchid ba55d3 mediumpurple 9370db mediumseagreen 3cb371 mediumslateblue 7b68ee mediumspringgreen 00fa9a
mediumturquoise 48d1cc mediumvioletred c71585 midnightblue 191970 mintcream f5fffa mistyrose ffe4e1 moccasin ffe4b5
navajowhite ffdead navy 000080 oldlace fdf5e6 olive 808000 olivedrab 6b8e23 orange ffa500 orangered ff4500 orchid da70d6
palegoldenrod eee8aa palegreen 98fb98 paleturquoise afeeee palevioletred db7093 papayawhip ffefd5 peachpuff ffdab9 peru cd853f
pink ffc0cb plum dda0dd powderblue b0e0e6 purple 800080 rebeccapurple 663399 red ff0000 rosybrown bc8f8f royalblue 4169e1
saddlebrown 8b4513 salmon fa8072 sandybrown f4a460 seagreen 2e8b57 seashell fff5ee sienna a0522d silver c0c0c0 skyblue 87ceeb
slateblue 6a5acd slategray 708090 slategrey 708090 snow fffafa springgreen 00ff7f steelblue 4682b4 tan d2b48c teal 008080
thistle d8bfd8 tomato ff6347 turquoise 40e0d0 violet ee82ee wheat f5deb3 white ffffff whitesmoke f5f5f5 yellow ffff00
yellowgreen 9acd32""".split())] * 2))
THUOC_TINH_MAU = ("color", "background-color")


# ======================================================================
# Đọc tệp CSS
# ======================================================================
class KhaiBao:
    """Một khai báo  thuộc tính: giá trị;  như đã viết."""

    def __init__(self, thuoc_tinh, gia_tri, dong, quan_trong=False, co_cham_phay=True):
        self.thuoc_tinh = thuoc_tinh
        self.gia_tri = gia_tri
        self.dong = dong
        self.quan_trong = quan_trong
        self.co_cham_phay = co_cham_phay

    def __repr__(self):
        return f"{self.thuoc_tinh}: {self.gia_tri}"


class QuyTac:
    """Một quy tắc (bộ chọn + khối khai báo) hoặc một lệnh @ (at-rule)."""

    def __init__(self, bo_chon_tho, dong, khai_bao=None, lenh_at=None):
        self.bo_chon_tho = chuan(bo_chon_tho)
        self.dong = dong
        self.khai_bao = khai_bao or []
        self.lenh_at = lenh_at          # tên lệnh @ (import, media...) hoặc None
        self.cac_bo_chon = [] if lenh_at else [chuan_bo_chon(b) for b in tach_cap_dau(bo_chon_tho, ",")]

    def ten_goi(self):
        return f"quy tắc \"{self.bo_chon_tho}\" ở dòng {self.dong}"


def chuan_bo_chon(bo_chon):
    """Dạng chuẩn để so: gộp khoảng trắng, dấu > có đúng một khoảng trắng hai bên."""
    s = re.sub(r"\s*>\s*", " > ", bo_chon.strip())
    return re.sub(r"\s+", " ", s).strip()


def tach_cap_dau(chuoi, dau):
    """Tách `chuoi` theo ký tự `dau`, bỏ qua dấu nằm trong ngoặc tròn, ngoặc vuông hoặc trong chuỗi."""
    manh, sau, sau_ngoac, nhay = [], [], 0, None
    for ch in chuoi:
        if nhay:
            sau.append(ch)
            if ch == nhay:
                nhay = None
            continue
        if ch in "'\"":
            nhay = ch
        elif ch in "([":
            sau_ngoac += 1
        elif ch in ")]":
            sau_ngoac = max(0, sau_ngoac - 1)
        elif ch == dau and sau_ngoac == 0:
            manh.append("".join(sau))
            sau = []
            continue
        sau.append(ch)
    manh.append("".join(sau))
    return manh


class TepCss:
    """Tệp CSS đã đọc: danh sách quy tắc và các lỗi cú pháp tìm thấy (dòng, mô tả)."""

    def __init__(self, duong_dan):
        self.duong_dan = Path(duong_dan)
        du_lieu = self.duong_dan.read_bytes()
        self.loi_ma_hoa = None
        try:
            self.nguon = du_lieu.decode("utf-8-sig")
        except UnicodeDecodeError:
            self.loi_ma_hoa = "Tệp CSS không lưu bằng bảng mã UTF-8."
            self.nguon = du_lieu.decode("utf-8", errors="replace")
        self.loi = []          # (dòng, mô tả) lỗi cú pháp
        self.quy_tac = []      # QuyTac theo thứ tự trong tệp (cả lệnh @)
        self._doc()

    # ---- bỏ chú thích, giữ nguyên số dòng ----
    def _bo_chu_thich(self, s):
        ra, i = [], 0
        while True:
            j = s.find("/*", i)
            if j < 0:
                ra.append(s[i:])
                break
            k = s.find("*/", j + 2)
            ra.append(s[i:j])
            if k < 0:
                self.loi.append((s.count("\n", 0, j) + 1, "Chú thích mở bằng /* nhưng không có */ để đóng; phần sau đó bị bỏ qua."))
                ra.append(re.sub(r"[^\n]", " ", s[j:]))
                break
            ra.append(re.sub(r"[^\n]", " ", s[j:k + 2]))
            i = k + 2
        return "".join(ra)

    def _doc(self):
        s = self._bo_chu_thich(self.nguon)
        self.da_bo_chu_thich = s
        dong_cua = lambda vt: s.count("\n", 0, vt) + 1
        i, n, dau = 0, len(s), 0
        while i < n:
            ch = s[i]
            if ch in "'\"":
                k = s.find(ch, i + 1)
                i = n if k < 0 else k + 1
                continue
            if ch == ";":
                doan = s[dau:i]
                if doan.strip():
                    vt = dau + len(doan) - len(doan.lstrip())
                    if doan.strip().startswith("@"):
                        ten = re.match(r"@([a-zA-Z-]+)", doan.strip())
                        self.quy_tac.append(QuyTac(doan.strip(), dong_cua(vt), lenh_at=(ten.group(1).lower() if ten else "?")))
                    else:
                        self.loi.append((dong_cua(vt), f"\"{chuan(doan)[:40]}\" nằm ngoài mọi khối {{ }}: khai báo phải đặt trong khối của một quy tắc."))
                dau = i + 1
            elif ch == "{":
                truoc = s[dau:i]
                vt = dau + len(truoc) - len(truoc.lstrip())
                dong_qt = dong_cua(vt if truoc.strip() else i)
                ket, het = self._tim_dong_khoi(s, i)
                if truoc.strip().startswith("@"):
                    ten = re.match(r"@([a-zA-Z-]+)", truoc.strip())
                    self.quy_tac.append(QuyTac(truoc.strip(), dong_qt, lenh_at=(ten.group(1).lower() if ten else "?")))
                    if not het:
                        self.loi.append((dong_qt, f"Khối của \"{chuan(truoc)[:30]}\" chưa có dấu }} đóng."))
                    i = ket + 1
                    dau = i
                    continue
                if not truoc.strip():
                    self.loi.append((dong_qt, "Có khối { } nhưng không có bộ chọn đứng trước."))
                # thân khối của quy tắc: tới dấu } đầu tiên, hoặc tới dấu { kế tiếp (thiếu } của quy tắc này)
                j, nhay = i + 1, None
                while j < n:
                    c = s[j]
                    if nhay:
                        if c == nhay:
                            nhay = None
                    elif c in "'\"":
                        nhay = c
                    elif c in "{}":
                        break
                    j += 1
                if j >= n or s[j] == "{":
                    if j >= n:
                        than = s[i + 1:]
                        self.loi.append((dong_qt, f"Khối của quy tắc \"{chuan(truoc)[:30]}\" (dòng {dong_qt}) chưa có dấu }} đóng."))
                        moc = n
                    else:
                        # phần cuối thân (sau dấu ; cuối cùng) là bộ chọn của quy tắc kế tiếp
                        than_tam = s[i + 1:j]
                        cat = than_tam.rfind(";")
                        # bộ chọn của quy tắc kế tiếp: dòng cuối trước dấu {, cộng các dòng liền trên kết thúc bằng dấu phẩy
                        cac_dong = than_tam[cat + 1:].split("\n")
                        so_dong_bc = 1
                        while so_dong_bc < len(cac_dong) and cac_dong[-1 - so_dong_bc].strip().endswith(","):
                            so_dong_bc += 1
                        if not cac_dong[-1].strip() and so_dong_bc < len(cac_dong):
                            so_dong_bc += 1
                        phan_than = "\n".join(cac_dong[:-so_dong_bc])
                        than = than_tam[:cat + 1] + (phan_than + "\n" if phan_than else "")
                        moc = i + 1 + len(than)
                        con_lai = s[moc:j]
                        dong_sau = dong_cua(moc + len(con_lai) - len(con_lai.lstrip()))
                        self.loi.append((dong_qt, f"Khối của quy tắc \"{chuan(truoc)[:30]}\" (dòng {dong_qt}) chưa có dấu }} đóng "
                                                  f"trước quy tắc ở dòng {dong_sau}."))
                    qt = QuyTac(truoc, dong_qt, self._doc_khai_bao(than, i + 1, s))
                    self.quy_tac.append(qt)
                    i = moc
                    dau = moc
                    continue
                qt = QuyTac(truoc, dong_qt, self._doc_khai_bao(s[i + 1:j], i + 1, s))
                self.quy_tac.append(qt)
                i = j + 1
                dau = i
                continue
            elif ch == "}":
                self.loi.append((dong_cua(i), "Dấu } thừa, không đóng khối nào."))
                dau = i + 1
            i += 1
        if s[dau:].strip():
            vt = dau + len(s[dau:]) - len(s[dau:].lstrip())
            doan = s[dau:].strip()
            if doan.startswith("@"):
                self.loi.append((dong_cua(vt), f"\"{doan[:40]}\" thiếu dấu chấm phẩy ở cuối."))
                ten = re.match(r"@([a-zA-Z-]+)", doan)
                self.quy_tac.append(QuyTac(doan, dong_cua(vt), lenh_at=(ten.group(1).lower() if ten else "?")))
            else:
                self.loi.append((dong_cua(vt), f"\"{doan[:40]}\" ở cuối tệp không thuộc quy tắc nào (thiếu {{ }}?)."))

    @staticmethod
    def _tim_dong_khoi(s, i):
        sau, j, nhay = 0, i, None
        while j < len(s):
            c = s[j]
            if nhay:
                if c == nhay:
                    nhay = None
            elif c in "'\"":
                nhay = c
            elif c == "{":
                sau += 1
            elif c == "}":
                sau -= 1
                if sau == 0:
                    return j, True
            j += 1
        return len(s) - 1, False

    def _doc_khai_bao(self, than, vt_dau, s):
        ds = []
        dong_cua = lambda vt: s.count("\n", 0, vt) + 1
        manh = tach_cap_dau(than, ";")
        vt = vt_dau
        for so, m in enumerate(manh):
            cuoi = so == len(manh) - 1
            if m.strip():
                vt_m = vt + len(m) - len(m.lstrip())
                dong = dong_cua(vt_m)
                hai_cham = tach_cap_dau(m, ":")
                if len(hai_cham) < 2:
                    self.loi.append((dong, f"\"{chuan(m)[:40]}\" không phải khai báo: thiếu dấu hai chấm giữa thuộc tính và giá trị."))
                else:
                    tt = hai_cham[0].strip().lower()
                    gt = ":".join(hai_cham[1:]).strip()
                    if not re.fullmatch(r"-?[a-z][a-z0-9-]*", tt):
                        self.loi.append((dong, f"Tên thuộc tính \"{hai_cham[0].strip()}\" không hợp lệ."))
                    # hai khai báo dính nhau vì thiếu dấu chấm phẩy:  color: red\n  font-size: 12px
                    dinh = re.search(r"\n\s*(-?[a-zA-Z][a-zA-Z-]*)\s*:", gt)
                    if dinh:
                        self.loi.append((dong, f"Thiếu dấu chấm phẩy sau \"{tt}: {chuan(gt[:dinh.start()])}\": "
                                               f"khai báo \"{dinh.group(1)}\" ở dòng sau bị dính vào, trình duyệt bỏ cả hai."))
                    if not gt:
                        self.loi.append((dong, f"Thuộc tính \"{tt}\" chưa có giá trị."))
                    quan_trong = bool(re.search(r"!\s*important\s*$", gt, re.I))
                    gt = re.sub(r"\s*!\s*important\s*$", "", gt, flags=re.I)
                    ds.append(KhaiBao(tt, chuan(gt), dong, quan_trong, co_cham_phay=not cuoi))
            vt += len(m) + 1
        return ds

    # ---- tiện ích ----
    def cac_quy_tac_kieu(self):
        """Các quy tắc có bộ chọn (không tính lệnh @)."""
        return [q for q in self.quy_tac if not q.lenh_at]

    def tat_ca_khai_bao(self):
        return [(q, k) for q in self.cac_quy_tac_kieu() for k in q.khai_bao]


# ======================================================================
# Giá trị theo nghĩa
# ======================================================================
def _so(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def doc_mau(gia_tri):
    """Đổi một giá trị màu CSS thành (đỏ, xanh lá, xanh dương, alpha) với kênh 0-255 là số nguyên, alpha 0-1.
    Trả về None nếu không phải màu hợp lệ. Đổi HSL như trình duyệt (làm tròn từng kênh)."""
    g = gia_tri.strip().lower()
    if g in MAU_CO_TEN:
        h = MAU_CO_TEN[g]
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)
    if g == "transparent":
        return (0, 0, 0, 0.0)
    m = re.fullmatch(r"#([0-9a-f]{3,8})", g)
    if m:
        h = m.group(1)
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        if len(h) not in (6, 8):
            return None
        a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), round(a, 3))
    m = re.fullmatch(r"(rgba?|hsla?)\((.*)\)", g)
    if not m:
        return None
    ham, than = m.group(1), m.group(2).strip()
    if "," in than:
        phan = [p.strip() for p in than.split(",")]
        alpha = phan[3] if len(phan) == 4 else None
        phan = phan[:3] if len(phan) in (3, 4) else None
    else:
        if "/" in than:
            truoc, alpha = [p.strip() for p in than.split("/", 1)]
        else:
            truoc, alpha = than, None
        phan = truoc.split()
        phan = phan if len(phan) == 3 else None
    if not phan:
        return None

    def doc_alpha(a):
        if a is None:
            return 1.0
        if a.endswith("%"):
            v = _so(a[:-1])
            return None if v is None else max(0.0, min(1.0, v / 100))
        v = _so(a)
        return None if v is None else max(0.0, min(1.0, v))

    a = doc_alpha(alpha)
    if a is None:
        return None
    if ham.startswith("rgb"):
        kenh = []
        for p in phan:
            if p.endswith("%"):
                v = _so(p[:-1])
                v = None if v is None else v * 255 / 100
            else:
                v = _so(p)
            if v is None:
                return None
            kenh.append(int(max(0, min(255, v)) + 0.5))
        return (kenh[0], kenh[1], kenh[2], round(a, 3))
    h = _so(phan[0][:-3] if phan[0].endswith("deg") else phan[0])
    s = _so(phan[1][:-1]) if phan[1].endswith("%") else None
    l = _so(phan[2][:-1]) if phan[2].endswith("%") else None
    if h is None or s is None or l is None:
        return None
    h, s, l = h % 360, max(0, min(100, s)) / 100, max(0, min(100, l)) / 100
    biet = s * min(l, 1 - l)

    def f(n):
        k = (n + h / 30) % 12
        return l - biet * max(-1, min(k - 3, 9 - k, 1))
    return (int(f(0) * 255 + 0.5), int(f(8) * 255 + 0.5), int(f(4) * 255 + 0.5), round(a, 3))


def ti_le_tuong_phan(chu, nen):
    """Tỷ lệ tương phản theo WCAG giữa hai màu đặc (chuỗi CSS hoặc bộ RGBA). None nếu không đọc được màu."""
    a = doc_mau(chu) if isinstance(chu, str) else chu
    b = doc_mau(nen) if isinstance(nen, str) else nen
    if not a or not b:
        return None

    def do_sang(m):
        k = [c / 255 for c in m[:3]]
        k = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in k]
        return 0.2126 * k[0] + 0.7152 * k[1] + 0.0722 * k[2]
    la, lb = do_sang(a), do_sang(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def ghi_mau(mau):
    r, g, b, a = mau
    return f"rgb({r}, {g}, {b})" if a == 1 else f"rgba({r}, {g}, {b}, {a:g})"


def tach_ho_phong(gia_tri):
    """'Be Vietnam Pro', Arial, sans-serif  ->  ['be vietnam pro', 'arial', 'sans-serif']"""
    ra = []
    for p in tach_cap_dau(gia_tri, ","):
        p = p.strip()
        if len(p) >= 2 and p[0] == p[-1] and p[0] in "'\"":
            p = p[1:-1]
        ra.append(re.sub(r"\s+", " ", p).strip().casefold())
    return ra


def _do_dam(g):
    g = g.strip().lower()
    return {"normal": 400.0, "bold": 700.0}.get(g, _so(g))


def cung_nghia(thuoc_tinh, thuc, mong):
    """So giá trị `thuc` (sinh viên viết) với `mong` (đề cần) theo nghĩa của thuộc tính."""
    if callable(mong):
        return bool(mong(thuc))
    if isinstance(mong, (tuple, list)):
        return any(cung_nghia(thuoc_tinh, thuc, m) for m in mong)
    a, b = chuan(thuc).lower(), chuan(str(mong)).lower()
    if a == b:
        return True
    if thuoc_tinh in THUOC_TINH_MAU:
        ma, mb = doc_mau(a), doc_mau(b)
        return ma is not None and ma == mb
    if thuoc_tinh == "font-weight":
        return _do_dam(a) is not None and _do_dam(a) == _do_dam(b)
    if thuoc_tinh == "font-family":
        return tach_ho_phong(a) == tach_ho_phong(b)
    if thuoc_tinh in ("font-size", "line-height"):
        ma, mb = re.fullmatch(r"([0-9]*\.?[0-9]+)([a-z%]*)", a), re.fullmatch(r"([0-9]*\.?[0-9]+)([a-z%]*)", b)
        return bool(ma and mb and float(ma.group(1)) == float(mb.group(1)) and ma.group(2) == mb.group(2))
    if thuoc_tinh == "text-decoration":
        return sorted(a.split()) == sorted(b.split())
    return False


class DanhSachPhong:
    """Giá trị mong đợi cho font-family: phông đầu danh sách là `dau`, cuối là họ chung `chung`,
    có ít nhất một phông có sẵn trên máy ở giữa (nếu `can_co_san`)."""

    def __init__(self, dau, chung, can_co_san=True):
        self.dau, self.chung, self.can_co_san = dau, chung, can_co_san

    def __call__(self, thuc):
        ds = tach_ho_phong(thuc)
        if not ds or ds[0] != self.dau.casefold() or ds[-1] != self.chung:
            return False
        return not self.can_co_san or any(p in PHONG_CO_SAN for p in ds[1:-1])

    def __str__(self):
        giua = ", <phông có sẵn>" if self.can_co_san else ""
        return f"'{self.dau}'{giua}, {self.chung}" if " " in self.dau else f"{self.dau}{giua}, {self.chung}"


class MoTa:
    """Giá trị mong đợi kiểm bằng hàm, kèm câu mô tả để in khi chưa đạt."""

    def __init__(self, ham, mo_ta):
        self.ham, self.mo_ta = ham, mo_ta

    def __call__(self, thuc):
        return self.ham(thuc)

    def __str__(self):
        return self.mo_ta


def kiem_gia_tri(thuoc_tinh, gia_tri):
    """Trả về mô tả lỗi nếu giá trị không hợp lệ với thuộc tính (những lỗi khiến trình duyệt bỏ cả khai báo), hoặc None."""
    g = gia_tri.strip()
    gl = g.lower()
    if not g or gl in TU_KHOA_CHUNG:
        return None
    if thuoc_tinh in THUOC_TINH_MAU:
        if gl == "currentcolor" or doc_mau(gl):
            return None
        if re.fullmatch(r"[0-9a-f]{3}|[0-9a-f]{6}", gl):
            return f"\"{g}\" thiếu dấu # ở đầu mã HEX"
        m = re.fullmatch(r"#([0-9a-z]*)", gl)
        if m:
            if re.search(r"[^0-9a-f]", m.group(1)):
                return f"\"{g}\" có ký tự ngoài 0-9, a-f"
            return f"\"{g}\" có {len(m.group(1))} chữ số; mã HEX cần 3 hoặc 6 chữ số"
        return f"\"{g}\" không phải mã màu hợp lệ"
    if thuoc_tinh == "font-size":
        if gl in CO_CHU_TU_KHOA:
            return None
        if re.fullmatch(r"[0-9]*\.?[0-9]+", gl):
            return None if float(gl) == 0 else f"\"{g}\" thiếu đơn vị (viết {g}px)"
        if re.fullmatch(r"[0-9]*\.?[0-9]+[a-z%]+", gl):
            return None
        return f"\"{g}\" không phải cỡ chữ hợp lệ"
    if thuoc_tinh == "line-height":
        if gl == "normal" or re.fullmatch(r"[0-9]*\.?[0-9]+([a-z%]+)?", gl):
            return None
        return f"\"{g}\" không phải chiều cao dòng hợp lệ"
    if thuoc_tinh == "font-weight":
        if gl in ("normal", "bold", "bolder", "lighter"):
            return None
        v = _so(gl)
        return None if v is not None and 1 <= v <= 1000 else f"\"{g}\" không phải độ đậm hợp lệ (100 đến 900, normal, bold)"
    if thuoc_tinh in GIA_TRI_HOP_LE:
        return None if gl in GIA_TRI_HOP_LE[thuoc_tinh] else f"\"{g}\" không phải giá trị của {thuoc_tinh} ({', '.join(GIA_TRI_HOP_LE[thuoc_tinh])})"
    if thuoc_tinh == "text-decoration":
        tu = {"none", "underline", "overline", "line-through", "solid", "double", "dotted", "dashed", "wavy"}
        for p in gl.split():
            if p not in tu and not doc_mau(p):
                return f"\"{p}\" không phải giá trị của text-decoration"
        return None
    if thuoc_tinh == "font-family":
        for p in tach_cap_dau(g, ","):
            p = p.strip()
            if not p:
                return "danh sách phông có một mục rỗng (thừa dấu phẩy)"
            if p[0] in "'\"":
                if len(p) < 2 or p[-1] != p[0]:
                    return f"{p} thiếu dấu nháy đóng"
                continue
            for tu_don in p.split():
                if not re.fullmatch(r"-?[a-zA-Z_][a-zA-Z0-9_-]*", tu_don):
                    return f"tên phông {p} có chữ số đứng đầu một từ hoặc ký tự đặc biệt, phải đặt trong ngoặc: '{p}'"
        return None
    return None


# ======================================================================
# Bộ chọn
# ======================================================================
_PHAN_GHEP = re.compile(r"(\*|[a-zA-Z][a-zA-Z0-9-]*)?((?:[.#][a-zA-Z_-][a-zA-Z0-9_-]*)*)$")


def tach_bo_chon(bo_chon):
    """'nav > ul a.item' -> [('', 'nav'), ('>', 'ul'), (' ', 'a.item')]  (dấu nối, phần ghép). None nếu có cú pháp chưa học."""
    if re.search(r"[:\[\]+~]", bo_chon):
        return None
    the = chuan_bo_chon(bo_chon).replace(" > ", " >").split(" ")
    ra = []
    for i, t in enumerate(the):
        noi = "" if i == 0 else (">" if t.startswith(">") else " ")
        t = t.lstrip(">")
        if not t or not _PHAN_GHEP.fullmatch(t):
            return None
        ra.append((noi, t))
    return ra


def lop_cua(phan):
    return re.findall(r"\.([a-zA-Z_-][a-zA-Z0-9_-]*)", phan)


def the_cua(phan):
    m = re.match(r"([a-zA-Z][a-zA-Z0-9-]*)", phan)
    return m.group(1).lower() if m else None


# ======================================================================
# Lớp kiểm
# ======================================================================
class BaiKiemCss(BaiKiem):
    """BaiKiem cộng các hàm kiểm CSS. Tệp CSS mặc định: css/style.css tính từ thư mục chứa trang."""

    def __init__(self, tep_kiem_tra, ma_bai, mac_dinh="starter/index.html", tep_css=TEP_CSS_MAC_DINH):
        super().__init__(tep_kiem_tra, ma_bai, mac_dinh)
        self.ten_css = tep_css
        self.duong_css = self.tep.parent / tep_css
        self.css = TepCss(self.duong_css) if self.duong_css.is_file() else None
        self._cac_trang = {}

    # ---------- tiện ích ----------
    def _trang(self, ten=None):
        if ten is None:
            return self.trang
        if ten not in self._cac_trang:
            p = self.tep.parent / ten
            self._cac_trang[ten] = Trang(p) if p.is_file() else None
        return self._cac_trang[ten]

    def _ten_trang(self, ten):
        return ten or self.tep.name

    def _chua_co_css(self, ten_muc):
        return self._ghi(False, ten_muc, [f"Chưa có tệp {self.ten_css} (tính từ thư mục chứa trang)."])

    def _dong_ma(self, so_dong):
        dong = self.css.nguon.splitlines()
        return chuan(dong[so_dong - 1]) if 0 < so_dong <= len(dong) else ""

    # ---------- phạm vi HTML của Session 05 ----------
    def khong_dung_s05(self, cho_phep=()):
        """Như khong_dung_s03() (thẻ, thuộc tính, kiểu ô đã học tới Session 03), nhưng mục "Không có CSS và JavaScript"
        đổi thành "Không có JavaScript": từ Session 05 trang được nối tệp CSS. CSS nội tuyến và thẻ style kiểm riêng
        bằng khong_css_trong_trang()."""
        moc = len(self.kq)
        self.khong_dung_s03(cho_phep)
        js = []
        for n in self.trang.tim():
            if n.ten == "script":
                js.append(f"{n.ten_goi()}: môn này không viết JavaScript.")
            for k in n.tt:
                if k.startswith("on"):
                    js.append(f"Thuộc tính {k} ở {n.ten_goi()}: môn này không viết JavaScript.")
        for i in range(moc, len(self.kq)):
            if self.kq[i][1] == "Không có CSS và JavaScript":
                self.kq[i] = (not js, "Không có JavaScript", js[:5] if js else [])

    def khong_css_trong_trang(self, trang=None):
        """Không CSS nội tuyến (thuộc tính style) và không thẻ style: mọi quy tắc đặt trong tệp CSS ngoài (quy ước của môn)."""
        t = self._trang(trang)
        ten_muc = f"{self._ten_trang(trang)}: không CSS nội tuyến, không thẻ style (mọi kiểu nằm trong tệp CSS ngoài)"
        if t is None:
            return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang} cạnh trang chính."])
        loi = []
        for n in t.tim():
            if n.ten == "style":
                loi.append(f"{n.ten_goi()}: CSS trong trang; chuyển các quy tắc sang {self.ten_css} rồi xóa thẻ style.")
            if "style" in n.tt:
                loi.append(f"Thuộc tính style=\"{n.tt['style'][:40]}\" ở {n.ten_goi()}: CSS nội tuyến thắng quy tắc trong tệp; "
                           f"chuyển khai báo sang {self.ten_css} rồi xóa thuộc tính.")
        return self._ghi(not loi, ten_muc, loi)

    # ---------- tệp CSS và thẻ link ----------
    def co_tep_css(self):
        """Có tệp CSS (mặc định css/style.css) nằm đúng chỗ, lưu bằng UTF-8."""
        ten_muc = f"Có tệp {self.ten_css} (tính từ thư mục chứa trang)"
        if self.css is None:
            goi_y = []
            for p in self.tep.parent.rglob("*.css"):
                goi_y.append(f"Đang có {p.relative_to(self.tep.parent).as_posix()}; tệp cần nằm ở {self.ten_css}.")
            return self._ghi(False, ten_muc, [f"Chưa thấy {self.ten_css}."] + goi_y[:3])
        return self._ghi(not self.css.loi_ma_hoa, ten_muc, [self.css.loi_ma_hoa] if self.css.loi_ma_hoa else [])

    def _duong_link(self, t, href):
        """Phân tích href của thẻ link: trả (tệp đích hoặc None, mô tả lỗi hoặc None)."""
        h = href.strip()
        if not h:
            return None, "href rỗng"
        if "\\" in h:
            return None, f"href=\"{h}\" dùng dấu \\; đường dẫn trên web dùng dấu /"
        if re.match(r"^[a-zA-Z]:", h) or h.lower().startswith("file:"):
            return None, f"href=\"{h}\" là đường dẫn tuyệt đối trên máy của bạn; máy khác và máy chủ không có ổ đĩa đó"
        if re.match(r"^[a-z]+://", h, re.I) or h.startswith("//"):
            return None, None   # địa chỉ ngoài (Google Fonts...): không phải tệp của dự án
        if h.startswith("/"):
            return None, f"href=\"{h}\" bắt đầu bằng / (tính từ gốc máy chủ); mở tệp trực tiếp sẽ không thấy. Viết đường dẫn tương đối, ví dụ {self.ten_css}"
        dich = (t.duong_dan.parent / h.split("?")[0].split("#")[0])
        return dich, None

    def _khop_hoa_thuong(self, dich):
        """Tệp có thật nhưng tên viết khác hoa thường (Windows vẫn mở được, máy chủ Linux thì không)."""
        try:
            goc = dich.resolve()
            phan = goc.relative_to(self.tep.parent.resolve()).parts
        except (OSError, ValueError):
            return None
        hien = self.tep.parent.resolve()
        for p in phan:
            ten_that = [c.name for c in hien.iterdir() if c.name.lower() == p.lower()] if hien.is_dir() else []
            if not ten_that:
                return None
            if p not in ten_that:
                return f"tên thật là \"{ten_that[0]}\", href ghi \"{p}\": khác hoa thường, máy chủ Linux sẽ không tìm thấy"
            hien = hien / ten_that[0]
        return None

    def lien_ket_css(self, trang=None, href=None):
        """Trang có đúng thẻ <link rel="stylesheet" href="..."> trong head trỏ tới tệp CSS của dự án."""
        t = self._trang(trang)
        can = href or self.ten_css
        ten_muc = f"{self._ten_trang(trang)}: thẻ link trong head nối tới {can}"
        if t is None:
            return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang} cạnh trang chính."])
        dich_can = (self.tep.parent / can).resolve()
        loi, dung = [], []
        cac_link = t.tim("link")
        for n in cac_link:
            rel = n.tt.get("rel", "").lower().split()
            href_n = n.tt.get("href")
            if href_n is None:
                if "stylesheet" in rel:
                    loi.append(f"{n.ten_goi()} có rel=\"stylesheet\" nhưng thiếu href (đường dẫn tới tệp CSS).")
                continue
            dich, van_de = self._duong_link(t, href_n)
            if van_de:
                loi.append(f"{n.ten_goi()}: {van_de}.")
                continue
            if dich is None:
                continue
            try:
                trung = dich.resolve() == dich_can
            except OSError:
                trung = False
            if not trung:
                if "stylesheet" in rel and href_n.lower().endswith(".css"):
                    co = dich.is_file()
                    loi.append(f"{n.ten_goi()}: href=\"{href_n}\" " + ("trỏ tới một tệp khác " if co else "trỏ tới tệp không có ")
                               + f"(tính từ thư mục chứa trang). Tệp cần nối là {can}.")
                continue
            if "stylesheet" not in rel:
                loi.append(f"{n.ten_goi()} trỏ đúng tệp nhưng " + ("thiếu rel=\"stylesheet\"" if not rel else f"rel=\"{n.tt.get('rel')}\", cần rel=\"stylesheet\"")
                           + ": thiếu rel, trình duyệt không tải tệp.")
                continue
            if not n.to_tien("head"):
                loi.append(f"{n.ten_goi()} nằm ngoài head; thẻ link nối CSS đặt trong head.")
                continue
            hoa = self._khop_hoa_thuong(dich)
            if hoa:
                loi.append(f"{n.ten_goi()}: {hoa}.")
                continue
            dung.append(n)
        if not dung and not loi:
            loi.append(f"Chưa có thẻ <link rel=\"stylesheet\" href=\"{can}\"> trong head.")
        if len(dung) > 1:
            self.nhac.append(f"{self._ten_trang(trang)} nối {can} {len(dung)} lần; một lần là đủ.")
        return self._ghi(bool(dung) and not loi, ten_muc, loi)

    def thu_tu_link(self, truoc, sau, ten_muc, trang=None):
        """Trong head, thẻ link có href bắt đầu bằng `truoc` đứng trước thẻ link có href `sau`."""
        t = self._trang(trang)
        if t is None:
            return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
        ds = [n for n in t.tim("link") if n.to_tien("head")]
        a = [i for i, n in enumerate(ds) if n.tt.get("href", "").startswith(truoc)]
        b = [i for i, n in enumerate(ds) if n.tt.get("href", "").strip() == sau]
        if not a or not b:
            return self._ghi(False, ten_muc, [f"Chưa thấy đủ hai thẻ link (href bắt đầu bằng {truoc} và href=\"{sau}\") trong head."])
        return self._ghi(a[0] < b[0], ten_muc, [f"Thẻ link {sau} (dòng {ds[b[0]].dong}) đang đứng trước thẻ link {truoc}... (dòng {ds[a[0]].dong})."])

    # ---------- cú pháp và phạm vi của tệp CSS ----------
    def cu_phap_css(self):
        """Ngoặc { } đóng mở đủ, khai báo có dấu hai chấm, mỗi khai báo kết thúc bằng dấu chấm phẩy."""
        ten_muc = "Tệp CSS đúng cú pháp: { } đóng mở đủ, khai báo có dấu hai chấm và dấu chấm phẩy"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = [f"Dòng {d}: {m}" for d, m in sorted(self.css.loi)]
        for q, k in self.css.tat_ca_khai_bao():
            if not k.co_cham_phay:
                loi.append(f"Dòng {k.dong}: khai báo \"{k.thuoc_tinh}: {k.gia_tri}\" chưa có dấu chấm phẩy ở cuối (quy ước của môn: khai báo nào cũng có).")
        if not self.css.cac_quy_tac_kieu():
            loi.append("Tệp CSS chưa có quy tắc nào.")
        return self._ghi(not loi, ten_muc, loi)

    def gia_tri_hop_le(self):
        """Giá trị của từng khai báo hợp lệ: mã màu đủ #, đủ chữ số; cỡ chữ có đơn vị; từ khóa đúng."""
        ten_muc = "Giá trị hợp lệ: mã màu có # và đủ chữ số, số đo có đơn vị, từ khóa viết đúng"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = []
        for q, k in self.css.tat_ca_khai_bao():
            van_de = kiem_gia_tri(k.thuoc_tinh, k.gia_tri)
            if van_de:
                loi.append(f"Dòng {k.dong} ({k.thuoc_tinh}): {van_de}; trình duyệt bỏ qua cả khai báo này.")
        return self._ghi(not loi, ten_muc, loi)

    def pham_vi_s05(self):
        """Chỉ dùng thuộc tính, đơn vị, bộ chọn, lệnh @ đã học tới Session 05."""
        ten_muc = "Chỉ dùng thuộc tính, đơn vị, bộ chọn đã học (Session 05)"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = []
        for q in self.css.quy_tac:
            if q.lenh_at and q.lenh_at not in ("import", "charset"):
                loi.append(f"Dòng {q.dong}: lệnh @{q.lenh_at} chưa học (buổi này chỉ dùng @import để nhúng phông).")
        for q in self.css.cac_quy_tac_kieu():
            for b in q.cac_bo_chon:
                if not b:
                    loi.append(f"Dòng {q.dong}: nhóm bộ chọn có một bộ chọn rỗng (thừa dấu phẩy).")
                elif tach_bo_chon(b) is None:
                    loi.append(f"Dòng {q.dong}: bộ chọn \"{b}\" dùng cú pháp chưa học (lớp giả :, bộ chọn thuộc tính [ ], + hoặc ~).")
            for k in q.khai_bao:
                if k.thuoc_tinh not in THUOC_TINH_DA_HOC_S05:
                    if k.thuoc_tinh in THUOC_TINH_CHUA_HOC_S05:
                        loi.append(f"Dòng {k.dong}: thuộc tính {k.thuoc_tinh} chưa học ở buổi này.")
                    else:
                        loi.append(f"Dòng {k.dong}: không có thuộc tính \"{k.thuoc_tinh}\" trong danh sách đã học (gõ sai tên?).")
                if k.thuoc_tinh in ("font-size", "line-height"):
                    m = re.fullmatch(r"[0-9]*\.?[0-9]+([a-z%]+)", k.gia_tri.lower())
                    if m and m.group(1) != "px":
                        loi.append(f"Dòng {k.dong}: đơn vị {m.group(1)} chưa học; buổi này dùng px.")
        return self._ghi(not loi, ten_muc, loi)

    def khong_important(self):
        ten_muc = "Không dùng !important"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = [f"Dòng {k.dong}: \"{k.thuoc_tinh}: {k.gia_tri} !important\" (môn cấm !important; sửa bằng bộ chọn và thứ tự viết)."
               for q, k in self.css.tat_ca_khai_bao() if k.quan_trong]
        return self._ghi(not loi, ten_muc, loi)

    def khong_bo_chon_id(self):
        ten_muc = "Không dùng bộ chọn theo id (quy ước của môn: định kiểu bằng lớp)"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = []
        for q in self.css.cac_quy_tac_kieu():
            for b in q.cac_bo_chon:
                for m in re.finditer(r"#[a-zA-Z_-][a-zA-Z0-9_-]*", b):
                    loi.append(f"Dòng {q.dong}: bộ chọn \"{b}\" dùng id {m.group(0)}; quy tắc theo id thắng mọi quy tắc theo lớp. Thêm class cho phần tử rồi chọn theo lớp.")
        return self._ghi(not loi, ten_muc, loi)

    def bo_chon_khop_html(self, cac_trang=()):
        """Mỗi lớp trong bộ chọn có trong HTML (trang chính và `cac_trang`); mỗi tên thẻ trong bộ chọn là thẻ HTML có thật."""
        ten_muc = "Bộ chọn viết đúng: tên lớp có trong trang, tên thẻ là thẻ HTML"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        lop_html = set()
        for t in [self.trang] + [self._trang(x) for x in cac_trang]:
            if t is None:
                continue
            for n in t.tim():
                lop_html.update(n.tt.get("class", "").split())
        loi = []
        for q in self.css.cac_quy_tac_kieu():
            for b in q.cac_bo_chon:
                phan = tach_bo_chon(b)
                if not phan:
                    continue
                for _, p in phan:
                    the = the_cua(p)
                    if the and the not in TEN_THE_HTML:
                        loi.append(f"Dòng {q.dong}: \"{the}\" trong bộ chọn \"{b}\" không phải tên thẻ HTML; nếu là tên lớp thì cần dấu chấm: .{the}")
                    for lop in lop_cua(p):
                        if lop not in lop_html:
                            loi.append(f"Dòng {q.dong}: lớp .{lop} không có phần tử nào trong trang mang class=\"{lop}\" (gõ sai tên, hoặc chưa thêm class vào HTML).")
        return self._ghi(not loi, ten_muc, loi)

    def import_dau_tep(self):
        """Lệnh @import (nếu có) đứng trước mọi quy tắc; đặt sau quy tắc thì trình duyệt bỏ qua."""
        ten_muc = "Lệnh @import (nếu có) nằm ở đầu tệp CSS"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi, da_co_quy_tac = [], False
        for q in self.css.quy_tac:
            if q.lenh_at == "import" and da_co_quy_tac:
                loi.append(f"Dòng {q.dong}: @import đứng sau một quy tắc; trình duyệt bỏ qua dòng này. Đưa lên đầu tệp.")
            if not q.lenh_at or q.lenh_at not in ("import", "charset"):
                da_co_quy_tac = True
        return self._ghi(not loi, ten_muc, loi)

    def quy_uoc_css(self):
        """Không tính điểm: nhắc quy ước HEX viết thường, một khai báo một dòng."""
        if self.css is None:
            return
        for q, k in self.css.tat_ca_khai_bao():
            for m in re.finditer(r"#[0-9a-fA-F]{3,8}\b", k.gia_tri):
                if m.group(0) != m.group(0).lower():
                    self.nhac.append(f"Dòng {k.dong}: mã {m.group(0)} đúng màu; quy ước của môn viết HEX chữ thường ({m.group(0).lower()}).")
        dem = {}
        for q, k in self.css.tat_ca_khai_bao():
            dem[k.dong] = dem.get(k.dong, 0) + 1
        for d, s in sorted(dem.items()):
            if s > 1:
                self.nhac.append(f"Dòng {d}: {s} khai báo trên một dòng; quy ước của môn: một khai báo một dòng.")

    def kiem_tep_css(self, cac_trang=()):
        """Gọi một lượt các mục kiểm chung của tệp CSS."""
        self.cu_phap_css()
        self.gia_tri_hop_le()
        self.pham_vi_s05()
        self.khong_important()
        self.khong_bo_chon_id()
        self.bo_chon_khop_html(cac_trang)
        self.import_dau_tep()
        self.quy_uoc_css()

    # ---------- quy tắc đề yêu cầu ----------
    def _khai_bao_cuoi(self, cac_qt, thuoc_tinh):
        kq = None
        for q in cac_qt:
            for k in q.khai_bao:
                if k.thuoc_tinh == thuoc_tinh:
                    kq = (q, k)
        return kq

    def _so_khai_bao(self, cac_qt, mong_doi, mo_ta_bo_chon):
        loi = []
        for tt, mong in mong_doi.items():
            co = self._khai_bao_cuoi(cac_qt, tt)
            if co is None:
                loi.append(f"{mo_ta_bo_chon} chưa khai báo {tt}" + (f" (cần {mong})." if not callable(mong) or isinstance(mong, (DanhSachPhong, MoTa, Dem, Vien, BoGoc)) else "."))
                continue
            q, k = co
            van_de = kiem_gia_tri(tt, k.gia_tri)
            if van_de:
                loi.append(f"Dòng {k.dong}: {tt} đang là {van_de}; trình duyệt bỏ khai báo này.")
            elif not cung_nghia(tt, k.gia_tri, mong):
                hien = k.gia_tri
                if tt in THUOC_TINH_MAU and doc_mau(hien):
                    hien = f"{k.gia_tri} ({ghi_mau(doc_mau(hien))})"
                can = " hoặc ".join(map(str, mong)) if isinstance(mong, (tuple, list)) else str(mong)
                loi.append(f"Dòng {k.dong}: {tt} đang là {hien}, đề cần {can}.")
        return loi

    def quy_tac(self, bo_chon, mong_doi, ten_muc):
        """Có quy tắc với bộ chọn `bo_chon` (một chuỗi, hoặc bộ các cách viết đều chấp nhận) khai báo đủ các thuộc tính
        trong `mong_doi` = {thuộc tính: giá trị}, so theo nghĩa. Bộ chọn nằm trong một nhóm (h1, h2) vẫn tính.
        Nhiều quy tắc cùng bộ chọn: lấy khai báo viết sau cùng."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        cach = [bo_chon] if isinstance(bo_chon, str) else list(bo_chon)
        cach_chuan = [chuan_bo_chon(c) for c in cach]
        qt = [q for q in self.css.cac_quy_tac_kieu() if any(c in q.cac_bo_chon for c in cach_chuan)]
        if not qt:
            goi_y = self._goi_y_bo_chon(cach_chuan[0])
            return self._ghi(False, ten_muc, [f"Chưa có quy tắc nào có bộ chọn {' hoặc '.join(cach)}." + goi_y])
        return self._ghi(*self._ket_qua(qt, mong_doi, f"Quy tắc {cach[0]}", ten_muc))

    def _ket_qua(self, qt, mong_doi, mo_ta, ten_muc):
        loi = self._so_khai_bao(qt, mong_doi, mo_ta)
        return (not loi, ten_muc, loi)

    def _goi_y_bo_chon(self, can):
        """Gợi ý khi không thấy bộ chọn cần: có bộ chọn gần giống (nhóm thay hậu duệ, thiếu dấu chấm...)."""
        tat_ca = [(q, b) for q in self.css.cac_quy_tac_kieu() for b in q.cac_bo_chon]
        phan = can.split(" ")
        for q, b in tat_ca:
            if can.startswith(".") and b == can[1:]:
                return f" Dòng {q.dong} có bộ chọn \"{b}\": thiếu dấu chấm trước tên lớp."
        if len(phan) == 2:
            for q in self.css.cac_quy_tac_kieu():
                if phan[0] in q.cac_bo_chon and phan[1] in q.cac_bo_chon:
                    return (f" Dòng {q.dong} có \"{q.bo_chon_tho}\": dấu phẩy là nhóm (chọn {phan[0]} HOẶC mọi {phan[1]}), "
                            f"khoảng trắng mới là \"{phan[1]} nằm trong {phan[0]}\".")
        for q, b in tat_ca:
            if b.replace(" > ", " ") == can.replace(" > ", " "):
                return f" Dòng {q.dong} có bộ chọn \"{b}\" (khác dấu >)."
        return ""

    def quy_tac_nhom(self, cac_bo_chon, mong_doi, ten_muc):
        """Một quy tắc dùng nhóm bộ chọn chứa đủ `cac_bo_chon` (thứ tự tùy ý) và khai báo đủ `mong_doi`."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        can = {chuan_bo_chon(b) for b in cac_bo_chon}
        qt = [q for q in self.css.cac_quy_tac_kieu() if can <= set(q.cac_bo_chon)]
        if not qt:
            rieng = [q for q in self.css.cac_quy_tac_kieu() if can & set(q.cac_bo_chon)]
            them = f" Đang có các quy tắc riêng: {', '.join(q.bo_chon_tho + ' (dòng ' + str(q.dong) + ')' for q in rieng)}." if rieng else ""
            return self._ghi(False, ten_muc, [f"Chưa có quy tắc nào dùng nhóm bộ chọn gồm {', '.join(cac_bo_chon)}." + them])
        return self._ghi(*self._ket_qua(qt, mong_doi, f"Quy tắc nhóm {', '.join(cac_bo_chon)}", ten_muc))

    def quy_tac_hau_due(self, lop, mong_doi, ten_muc, to_tien=None):
        """Có quy tắc mà bộ chọn kết thúc bằng phần chứa lớp `lop` và có ít nhất một tầng tổ tiên
        (bộ chọn hậu duệ hoặc con trực tiếp, ví dụ "table .price"); nếu có `to_tien` (bộ các tên thẻ hoặc .lớp chấp nhận)
        thì tầng tổ tiên phải chứa một trong số đó. Dùng khi cùng một lớp xuất hiện ở nhiều vùng mà đề chỉ cần đổi một vùng."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        qt, chi_lop = [], []
        for q in self.css.cac_quy_tac_kieu():
            for b in q.cac_bo_chon:
                phan = tach_bo_chon(b)
                if not phan or lop not in lop_cua(phan[-1][1]):
                    continue
                if len(phan) == 1:
                    chi_lop.append(q)
                    continue
                tren = [p for _, p in phan[:-1]]
                if to_tien is None or any((t.startswith(".") and t[1:] in lop_cua(p)) or the_cua(p) == t for p in tren for t in to_tien):
                    qt.append(q)
        if not qt:
            loi = [f"Chưa có quy tắc nào chọn .{lop} bên trong " + (" hoặc ".join(to_tien) if to_tien else "một vùng") + " (bộ chọn hậu duệ)."]
            if chi_lop:
                loi.append(f"Dòng {chi_lop[0].dong}: \"{chi_lop[0].bo_chon_tho}\" chọn mọi phần tử có lớp {lop}, kể cả ở vùng đề yêu cầu giữ nguyên.")
            return self._ghi(False, ten_muc, loi)
        return self._ghi(*self._ket_qua(qt, mong_doi, f"Quy tắc chọn .{lop} theo vùng", ten_muc))

    def co_bo_chon(self, mau, ten_muc, goi_y):
        """Có ít nhất một bộ chọn khớp biểu thức chính quy `mau` (trên dạng chuẩn)."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        co = [b for q in self.css.cac_quy_tac_kieu() for b in q.cac_bo_chon if re.fullmatch(mau, b)]
        return self._ghi(bool(co), ten_muc, [goi_y])

    def khong_quy_tac(self, bo_chon, thuoc_tinh, ten_muc, goi_y):
        """Không có quy tắc với bộ chọn `bo_chon` (một chuỗi hoặc bộ nhiều bộ chọn) đặt thuộc tính `thuoc_tinh`
        (ví dụ: không tô màu mọi thẻ p)."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        cam = {chuan_bo_chon(b) for b in ([bo_chon] if isinstance(bo_chon, str) else bo_chon)}
        loi = [f"Dòng {k.dong}: \"{q.bo_chon_tho}\" đặt {thuoc_tinh}. {goi_y}" for q in self.css.cac_quy_tac_kieu()
               if cam & set(q.cac_bo_chon) for k in q.khai_bao if k.thuoc_tinh == thuoc_tinh]
        return self._ghi(not loi, ten_muc, loi)

    def mau_hex(self, ten_muc="Màu chữ, màu nền ghi bằng mã HEX (nền trong suốt dùng rgba)"):
        """Mọi giá trị color, background-color viết bằng mã HEX; riêng màu có độ trong suốt được dùng rgba()."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = []
        for q, k in self.css.tat_ca_khai_bao():
            if k.thuoc_tinh in THUOC_TINH_MAU and not kiem_gia_tri(k.thuoc_tinh, k.gia_tri):
                g = k.gia_tri.lower()
                if g in TU_KHOA_CHUNG or g in ("transparent", "currentcolor"):
                    continue
                if g.startswith("#"):
                    continue
                if g.startswith("rgba") and doc_mau(g) and doc_mau(g)[3] < 1:
                    continue
                m = doc_mau(g)
                loi.append(f"Dòng {k.dong}: {k.thuoc_tinh}: {k.gia_tri}; viết bằng HEX là #{m[0]:02x}{m[1]:02x}{m[2]:02x}.")
        return self._ghi(not loi, ten_muc, loi)

    def chu_nguyen_van(self, cac_chu, the, ten_muc, trong=None):
        """Mỗi cụm trong `cac_chu` có trong một phần tử `the`, đúng từng chữ hoa, chữ thường (khác noi_dung(): không bỏ qua
        hoa thường). Dùng khi đề yêu cầu hiện chữ in hoa bằng text-transform mà mã HTML giữ nguyên."""
        loi = []
        for c in cac_chu:
            ds = [n for n in self.trang.tim(the) if (not trong or n.to_tien(trong))]
            if any(chuan(c) in n.chu() for n in ds):
                continue
            gan = [n for n in ds if chuan(c).casefold() in n.chu().casefold()]
            if gan:
                loi.append(f"{gan[0].ten_goi()} đang viết \"{gan[0].chu()}\"; giữ chữ \"{c}\" như cũ, chữ in hoa là việc của CSS (text-transform).")
            else:
                loi.append(f"Chưa thấy chữ \"{c}\" trong <{the}>.")
        return self._ghi(not loi, ten_muc, loi)

    # ---------- lớp trong HTML ----------
    def co_lop(self, lop, ten_muc, the=None, chua_chu=None, so=1, trang=None):
        """Có ít nhất `so` phần tử (tên thẻ `the`, có chữ `chua_chu` nếu cho) mang lớp `lop`. Báo phần tử có chữ mà thiếu lớp."""
        t = self._trang(trang)
        if t is None:
            return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
        ung = [n for n in t.tim(*( (the,) if the else ())) if not chua_chu or chuan(chua_chu).casefold() in n.chu().casefold()]
        if the is None and chua_chu:
            # chỉ lấy phần tử trong cùng chứa chữ
            ung = [n for n in ung if not any(chuan(chua_chu).casefold() in c.chu().casefold() for c in n.phan_tu_con())]
        co = [n for n in ung if lop in n.tt.get("class", "").split()]
        loi = [f"Mới có {len(co)} phần tử mang class=\"{lop}\", cần {so}."]
        for n in ung:
            if lop not in n.tt.get("class", "").split():
                hien = n.tt.get("class")
                loi.append(f"{n.ten_goi()} (\"{n.chu()[:30]}\") chưa có lớp {lop}" + (f" (đang có class=\"{hien}\")." if hien else "."))
        return self._ghi(len(co) >= so, ten_muc, loi)

    # ---------- phông chữ ----------
    def _ma_nhung(self, trang=None):
        """Các địa chỉ nhúng Google Fonts: từ thẻ link trong head và từ @import trong tệp CSS. [(nguồn, địa chỉ, dòng, nút)]"""
        ra = []
        t = self._trang(trang)
        if t is not None:
            for n in t.tim("link"):
                h = n.tt.get("href", "")
                if "fonts.googleapis.com/css" in h:
                    ra.append(("link", h, n.dong, n))
        if self.css is not None:
            for q in self.css.quy_tac:
                if q.lenh_at == "import":
                    m = re.search(r"url\(\s*['\"]?([^'\")]+)['\"]?\s*\)|['\"]([^'\"]+)['\"]", q.bo_chon_tho)
                    if m:
                        ra.append(("@import", m.group(1) or m.group(2), q.dong, q))
        return ra

    @staticmethod
    def doc_ma_nhung(dia_chi):
        """https://fonts.googleapis.com/css2?family=A+B:wght@400;700&family=C  ->  ({'a b': {(0,400),(0,700)}, 'c': {(0,400)}}, [lỗi], tham số)"""
        p = urlsplit(dia_chi)
        loi, ho = [], {}
        if p.netloc != "fonts.googleapis.com" or p.path != "/css2":
            loi.append(f"Địa chỉ {dia_chi[:60]} không phải mã nhúng css2 của Google Fonts.")
            return ho, loi, {}
        ts = parse_qs(p.query, keep_blank_values=True)
        for f in ts.get("family", []):
            ten, _, truc = f.partition(":")
            ten = ten.strip()
            kieu = set()
            if not truc:
                kieu.add((0, 400))
            else:
                ten_truc, _, gt = truc.partition("@")
                cac_truc = ten_truc.split(",")
                for bo in gt.split(";"):
                    so = bo.split(",")
                    if len(so) != len(cac_truc):
                        loi.append(f"Không đọc được \"{truc}\" của họ {ten}.")
                        break
                    d = dict(zip(cac_truc, so))
                    w = d.get("wght", "400")
                    if ".." in w:
                        kieu.add((int(d.get("ital", "0")), "dải " + w))
                        continue
                    try:
                        kieu.add((int(d.get("ital", "0")), int(w)))
                    except ValueError:
                        loi.append(f"Độ đậm \"{w}\" của họ {ten} không đọc được.")
            ho[ten.casefold()] = (ten, kieu)
        return ho, loi, ts

    def google_fonts(self, ho_can, ten_muc, trang=None, cach="link", preconnect=False):
        """Nhúng Google Fonts đúng họ và đúng độ đậm cần (không thừa, không thiếu), ví dụ {"Nunito": [400, 700]}.
        `cach`: "link" (thẻ link trong head), "import" (@import trong tệp CSS) hoặc "bat_ky"."""
        nhung = self._ma_nhung(trang)
        if cach == "link":
            nhung = [x for x in nhung if x[0] == "link"]
        elif cach == "import":
            nhung = [x for x in nhung if x[0] == "@import"]
        if not nhung:
            noi = {"link": "thẻ link trong head", "import": "lệnh @import trong tệp CSS", "bat_ky": "thẻ link hoặc @import"}[cach]
            return self._ghi(False, ten_muc, [f"Chưa thấy mã nhúng Google Fonts (fonts.googleapis.com/css2) bằng {noi}."])
        loi, gop = [], {}
        for nguon, dia_chi, dong, nut in nhung:
            if nguon == "link":
                if "stylesheet" not in nut.tt.get("rel", "").lower().split():
                    loi.append(f"Dòng {dong}: thẻ link tới Google Fonts thiếu rel=\"stylesheet\" nên trình duyệt không tải CSS của phông." if "rel" not in nut.tt
                               else f"Dòng {dong}: rel=\"{nut.tt['rel']}\" không tải CSS của phông; cần rel=\"stylesheet\".")
                    continue
                if not nut.to_tien("head"):
                    loi.append(f"Dòng {dong}: thẻ link nhúng phông nằm ngoài head.")
            ho, loi_doc, ts = self.doc_ma_nhung(dia_chi)
            loi += [f"Dòng {dong}: {x}" for x in loi_doc]
            for k, v in ho.items():
                gop.setdefault(k, (v[0], set()))[1].update(v[1])
            if ho and "swap" not in ts.get("display", []):
                self.nhac.append(f"Dòng {dong}: mã nhúng chưa có display=swap (chữ hiện bằng phông dự phòng trong lúc chờ tệp phông).")
        can = {k.casefold(): (k, {(0, w) for w in v}) for k, v in ho_can.items()}
        for k, (ten, kieu) in can.items():
            if k not in gop:
                loi.append(f"Mã nhúng chưa có họ phông {ten}.")
                continue
            co = gop[k][1]
            thieu = sorted(w for _, w in kieu - co)
            thua = sorted(co - kieu, key=str)
            if thieu:
                loi.append(f"{ten}: thiếu độ đậm {', '.join(map(str, thieu))}.")
            if thua:
                mo = [("nghiêng " if i else "") + str(w) for i, w in thua]
                loi.append(f"{ten}: nhúng thừa {', '.join(mo)}; chỉ nhúng đúng kiểu chữ trang dùng ({', '.join(str(w) for _, w in sorted(kieu))}) để trang tải ít tệp hơn.")
        for k, (ten, _) in gop.items():
            if k not in can:
                loi.append(f"Mã nhúng có thêm họ {ten} mà đề không dùng.")
        if preconnect:
            t = self._trang(trang)
            pc = [n for n in (t.tim("link") if t else []) if "preconnect" in n.tt.get("rel", "").lower().split()]
            if not any("fonts.googleapis.com" in n.tt.get("href", "") for n in pc):
                loi.append("Thiếu thẻ link rel=\"preconnect\" tới https://fonts.googleapis.com.")
            g = [n for n in pc if "fonts.gstatic.com" in n.tt.get("href", "")]
            if not g:
                loi.append("Thiếu thẻ link rel=\"preconnect\" tới https://fonts.gstatic.com (kèm crossorigin).")
            elif "crossorigin" not in g[0].tt:
                loi.append(f"Dòng {g[0].dong}: kết nối trước tới fonts.gstatic.com cần thuộc tính crossorigin.")
        return self._ghi(not loi, ten_muc, loi)

    def phong_dung_ma_nhung(self, ten_muc="Tên phông web trong font-family trùng tên họ trong mã nhúng", trang=None):
        """Phông đứng đầu mỗi danh sách font-family phải là họ đã nhúng hoặc phông có sẵn trên máy / họ chung:
        gõ sai tên phông thì trình duyệt lặng lẽ dùng phông dự phòng."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        nhung = set()
        for _, dia_chi, _, _ in self._ma_nhung(trang):
            nhung.update(self.doc_ma_nhung(dia_chi)[0].keys())
        loi = []
        for q, k in self.css.tat_ca_khai_bao():
            if k.thuoc_tinh != "font-family":
                continue
            ds = tach_ho_phong(k.gia_tri)
            for p in ds:
                if p in nhung or p in PHONG_CO_SAN or p in HO_PHONG_CHUNG or p in TU_KHOA_CHUNG:
                    continue
                goi_y = [n for n in nhung if p in n or n in p]
                loi.append(f"Dòng {k.dong}: phông \"{p}\" không có trong mã nhúng" + (f" (mã nhúng có \"{goi_y[0]}\")" if goi_y else "")
                           + "; trình duyệt không báo lỗi mà dùng phông kế tiếp trong danh sách.")
        return self._ghi(not loi, ten_muc, loi)

    def phong_co_du_phong(self, ten_muc="Mỗi danh sách phông kết thúc bằng họ phông chung (serif, sans-serif...)"):
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = []
        for q, k in self.css.tat_ca_khai_bao():
            if k.thuoc_tinh == "font-family":
                ds = tach_ho_phong(k.gia_tri)
                if ds and ds[-1] in TU_KHOA_CHUNG:
                    continue
                if not ds or ds[-1] not in HO_PHONG_CHUNG:
                    loi.append(f"Dòng {k.dong}: \"font-family: {k.gia_tri}\" chưa kết thúc bằng họ phông chung; không tải được phông, trình duyệt dùng phông mặc định của nó.")
        return self._ghi(not loi, ten_muc, loi)

    # ---------- bổ sung ở Session 06 (buổi thực hành: thành phần web). Không đổi hành vi các hàm phía trên ----------
    def gia_tri_hop_le_s06(self):
        """Như gia_tri_hop_le(), cộng các thuộc tính hộp bổ sung ở Session 06 (padding, border, border-left, border-radius)."""
        ten_muc = "Giá trị hợp lệ: mã màu có # và đủ chữ số, số đo có đơn vị, từ khóa viết đúng"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = []
        for q, k in self.css.tat_ca_khai_bao():
            van_de = kiem_gia_tri(k.thuoc_tinh, k.gia_tri) or kiem_gia_tri_s06(k.thuoc_tinh, k.gia_tri)
            if van_de:
                loi.append(f"Dòng {k.dong} ({k.thuoc_tinh}): {van_de}.")
        return self._ghi(not loi, ten_muc, loi)

    def pham_vi_s06(self):
        """Như pham_vi_s05(), cho thêm bốn thuộc tính bổ sung của buổi thực hành Session 06 ở dạng đơn giản:
        padding một hoặc hai giá trị px; border, border-left gồm độ dày px, kiểu solid, màu; border-radius một giá trị px."""
        ten_muc = "Chỉ dùng thuộc tính, đơn vị, bộ chọn đã học (Session 05 và phần bổ sung của Session 06)"
        if self.css is None:
            return self._chua_co_css(ten_muc)
        loi = []
        for q in self.css.quy_tac:
            if q.lenh_at and q.lenh_at not in ("import", "charset"):
                loi.append(f"Dòng {q.dong}: lệnh @{q.lenh_at} chưa học (buổi này chỉ dùng @import để nhúng phông).")
        for q in self.css.cac_quy_tac_kieu():
            for b in q.cac_bo_chon:
                if not b:
                    loi.append(f"Dòng {q.dong}: nhóm bộ chọn có một bộ chọn rỗng (thừa dấu phẩy).")
                elif tach_bo_chon(b) is None:
                    loi.append(f"Dòng {q.dong}: bộ chọn \"{b}\" dùng cú pháp chưa học (lớp giả :, bộ chọn thuộc tính [ ], + hoặc ~).")
            for k in q.khai_bao:
                tt = k.thuoc_tinh
                if tt in THUOC_TINH_BO_SUNG_S06:
                    van_de = pham_vi_gia_tri_s06(tt, k.gia_tri)
                    if van_de:
                        loi.append(f"Dòng {k.dong}: {van_de}")
                    continue
                if tt not in THUOC_TINH_DA_HOC_S05:
                    if tt in THUOC_TINH_CHUA_HOC_S05:
                        them = " (mô hình hộp đầy đủ học ở Session 07)" if tt in THUOC_TINH_HOP_S07 else ""
                        loi.append(f"Dòng {k.dong}: thuộc tính {tt} chưa học ở buổi này{them}.")
                    else:
                        loi.append(f"Dòng {k.dong}: không có thuộc tính \"{tt}\" trong danh sách đã học (gõ sai tên?).")
                if tt in ("font-size", "line-height"):
                    m = re.fullmatch(r"[0-9]*\.?[0-9]+([a-z%]+)", k.gia_tri.lower())
                    if m and m.group(1) != "px":
                        loi.append(f"Dòng {k.dong}: đơn vị {m.group(1)} chưa học; buổi này dùng px.")
        return self._ghi(not loi, ten_muc, loi)

    def kiem_tep_css_s06(self, cac_trang=()):
        """Như kiem_tep_css() nhưng dùng gia_tri_hop_le_s06() và pham_vi_s06() (cho phép phần hộp bổ sung của Session 06)."""
        self.cu_phap_css()
        self.gia_tri_hop_le_s06()
        self.pham_vi_s06()
        self.khong_important()
        self.khong_bo_chon_id()
        self.bo_chon_khop_html(cac_trang)
        self.import_dau_tep()
        self.quy_uoc_css()

    def ten_tep_du_an(self, ten_muc="Tên tệp, thư mục viết thường, không dấu, không khoảng trắng"):
        """Mọi tệp và thư mục trong thư mục dự án (thư mục chứa trang) đặt tên theo quy ước của môn."""
        loi = []
        goc = self.tep.parent
        for p in sorted(goc.rglob("*")):
            if "__pycache__" in p.parts:
                continue
            ten = p.name
            if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", ten):
                ly_do = []
                if ten != ten.lower():
                    ly_do.append("có chữ hoa")
                if " " in ten:
                    ly_do.append("có khoảng trắng")
                if any(ord(c) > 127 for c in ten):
                    ly_do.append("có dấu")
                loi.append(f"\"{p.relative_to(goc).as_posix()}\" " + (", ".join(ly_do) or "có ký tự đặc biệt")
                           + "; máy chủ phân biệt hoa thường và đường dẫn có dấu, khoảng trắng dễ gõ sai.")
        return self._ghi(not loi, ten_muc, loi)

    def ten_lop_quy_uoc(self, ten_muc="Tên lớp tiếng Anh, viết thường, nối bằng gạch ngang, đặt theo vai trò", cac_trang=()):
        """Mọi tên lớp trong HTML: chữ thường a-z, chữ số, nối bằng gạch ngang; không đặt theo hình thức (red-text, big, center)
        và không dùng tiếng Việt không dấu. Ước lượng bằng danh sách từ: báo để sinh viên xem lại, giảng viên đọc lại khi chấm."""
        loi, da = [], set()
        for t in [self.trang] + [self._trang(x) for x in cac_trang]:
            if t is None:
                continue
            for n in t.tim():
                for lop in n.tt.get("class", "").split():
                    if lop in da:
                        continue
                    da.add(lop)
                    if not re.fullmatch(r"[a-z][a-z0-9]*(-[a-z0-9]+)*", lop):
                        if re.search(r"[A-Z]", lop):
                            loi.append(f"Lớp \"{lop}\" ở {n.ten_goi()} có chữ hoa; quy ước của môn: chữ thường nối bằng gạch ngang.")
                        elif "_" in lop:
                            loi.append(f"Lớp \"{lop}\" ở {n.ten_goi()} nối bằng gạch dưới; quy ước của môn: gạch ngang.")
                        else:
                            loi.append(f"Lớp \"{lop}\" ở {n.ten_goi()} có ký tự ngoài a-z, 0-9 và gạch ngang.")
                        continue
                    tu = lop.split("-")
                    hinh_thuc = [x for x in tu if x in TU_HINH_THUC]
                    viet = [x for x in tu if x in TU_VIET_KHONG_DAU]
                    if hinh_thuc:
                        loi.append(f"Lớp \"{lop}\" ở {n.ten_goi()} đặt theo hình thức ({', '.join(hinh_thuc)}): đổi màu, cỡ chữ thì tên lớp sai nghĩa. "
                                   "Đặt theo vai trò của phần tử (ví dụ btn-primary, quote-author).")
                    elif viet and len(viet) == len(tu):
                        loi.append(f"Lớp \"{lop}\" ở {n.ten_goi()} là tiếng Việt không dấu; quy ước của môn: tên lớp tiếng Anh.")
        return self._ghi(not loi, ten_muc, loi)

    def bien_the(self, lop_goc, cac_bien_the, ten_muc, so_it_nhat=None, trang=None):
        """Thành phần có biến thể: phần tử mang lớp biến thể (ví dụ btn-primary) cũng mang lớp gốc (btn), và phần tử mang lớp gốc
        mang đúng một biến thể. so_it_nhat = {biến thể: số phần tử tối thiểu}."""
        t = self._trang(trang)
        if t is None:
            return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
        loi, dem = [], {b: 0 for b in cac_bien_the}
        for n in t.tim():
            lop = n.tt.get("class", "").split()
            co = [b for b in cac_bien_the if b in lop]
            for b in co:
                dem[b] += 1
            if co and lop_goc not in lop:
                loi.append(f"{n.ten_goi()} có lớp {co[0]} nhưng thiếu lớp gốc {lop_goc}: phần chung (đệm, bo góc, chữ) nằm ở .{lop_goc}; viết class=\"{lop_goc} {co[0]}\".")
            elif lop_goc in lop and len(co) != 1:
                loi.append(f"{n.ten_goi()} có lớp {lop_goc} và " + (f"{len(co)} biến thể ({', '.join(co)})" if co else "chưa có biến thể nào")
                           + f"; mỗi phần tử mang đúng một trong: {', '.join(cac_bien_the)}.")
        for b, so in (so_it_nhat or {}).items():
            if dem.get(b, 0) < so:
                loi.append(f"Mới có {dem.get(b, 0)} phần tử mang lớp {b}, cần ít nhất {so}.")
        return self._ghi(not loi, ten_muc, loi)

    def khong_nam_trong(self, lop, the_cha, ten_muc, goi_y, trang=None):
        """Phần tử mang lớp `lop` không nằm trong thẻ `the_cha` (ví dụ dòng tác giả không nằm trong blockquote:
        chuẩn HTML đặt phần ghi nguồn bên ngoài câu trích)."""
        t = self._trang(trang)
        if t is None:
            return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
        loi = [f"{n.ten_goi()} mang lớp {lop} đang nằm trong {n.to_tien(the_cha).ten_goi()}: {goi_y}"
               for n in t.tim() if lop in n.tt.get("class", "").split() and n.to_tien(the_cha)]
        return self._ghi(not loi, ten_muc, loi)

    def co_phan_tu(self, chon, so, ten_muc, goi_y="", trang=None):
        """Trang có ít nhất `so` phần tử khớp bộ chọn `chon` (cú pháp đã học, tính trên HTML đã viết),
        ví dụ ".hero a.btn": nút nằm trong khối mang lớp hero."""
        t = self._trang(trang)
        if t is None:
            return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
        phan = tach_bo_chon(chuan_bo_chon(chon))
        ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)]
        return self._ghi(len(ds) >= so, ten_muc, [f"Trang có {len(ds)} phần tử khớp {chon}, cần ít nhất {so}. {goi_y}".strip()])

    # ----- quy tắc nào thắng (xếp chồng và độ ưu tiên, tính trên mã đã viết) -----
    def _cac_ung_vien(self, nut, thuoc_tinh):
        """Mọi khai báo `thuoc_tinh` nhắm tới phần tử `nut`: [(quan trọng, độ ưu tiên, thứ tự, khai báo, quy tắc, bộ chọn)]."""
        ra = []
        if self.css is not None:
            for thu_tu, q in enumerate(self.css.quy_tac):
                if q.lenh_at:
                    continue
                for b in q.cac_bo_chon:
                    phan = tach_bo_chon(b) if b else None
                    if not phan or not khop_phan_tu(nut, phan):
                        continue
                    for k in q.khai_bao:
                        if k.thuoc_tinh == thuoc_tinh and not kiem_gia_tri(thuoc_tinh, k.gia_tri) and not kiem_gia_tri_s06(thuoc_tinh, k.gia_tri):
                            ra.append((k.quan_trong, do_uu_tien(b), thu_tu, k, q, b))
        noi_tuyen = nut.tt.get("style")
        if noi_tuyen:
            for m in tach_cap_dau(noi_tuyen, ";"):
                tt, _, gt = m.partition(":")
                if tt.strip().lower() == thuoc_tinh and gt.strip():
                    qt = bool(re.search(r"!\s*important\s*$", gt, re.I))
                    gt = re.sub(r"\s*!\s*important\s*$", "", gt, flags=re.I)
                    ra.append((qt, (1, 0, 0, 0), 10 ** 6, KhaiBao(thuoc_tinh, chuan(gt), nut.dong, qt), None, "style=\"...\""))
        return ra

    def gia_tri_thang(self, nut, thuoc_tinh):
        """Giá trị trình duyệt dùng cho `thuoc_tinh` của phần tử, chỉ tính quy tắc của tác giả trang (tệp CSS và style nội tuyến):
        (giá trị, mô tả nguồn, ứng viên thắng hoặc None). Không có quy tắc nào: thuộc tính kế thừa lấy theo phần tử cha,
        trừ khi trình duyệt có sẵn kiểu riêng cho thẻ đó (màu và gạch chân của liên kết, cỡ chữ của tiêu đề, phông của nút...)."""
        uv = self._cac_ung_vien(nut, thuoc_tinh)
        if uv:
            tot = max(uv, key=lambda x: (x[0], x[1], x[2]))
            return tot[3].gia_tri, f"{tot[5]} (dòng {tot[3].dong}, độ ưu tiên {ghi_do_uu_tien(tot[1])}{', !important' if tot[0] else ''})", tot
        if thuoc_tinh in THUOC_TINH_UA.get(nut.ten, ()):
            return None, f"kiểu có sẵn của trình duyệt cho <{nut.ten}>", None
        if thuoc_tinh in THUOC_TINH_KE_THUA and nut.cha is not None and not nut.cha.ten.startswith("#"):
            gt, nguon, uv_cha = self.gia_tri_thang(nut.cha, thuoc_tinh)
            return gt, (f"kế thừa từ <{nut.cha.ten}>: {nguon}" if gt is not None else nguon), uv_cha
        return None, "chưa có quy tắc nào", None

    def kieu_thang(self, chon, mong_doi, ten_muc, so=1, trang=None):
        """Các phần tử khớp bộ chọn `chon` (cú pháp đã học, tính trên HTML) có ít nhất `so` phần tử, và với mỗi phần tử,
        quy tắc THẮNG cho từng thuộc tính (theo độ ưu tiên rồi thứ tự viết, kể cả kế thừa) cho giá trị trong `mong_doi`.
        Bắt lỗi xung đột: một quy tắc theo id, theo vùng (.hero a) hoặc !important đè quy tắc của lớp thành phần."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        t = self._trang(trang)
        if t is None:
            return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
        phan = tach_bo_chon(chuan_bo_chon(chon))
        ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)]
        loi = []
        if len(ds) < so:
            loi.append(f"Trang mới có {len(ds)} phần tử khớp {chon}, cần {so}.")
        for n in ds:
            for tt, mong in mong_doi.items():
                gt, nguon, uv = self.gia_tri_thang(n, tt)
                if gt is None or not cung_nghia(tt, gt, mong):
                    can = " hoặc ".join(map(str, mong)) if isinstance(mong, (tuple, list)) else str(mong)
                    hien = gt if gt is not None else "không đặt"
                    them = ""
                    if uv is not None:
                        thua = [x for x in self._cac_ung_vien(n, tt) if x is not uv and cung_nghia(tt, x[3].gia_tri, mong)]
                        if thua:
                            x = thua[-1]
                            them = (f"; quy tắc {x[5]} (dòng {x[3].dong}, độ ưu tiên {ghi_do_uu_tien(x[1])}) đúng giá trị nhưng bị thua")
                    loi.append(f"{n.ten_goi()} (\"{n.chu()[:28]}\"): {tt} thắng là {hien}, lấy từ {nguon}{them}; đề cần {can}.")
        return self._ghi(not loi, ten_muc, loi)

    def tuong_phan_quy_tac(self, chon_chu, toi_thieu, ten_muc, trang=None):
        """Ước lượng trên mã: màu chữ thắng của mỗi phần tử khớp `chon_chu` so với màu nền đặc thắng của chính nó
        hoặc của tổ tiên gần nhất có nền (không có thì nền trắng) đạt ít nhất `toi_thieu`. Số đo thật xem bằng DevTools hoặc bộ kiểm trình duyệt."""
        if self.css is None:
            return self._chua_co_css(ten_muc)
        t = self._trang(trang)
        phan = tach_bo_chon(chuan_bo_chon(chon_chu))
        ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)]
        if not ds:
            return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon_chu}."])
        loi = []
        for n in ds:
            chu, _, _ = self.gia_tri_thang(n, "color")
            nen, x = None, n
            while x is not None and not x.ten.startswith("#"):
                g, _, _ = self.gia_tri_thang(x, "background-color")
                if g is not None and doc_mau(g) and doc_mau(g)[3] == 1:
                    nen = g
                    break
                x = x.cha
            nen = nen or "#ffffff"
            if chu is None or not doc_mau(chu):
                loi.append(f"{n.ten_goi()}: chưa đọc được màu chữ thắng.")
                continue
            tl = ti_le_tuong_phan(chu, nen)
            if tl is None or tl < toi_thieu:
                loi.append(f"{n.ten_goi()} (\"{n.chu()[:28]}\"): chữ {chu} trên nền {nen} đạt {tl:.2f} : 1, cần từ {str(toi_thieu).replace('.', ',')} : 1.")
        return self._ghi(not loi, ten_muc, loi)

    # ---------- kết luận ----------
    def ket_luan(self, thoat=True):
        try:
            ten_tep = self.tep.relative_to(Path.cwd())
        except ValueError:
            ten_tep = self.tep
        print(f"Kiểm bài {self.ma_bai} - tệp: {ten_tep}" + (f" và {self.ten_css}" if self.css is not None else ""))
        moc = getattr(self, "_moc_nhom", {})
        for i, (dat, ten_muc, chi_tiet) in enumerate(self.kq):
            if i in moc:
                print(moc[i])
            print(("  Đạt       " if dat else "  Chưa đạt  ") + ten_muc)
            for d in chi_tiet:
                print("              - " + d)
        for d in dict.fromkeys(self.nhac):
            print("  Lưu ý     " + d)
        so_dat = sum(1 for d, _, _ in self.kq if d)
        tat_ca = so_dat == len(self.kq)
        print(f"Kết quả: {so_dat}/{len(self.kq)} mục đạt. " + ("Phần cấu trúc đã đạt." if tat_ca else "Bài chưa đạt, sửa các mục trên rồi chạy lại."))
        if tat_ca:
            print("Script chỉ đọc mã, không biết trang hiện ra sao. Còn ba việc:")
            print("  1. Gửi trang HTML tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload) và tệp CSS tới")
            print("     trình kiểm CSS (https://jigsaw.w3.org/css-validator/, chọn by file upload): không lỗi.")
            print("  2. Mở trang, F12, thẻ Elements, ngăn Computed: so kiểu tính toán với bảng Đầu ra của đề;")
            print("     bài có phông web: xem mục Rendered Fonts.")
            print("  3. Chế độ thiết bị 390 px: đọc được, không phải cuộn ngang.")
        if thoat:
            sys.exit(0 if tat_ca else 1)
        return tat_ca


# ======================================================================
# Bổ sung ở Session 06 (buổi thực hành "Xây dựng các thành phần web"). Không đổi hành vi các hàm phía trên.
# - Bốn thuộc tính hộp dạng đơn giản, giới thiệu ngắn ở buổi thực hành như kiến thức bổ sung (Session 07 dạy đầy đủ):
#   padding (một hoặc hai giá trị px), border và border-left (độ dày px, kiểu solid, màu), border-radius (một giá trị px).
# - Tính quy tắc thắng trên mã đã viết (độ ưu tiên so từng cột, rồi thứ tự viết, rồi kế thừa) để bắt xung đột độ ưu tiên.
# - Giá trị mong đợi cho padding, border, border-radius so theo nghĩa: Dem, Vien, BoGoc.
# ======================================================================
THUOC_TINH_BO_SUNG_S06 = ("padding", "border", "border-left", "border-radius")
THUOC_TINH_HOP_S07 = {"margin", "margin-top", "margin-right", "margin-bottom", "margin-left", "padding-top", "padding-right",
                      "padding-bottom", "padding-left", "border-top", "border-right", "border-bottom", "border-color",
                      "border-style", "border-width", "width", "height", "min-width", "max-width", "min-height", "max-height",
                      "box-sizing", "display", "position", "top", "right", "bottom", "left", "z-index"}
KIEU_NET = ("none", "hidden", "dotted", "dashed", "solid", "double", "groove", "ridge", "inset", "outset")
DO_DAY_TU_KHOA = ("thin", "medium", "thick")
# tên lớp đặt theo hình thức (màu, cỡ, vị trí, kiểu chữ) và từ tiếng Việt không dấu hay gặp trong tên lớp
TU_HINH_THUC = {"red", "blue", "green", "yellow", "purple", "violet", "orange", "pink", "black", "white", "gray", "grey", "brown",
                "big", "small", "large", "tiny", "huge", "bold", "italic", "center", "left", "right", "underline", "uppercase",
                "lowercase", "rounded", "border", "bg", "color", "px", "dark", "light"}
TU_VIET_KHONG_DAU = {"nut", "chinh", "phu", "tieu", "de", "khoi", "trich", "dan", "mau", "chu", "nen", "tim", "vang", "xanh",
                     "dam", "nghieng", "lon", "nho", "giua", "trai", "phai", "thong", "bao", "gia", "tiem", "trang", "dau",
                     "cuoi", "noi", "dung", "tac", "lien", "dich", "vu", "anh"}
THUOC_TINH_KE_THUA = {"color", "font-family", "font-size", "font-weight", "font-style", "line-height", "text-align", "text-transform"}
# kiểu có sẵn của trình duyệt (bảng kiểu mặc định của Chromium) làm phần tử KHÔNG lấy giá trị kế thừa từ cha
_UA_TIEU_DE = {"font-size", "font-weight"}
_UA_O_NHAP = {"font-family", "font-size", "font-weight", "font-style", "line-height", "color", "text-align", "text-transform",
              "background-color", "padding", "border", "border-radius"}
THUOC_TINH_UA = {"a": {"color", "text-decoration"}, "h1": _UA_TIEU_DE, "h2": _UA_TIEU_DE, "h3": _UA_TIEU_DE, "h4": _UA_TIEU_DE,
                 "h5": _UA_TIEU_DE, "h6": _UA_TIEU_DE, "strong": {"font-weight"}, "b": {"font-weight"}, "th": {"font-weight", "text-align"},
                 "em": {"font-style"}, "i": {"font-style"}, "cite": {"font-style"}, "small": {"font-size"},
                 "button": _UA_O_NHAP, "input": _UA_O_NHAP, "select": _UA_O_NHAP, "textarea": _UA_O_NHAP, "option": _UA_O_NHAP}


def _do_dai(x):
    """'12px' -> 12.0; '0' -> 0.0; khác -> None."""
    x = x.strip().lower()
    if re.fullmatch(r"-?[0-9]*\.?[0-9]+px", x):
        return float(x[:-2])
    if re.fullmatch(r"-?0*\.?0+", x):
        return 0.0
    return None


def kiem_gia_tri_s06(thuoc_tinh, gia_tri):
    """Lỗi làm trình duyệt bỏ khai báo (hoặc không vẽ gì) với bốn thuộc tính bổ sung; None nếu không có. Thuộc tính khác: None."""
    g = gia_tri.strip().lower()
    if not g or g in TU_KHOA_CHUNG or thuoc_tinh not in THUOC_TINH_BO_SUNG_S06:
        return None
    if thuoc_tinh in ("padding", "border-radius"):
        for p in g.replace("/", " ").split():
            if re.fullmatch(r"-?[0-9]*\.?[0-9]+", p) and float(p) != 0:
                return f"\"{p}\" thiếu đơn vị (viết {p}px); trình duyệt bỏ qua cả khai báo"
            if p.startswith("-") and thuoc_tinh == "padding":
                return f"\"{p}\" là giá trị âm; đệm không nhận giá trị âm, trình duyệt bỏ qua cả khai báo"
            if not re.fullmatch(r"-?[0-9]*\.?[0-9]+[a-z%]*", p):
                return f"\"{p}\" không phải số đo hợp lệ; trình duyệt bỏ qua cả khai báo"
        return None
    # border, border-left: độ dày, kiểu nét, màu (thứ tự tùy ý, mỗi phần nhiều nhất một lần)
    phan = tach_cap_dau(g, " ")
    phan = [p for p in phan if p]
    do_day = [p for p in phan if _do_dai(p) is not None or p in DO_DAY_TU_KHOA]
    kieu = [p for p in phan if p in KIEU_NET]
    mau = [p for p in phan if doc_mau(p)]
    la = [p for p in phan if p not in do_day and p not in kieu and p not in mau]
    if la:
        p = la[0]
        if re.fullmatch(r"[0-9]*\.?[0-9]+", p):
            return f"\"{p}\" thiếu đơn vị (viết {p}px); trình duyệt bỏ qua cả khai báo"
        if re.fullmatch(r"#[0-9a-z]*|[0-9a-f]{3}|[0-9a-f]{6}", p):
            return f"{kiem_gia_tri('color', p)}; trình duyệt bỏ qua cả khai báo"
        return f"\"{p}\" không phải độ dày, kiểu nét hay màu; trình duyệt bỏ qua cả khai báo"
    if len(do_day) > 1 or len(kieu) > 1 or len(mau) > 1:
        return "mỗi phần (độ dày, kiểu nét, màu) chỉ ghi một lần; trình duyệt bỏ qua cả khai báo"
    if any(p.startswith("-") for p in do_day):
        return "độ dày viền âm; trình duyệt bỏ qua cả khai báo"
    if not kieu or kieu[0] in ("none", "hidden"):
        return "thiếu kiểu nét (solid): khai báo hợp lệ nhưng không có kiểu nét thì trình duyệt không vẽ viền"
    return None


def pham_vi_gia_tri_s06(thuoc_tinh, gia_tri):
    """Phạm vi của phần bổ sung Session 06 (không tính lỗi giá trị): None nếu trong phạm vi."""
    g = gia_tri.strip().lower()
    if not g or kiem_gia_tri_s06(thuoc_tinh, g):
        return None   # lỗi giá trị đã báo ở mục giá trị hợp lệ
    if g in TU_KHOA_CHUNG:
        return None
    if thuoc_tinh == "padding":
        phan = g.split()
        if len(phan) > 2:
            return f"padding: {gia_tri} có {len(phan)} giá trị; buổi này chỉ dùng một giá trị (bốn phía bằng nhau) hoặc hai giá trị (trên dưới, trái phải)."
        for p in phan:
            if _do_dai(p) is None:
                return f"padding: {gia_tri}: buổi này đệm chỉ ghi bằng px."
        return None
    if thuoc_tinh == "border-radius":
        phan = g.split()
        if len(phan) != 1 or "/" in g:
            return f"border-radius: {gia_tri}: buổi này chỉ dùng một giá trị px cho cả bốn góc."
        return None if _do_dai(phan[0]) is not None else f"border-radius: {gia_tri}: buổi này bo góc chỉ ghi bằng px."
    phan = [p for p in tach_cap_dau(g, " ") if p]
    loi = []
    if not any(_do_dai(p) is not None for p in phan):
        loi.append("ghi rõ độ dày bằng px")
    if "solid" not in phan:
        loi.append("kiểu nét dùng solid")
    if not any(doc_mau(p) for p in phan):
        loi.append("ghi rõ màu bằng mã HEX")
    return f"{thuoc_tinh}: {gia_tri}: buổi này " + ", ".join(loi) + "." if loi else None


def do_uu_tien(bo_chon):
    """Độ ưu tiên của một bộ chọn đã học: (nội tuyến, id, lớp, thẻ). '*' không cộng cột nào."""
    phan = tach_bo_chon(chuan_bo_chon(bo_chon)) or []
    so_id = sum(len(re.findall(r"#[a-zA-Z_-][a-zA-Z0-9_-]*", p)) for _, p in phan)
    so_lop = sum(len(lop_cua(p)) for _, p in phan)
    so_the = sum(1 for _, p in phan if the_cua(p))
    return (0, so_id, so_lop, so_the)


def ghi_do_uu_tien(d):
    return "-".join(str(x) for x in d)


def _khop_ghep(nut, phan):
    """Phần tử khớp một bộ chọn ghép không có dấu nối (ví dụ a.btn.btn-primary, #lien-he, *)."""
    if nut is None or nut.ten.startswith("#"):
        return False
    the = the_cua(phan)
    if the and the != nut.ten:
        return False
    lop = set(nut.tt.get("class", "").split())
    if any(x not in lop for x in lop_cua(phan)):
        return False
    for m in re.findall(r"#([a-zA-Z_-][a-zA-Z0-9_-]*)", phan):
        if nut.tt.get("id") != m:
            return False
    return True


def khop_phan_tu(nut, phan):
    """Phần tử `nut` (cây của kiem_html) khớp bộ chọn đã tách bằng tach_bo_chon (hậu duệ và con trực tiếp)."""
    if not phan or not _khop_ghep(nut, phan[-1][1]):
        return False
    if len(phan) == 1:
        return True
    noi = phan[-1][0]
    con_lai = phan[:-1]
    x = nut.cha
    if noi == ">":
        return khop_phan_tu(x, con_lai)
    while x is not None and not x.ten.startswith("#"):
        if khop_phan_tu(x, con_lai):
            return True
        x = x.cha
    return False


class Dem:
    """Giá trị mong đợi cho padding, so theo nghĩa: Dem("10px 22px") nhận "10px 22px"; Dem("16px") nhận "16px"."""

    def __init__(self, gia_tri):
        self.gia_tri = gia_tri
        self.bon = Dem.bon_phia(gia_tri)

    @staticmethod
    def bon_phia(g):
        p = [_do_dai(x) for x in g.split()]
        if not p or None in p or len(p) > 4:
            return None
        p = p + [None] * (4 - len(p))
        tren, phai, duoi, trai = p
        phai = tren if phai is None else phai
        duoi = tren if duoi is None else duoi
        trai = phai if trai is None else trai
        return (tren, phai, duoi, trai)

    def __call__(self, thuc):
        return self.bon is not None and Dem.bon_phia(thuc) == self.bon

    def __str__(self):
        return self.gia_tri


class Vien:
    """Giá trị mong đợi cho border, border-left: Vien("2px solid #4b2a75") nhận mọi thứ tự viết, màu viết cách nào cũng được."""

    def __init__(self, gia_tri):
        self.gia_tri = gia_tri
        self.phan = Vien.doc(gia_tri)

    @staticmethod
    def doc(g):
        phan = [p for p in tach_cap_dau(g.strip().lower(), " ") if p]
        do_day = [_do_dai(p) for p in phan if _do_dai(p) is not None]
        kieu = [p for p in phan if p in KIEU_NET]
        mau = [doc_mau(p) for p in phan if doc_mau(p)]
        if len(do_day) != 1 or len(kieu) != 1 or len(mau) != 1 or len(phan) != 3:
            return None
        return (do_day[0], kieu[0], mau[0])

    def __call__(self, thuc):
        return self.phan is not None and Vien.doc(thuc) == self.phan

    def __str__(self):
        return self.gia_tri


class BoGoc:
    """Giá trị mong đợi cho border-radius một giá trị px."""

    def __init__(self, gia_tri):
        self.gia_tri = gia_tri
        self.so = _do_dai(gia_tri)

    def __call__(self, thuc):
        p = thuc.split()
        return len(p) == 1 and _do_dai(p[0]) == self.so

    def __str__(self):
        return self.gia_tri



# ======================================================================
# Bổ sung ở Session 10 (buổi thực hành "Xây dựng trang web có bố cục Flexbox"). Không đổi hành vi các hàm phía trên:
# mọi hàm mới có tên riêng (đuôi _s10) hoặc tên mới, được gắn thêm vào BaiKiemCss ở cuối tệp.
# - Phạm vi CSS tới Session 09: Session 05; mô hình hộp, định vị, đơn vị px, rem, em, %, vw, vh (Session 07); box-shadow một
#   bóng (bổ sung của buổi thực hành Session 08); Flexbox (Session 09): display: flex, flex-direction, flex-wrap, flex-flow, gap,
#   row-gap, column-gap, justify-content, align-items, align-content, flex-grow, flex-shrink, flex-basis, flex; list-style.
#   Cấm: float, clear, Grid, media query (Session 11), inline-block để xếp hàng, !important, bộ chọn id.
# - Quy tắc thắng tính cả cách viết gọn: flex (grow, shrink, basis) và gap (row-gap, column-gap).
# - hop_linh_hoat: display: flex thắng ở ĐÚNG phần tử cha, cùng các thuộc tính của hộp, số con trực tiếp; báo khi display: flex
#   đặt nhầm cho con hay cho tổ tiên. phan_tu_co_gian: hệ số giãn và kích thước cơ sở thắng của phần tử con.
#   khong_dat_thuoc_tinh: phần tử không bị quy tắc nào đặt thuộc tính cấm (bề rộng cố định, lề thay cho gap...).
# ======================================================================
THUOC_TINH_HOP_S10 = {"margin", "margin-top", "margin-right", "margin-bottom", "margin-left", "padding", "padding-top",
                      "padding-right", "padding-bottom", "padding-left", "border", "border-top", "border-right", "border-bottom",
                      "border-left", "border-width", "border-style", "border-color", "border-radius", "width", "height",
                      "box-sizing", "position", "top", "right", "bottom", "left", "z-index"}
THUOC_TINH_FLEX_S10 = {"display", "flex-direction", "flex-wrap", "flex-flow", "gap", "row-gap", "column-gap", "justify-content",
                       "align-items", "align-content", "flex", "flex-grow", "flex-shrink", "flex-basis"}
THUOC_TINH_KHAC_S10 = {"list-style", "box-shadow"}
THUOC_TINH_DA_HOC_S10 = set(THUOC_TINH_DA_HOC_S05) | THUOC_TINH_HOP_S10 | THUOC_TINH_FLEX_S10 | THUOC_TINH_KHAC_S10
DON_VI_S10 = ("px", "rem", "em", "%", "vw", "vh")
DON_VI_CSS_S10 = ("px", "rem", "em", "%", "vw", "vh", "vmin", "vmax", "pt", "pc", "cm", "mm", "in", "ex", "ch", "fr")
GOI_Y_CHUA_HOC_S10 = {
    "float": "môn không dùng float để dàn trang; xếp hàng bằng Flexbox (Session 09)",
    "clear": "môn không dùng float để dàn trang; xếp hàng bằng Flexbox (Session 09)",
    "grid": "môn không dạy CSS Grid", "grid-template-columns": "môn không dạy CSS Grid", "grid-template-rows": "môn không dạy CSS Grid",
    "grid-template-areas": "môn không dạy CSS Grid", "grid-column": "môn không dạy CSS Grid", "grid-row": "môn không dạy CSS Grid",
    "grid-area": "môn không dạy CSS Grid", "grid-gap": "môn không dạy CSS Grid", "grid-auto-flow": "môn không dạy CSS Grid",
    "order": "chưa học (Session 09 chỉ nhắc ở phần tự học thêm)", "align-self": "chưa học (Session 09 chỉ nhắc ở phần tự học thêm)",
    "min-width": "chưa học", "max-width": "chưa học", "min-height": "chưa học", "max-height": "chưa học",
    "overflow": "chưa học; trang không cuộn ngang nhờ bố cục co giãn, không nhờ cắt bớt nội dung",
    "overflow-x": "chưa học; trang không cuộn ngang nhờ bố cục co giãn, không nhờ cắt bớt nội dung",
    "overflow-y": "chưa học", "object-fit": "chưa học", "vertical-align": "chưa học",
    "list-style-type": "chưa học (Session 09 dùng list-style: none)",
}
GIA_TRI_TU_KHOA_S10 = {
    "display": ("block", "inline", "inline-block", "flex", "inline-flex", "grid", "inline-grid", "none", "table", "table-row",
                "table-cell", "contents", "list-item", "flow-root"),
    "flex-direction": ("row", "row-reverse", "column", "column-reverse"),
    "flex-wrap": ("nowrap", "wrap", "wrap-reverse"),
    "justify-content": ("flex-start", "flex-end", "center", "space-between", "space-around", "space-evenly", "start", "end",
                        "left", "right", "normal", "stretch"),
    "align-items": ("stretch", "flex-start", "flex-end", "center", "baseline", "start", "end", "normal", "self-start", "self-end"),
    "align-content": ("stretch", "flex-start", "flex-end", "center", "space-between", "space-around", "space-evenly", "start",
                      "end", "normal", "baseline"),
    "box-sizing": ("content-box", "border-box"),
    "position": ("static", "relative", "absolute", "fixed", "sticky"),
}
GIA_TRI_DA_HOC_S10 = {
    "display": ("block", "inline", "flex"),
    "justify-content": ("flex-start", "flex-end", "center", "space-between", "space-around", "space-evenly"),
    "align-items": ("stretch", "flex-start", "flex-end", "center", "baseline"),
    "align-content": ("stretch", "flex-start", "flex-end", "center", "space-between", "space-around", "space-evenly"),
}
Z_INDEX_TOI_DA_S10 = 100


def _do_dai_s10(x):
    """'1.5rem' -> (1.5, 'rem'); '0' -> (0.0, 'px'); '24px' -> (24.0, 'px'); khác -> None (kể cả số không đơn vị khác 0)."""
    x = x.strip().lower()
    m = re.fullmatch(r"(-?[0-9]*\.?[0-9]+)([a-z%]*)", x)
    if not m:
        return None
    so, dv = float(m.group(1)), m.group(2)
    if not dv:
        return (so, "px") if so == 0 else None
    return so, dv


def px_s10(x):
    """Đổi một độ dài sang px để so: px giữ nguyên, rem nhân 16 (cỡ chữ mặc định), 0 là 0; khác (%, em, auto...) -> None."""
    d = _do_dai_s10(str(x))
    if d is None:
        return None
    so, dv = d
    if so == 0:
        return 0.0
    if dv == "px":
        return so
    if dv == "rem":
        return so * 16
    return None


def _la_so_khong_don_vi(p):
    return re.fullmatch(r"-?[0-9]*\.?[0-9]+", p) is not None


def _mot_do_dai_s10(tt, p, am=True, tu_khoa=()):
    """Lỗi của một phần độ dài (trình duyệt bỏ cả khai báo), hoặc None."""
    if p in tu_khoa:
        return None
    if _la_so_khong_don_vi(p) and float(p) != 0:
        return f"\"{p}\" thiếu đơn vị (viết {p}px hoặc {p}rem); trình duyệt bỏ qua cả khai báo"
    d = _do_dai_s10(p)
    if d is None:
        return f"\"{p}\" không phải số đo hợp lệ; trình duyệt bỏ qua cả khai báo"
    if d[1] not in DON_VI_CSS_S10:
        return f"\"{p}\": đơn vị {d[1]} không có trong CSS; trình duyệt bỏ qua cả khai báo"
    if not am and d[0] < 0:
        return f"\"{p}\" là giá trị âm; {tt} không nhận giá trị âm, trình duyệt bỏ qua cả khai báo"
    return None


def _doc_flex(g):
    """Giá trị của flex viết gọn -> (grow, shrink, basis) dạng chuỗi, hoặc None nếu viết sai (trình duyệt bỏ cả khai báo).
    Một số: hệ số giãn, cơ sở 0%; hai số: giãn, co, cơ sở 0%; một độ dài: giãn 1, co 1; ba phần: giãn, co, cơ sở."""
    g = g.strip().lower()
    if g == "none":
        return ("0", "0", "auto")
    if g == "auto":
        return ("1", "1", "auto")
    if g == "initial":
        return ("0", "1", "auto")
    phan = g.split()
    if not 1 <= len(phan) <= 3:
        return None
    if len(phan) == 3 and all(_la_so_khong_don_vi(p) for p in phan) and float(phan[2]) == 0:
        phan = phan[:2] + ["0px"]   # số 0 không đơn vị đứng sau hai hệ số là kích thước cơ sở
    so = [p for p in phan if _la_so_khong_don_vi(p)]
    co_so = [p for p in phan if not _la_so_khong_don_vi(p)]
    if len(co_so) > 1 or len(so) > 2:
        return None
    b = None
    if co_so:
        b = co_so[0]
        if b not in ("auto", "content") and (_do_dai_s10(b) is None or _do_dai_s10(b)[0] < 0 or b.endswith("fr")):
            return None
        if len(phan) == 3 and phan[1] == b:
            return None   # kích thước cơ sở đứng đầu hoặc cuối, không chen giữa hai hệ số
    if any(float(x) < 0 for x in so):
        return None
    if not so:
        return ("1", "1", b)
    if len(so) == 1:
        return (so[0], "1", b if b is not None else "0%")
    return (so[0], so[1], b if b is not None else "0%")


def kiem_gia_tri_s10(thuoc_tinh, gia_tri):
    """Lỗi làm trình duyệt bỏ cả khai báo (hoặc không vẽ gì) với các thuộc tính hộp, định vị, Flexbox; None nếu không có.
    Thuộc tính khác: None (đã có kiem_gia_tri)."""
    g = gia_tri.strip().lower()
    tt = thuoc_tinh
    if not g or g in TU_KHOA_CHUNG:
        return None
    if tt in GIA_TRI_TU_KHOA_S10:
        hop = GIA_TRI_TU_KHOA_S10[tt]
        return None if g in hop else f"\"{gia_tri}\" không phải giá trị của {tt}; trình duyệt bỏ qua cả khai báo"
    if tt in ("margin", "padding") or tt.startswith("margin-") or tt.startswith("padding-"):
        phan = g.split()
        rieng = tt not in ("margin", "padding")
        if (rieng and len(phan) != 1) or not 1 <= len(phan) <= 4:
            return f"{tt} nhận " + ("đúng một giá trị" if rieng else "1 đến 4 giá trị") + "; trình duyệt bỏ qua cả khai báo"
        la_le = tt.startswith("margin")
        for p in phan:
            loi = _mot_do_dai_s10(tt, p, am=la_le, tu_khoa=("auto",) if la_le else ())
            if loi:
                return loi
        return None
    if tt in ("width", "height"):
        if len(g.split()) != 1:
            return f"{tt} nhận một giá trị; trình duyệt bỏ qua cả khai báo"
        return _mot_do_dai_s10(tt, g, am=False, tu_khoa=("auto",))
    if tt in ("top", "right", "bottom", "left"):
        if len(g.split()) != 1:
            return f"{tt} nhận một giá trị; trình duyệt bỏ qua cả khai báo"
        return _mot_do_dai_s10(tt, g, tu_khoa=("auto",))
    if tt == "z-index":
        return None if g == "auto" or re.fullmatch(r"-?[0-9]+", g) else f"\"{gia_tri}\": z-index nhận số nguyên; trình duyệt bỏ qua cả khai báo"
    if tt in ("border", "border-top", "border-right", "border-bottom", "border-left"):
        phan = [p for p in tach_cap_dau(g, " ") if p]
        do_day = [p for p in phan if p in DO_DAY_TU_KHOA or _do_dai_s10(p) is not None]
        kieu = [p for p in phan if p in KIEU_NET]
        mau = [p for p in phan if doc_mau(p) or p in ("currentcolor", "transparent")]
        la = [p for p in phan if p not in do_day and p not in kieu and p not in mau]
        if la:
            p = la[0]
            if _la_so_khong_don_vi(p):
                return f"\"{p}\" thiếu đơn vị (viết {p}px); trình duyệt bỏ qua cả khai báo"
            if re.fullmatch(r"#[0-9a-z]*|[0-9a-f]{3}|[0-9a-f]{6}", p):
                return f"{kiem_gia_tri('color', p)}; trình duyệt bỏ qua cả khai báo"
            return f"\"{p}\" không phải độ dày, kiểu nét hay màu; trình duyệt bỏ qua cả khai báo"
        if len(do_day) > 1 or len(kieu) > 1 or len(mau) > 1:
            return "mỗi phần (độ dày, kiểu nét, màu) chỉ ghi một lần; trình duyệt bỏ qua cả khai báo"
        if any(p.startswith("-") for p in do_day):
            return "độ dày viền âm; trình duyệt bỏ qua cả khai báo"
        if not kieu or kieu[0] in ("none", "hidden"):
            return "thiếu kiểu nét (solid): khai báo hợp lệ nhưng không có kiểu nét thì trình duyệt không vẽ viền"
        return None
    if tt == "border-radius":
        phan = g.replace("/", " ").split()
        if not 1 <= len(phan) <= 8:
            return "border-radius nhận 1 đến 4 giá trị; trình duyệt bỏ qua cả khai báo"
        for p in phan:
            loi = _mot_do_dai_s10(tt, p, am=False)
            if loi:
                return loi
        return None
    if tt == "border-width":
        phan = g.split()
        if not 1 <= len(phan) <= 4:
            return "border-width nhận 1 đến 4 giá trị; trình duyệt bỏ qua cả khai báo"
        for p in phan:
            loi = _mot_do_dai_s10(tt, p, am=False, tu_khoa=DO_DAY_TU_KHOA)
            if loi:
                return loi
        return None
    if tt == "border-style":
        phan = g.split()
        if 1 <= len(phan) <= 4 and all(p in KIEU_NET for p in phan):
            return None
        return f"\"{gia_tri}\" không phải kiểu nét ({', '.join(KIEU_NET)}); trình duyệt bỏ qua cả khai báo"
    if tt == "border-color":
        phan = [p for p in tach_cap_dau(g, " ") if p]
        sai = [p for p in phan if not doc_mau(p) and p not in ("currentcolor", "transparent")]
        return f"{kiem_gia_tri('color', sai[0])}; trình duyệt bỏ qua cả khai báo" if sai else None
    if tt == "flex-flow":
        phan = g.split()
        huong = [p for p in phan if p in GIA_TRI_TU_KHOA_S10["flex-direction"]]
        dong = [p for p in phan if p in GIA_TRI_TU_KHOA_S10["flex-wrap"]]
        if 1 <= len(phan) <= 2 and len(huong) <= 1 and len(dong) <= 1 and len(huong) + len(dong) == len(phan):
            return None
        return f"\"{gia_tri}\": flex-flow ghi hướng và cách xuống dòng (ví dụ row wrap); trình duyệt bỏ qua cả khai báo"
    if tt in ("gap", "row-gap", "column-gap"):
        phan = g.split()
        if not 1 <= len(phan) <= (2 if tt == "gap" else 1):
            return f"{tt} nhận " + ("một hoặc hai giá trị" if tt == "gap" else "một giá trị") + "; trình duyệt bỏ qua cả khai báo"
        for p in phan:
            loi = _mot_do_dai_s10(tt, p, am=False, tu_khoa=("normal",))
            if loi:
                return loi
        return None
    if tt in ("flex-grow", "flex-shrink"):
        if _la_so_khong_don_vi(g) and float(g) >= 0:
            return None
        return f"\"{gia_tri}\": {tt} nhận một số không âm, không đơn vị (ví dụ 1); trình duyệt bỏ qua cả khai báo"
    if tt == "flex-basis":
        if len(g.split()) != 1:
            return "flex-basis nhận một giá trị; trình duyệt bỏ qua cả khai báo"
        return _mot_do_dai_s10(tt, g, am=False, tu_khoa=("auto", "content"))
    if tt == "flex":
        if _doc_flex(g) is not None:
            return None
        phan = g.split()
        if len(phan) == 3 and _la_so_khong_don_vi(phan[2]) and float(phan[2]) != 0:
            return (f"\"{gia_tri}\": số cuối của flex là kích thước cơ sở, cần đơn vị (viết {phan[2]}px); "
                    "trình duyệt bỏ qua cả khai báo")
        return f"\"{gia_tri}\": flex viết hệ số giãn, hệ số co, kích thước cơ sở (ví dụ 1 1 240px); trình duyệt bỏ qua cả khai báo"
    if tt == "box-shadow":
        if g == "none":
            return None
        for bong in tach_cap_dau(g, ","):
            for p in [x for x in tach_cap_dau(bong.strip(), " ") if x]:
                if _la_so_khong_don_vi(p) and float(p) != 0:
                    return f"\"{p}\" thiếu đơn vị (viết {p}px); trình duyệt bỏ qua cả khai báo"
        return None
    return None


def pham_vi_gia_tri_s10(thuoc_tinh, gia_tri):
    """Phạm vi tới Session 09 của các thuộc tính hộp, định vị, Flexbox (không tính lỗi giá trị): None nếu trong phạm vi."""
    g = gia_tri.strip().lower()
    tt = thuoc_tinh
    if not g or g in TU_KHOA_CHUNG or kiem_gia_tri(tt, g) or kiem_gia_tri_s10(tt, g):
        return None
    if tt == "display" and g not in GIA_TRI_DA_HOC_S10["display"]:
        if g in ("grid", "inline-grid"):
            return f"display: {gia_tri}: môn không dạy CSS Grid; xếp hàng bằng Flexbox."
        if g == "inline-block":
            return "display: inline-block: môn không dùng inline-block để xếp hàng (Session 09 chỉ nhắc tên); dùng display: flex ở phần tử cha."
        if g.startswith("table"):
            return f"display: {gia_tri}: không dùng kiểu bảng để dàn trang."
        return f"display: {gia_tri}: chưa học (đã học: block, inline, flex)."
    if tt in ("justify-content", "align-items", "align-content") and g not in GIA_TRI_DA_HOC_S10[tt]:
        return f"{tt}: {gia_tri}: giá trị chưa học (đã học: {', '.join(GIA_TRI_DA_HOC_S10[tt])})."
    if tt == "z-index" and g != "auto" and abs(int(g)) > Z_INDEX_TOI_DA_S10:
        return (f"z-index: {gia_tri} rất lớn; số to không thắng được khi phần tử nằm trong ngữ cảnh xếp chồng khác (Session 07). "
                f"Dùng số nhỏ (tới {Z_INDEX_TOI_DA_S10}).")
    if tt == "box-shadow" and len(tach_cap_dau(g, ",")) > 1:
        return "box-shadow: dùng một bóng đổ (không ghép nhiều bóng bằng dấu phẩy)."
    if tt == "box-shadow" and "inset" in g.split():
        return "box-shadow: dùng bóng đổ ra ngoài, không dùng inset."
    if tt in THUOC_TINH_HOP_S10 or tt in ("gap", "row-gap", "column-gap", "flex-basis", "flex", "box-shadow"):
        for p in g.replace("/", " ").replace(",", " ").split():
            if p in ("auto", "content", "normal", "none") or p in DO_DAY_TU_KHOA or p in KIEU_NET or doc_mau(p) or _la_so_khong_don_vi(p):
                continue
            d = _do_dai_s10(p)
            if d and d[1] not in DON_VI_S10:
                return f"{tt}: {gia_tri}: đơn vị {d[1]} chưa học (đã học: {', '.join(DON_VI_S10)})."
            if d and d[0] < 0 and tt.startswith("margin"):
                return f"{tt}: {gia_tri}: lề âm không dùng ở môn này (khoảng cách giữa các phần tử đặt bằng gap ở hộp cha)."
    return None


def _cac_ung_vien_s10(bk, nut, cac_thuoc_tinh):
    """Mọi khai báo hợp lệ của các thuộc tính trong `cac_thuoc_tinh` nhắm tới phần tử `nut` (tệp CSS và style nội tuyến):
    [(quan trọng, độ ưu tiên, thứ tự quy tắc, thứ tự khai báo, khai báo, quy tắc hoặc None, bộ chọn)]."""
    ra = []
    if bk.css is not None:
        for thu_tu, q in enumerate(bk.css.quy_tac):
            if q.lenh_at:
                continue
            for b in q.cac_bo_chon:
                phan = tach_bo_chon(b) if b else None
                if not phan or not khop_phan_tu(nut, phan):
                    continue
                for i, k in enumerate(q.khai_bao):
                    if k.thuoc_tinh in cac_thuoc_tinh and not kiem_gia_tri(k.thuoc_tinh, k.gia_tri) and not kiem_gia_tri_s10(k.thuoc_tinh, k.gia_tri):
                        ra.append((k.quan_trong, do_uu_tien(b), thu_tu, i, k, q, b))
    noi_tuyen = nut.tt.get("style")
    if noi_tuyen:
        for i, m in enumerate(tach_cap_dau(noi_tuyen, ";")):
            tt, _, gt = m.partition(":")
            tt = tt.strip().lower()
            if tt in cac_thuoc_tinh and gt.strip():
                qt = bool(re.search(r"!\s*important\s*$", gt, re.I))
                gt = re.sub(r"\s*!\s*important\s*$", "", gt, flags=re.I)
                ra.append((qt, (1, 0, 0, 0), 10 ** 6, i, KhaiBao(tt, chuan(gt), nut.dong, qt), None, "style=\"...\""))
    return ra


def _khoa_s10(x):
    return x[:4]


def _nguon_s10(uv):
    return f"{uv[6]} (dòng {uv[4].dong}, độ ưu tiên {ghi_do_uu_tien(uv[1])}{', !important' if uv[0] else ''})"


def gia_tri_thang_s10(self, nut, thuoc_tinh):
    """Như gia_tri_thang() của Session 06, nhưng bỏ qua khai báo không hợp lệ của thuộc tính hộp, định vị, Flexbox và lấy khai báo
    viết sau khi một quy tắc khai báo cùng thuộc tính hai lần. Trả (giá trị, mô tả nguồn, ứng viên thắng hoặc None)."""
    uv = _cac_ung_vien_s10(self, nut, (thuoc_tinh,))
    if uv:
        tot = max(uv, key=_khoa_s10)
        return tot[4].gia_tri, _nguon_s10(tot), tot
    if thuoc_tinh in THUOC_TINH_UA.get(nut.ten, ()):
        return None, f"kiểu có sẵn của trình duyệt cho <{nut.ten}>", None
    if thuoc_tinh in THUOC_TINH_KE_THUA and nut.cha is not None and not nut.cha.ten.startswith("#"):
        gt, nguon, uv_cha = self.gia_tri_thang_s10(nut.cha, thuoc_tinh)
        return gt, (f"kế thừa từ <{nut.cha.ten}>: {nguon}" if gt is not None else nguon), uv_cha
    return None, "chưa có quy tắc nào", None


def gia_tri_flex_s10(self, nut):
    """Hệ số giãn, hệ số co, kích thước cơ sở thắng của phần tử, tính cả flex viết gọn:
    {'grow': (giá trị, nguồn), 'shrink': (...), 'basis': (...)}; chưa đặt thì là giá trị mặc định 0, 1, auto."""
    uv = _cac_ung_vien_s10(self, nut, ("flex", "flex-grow", "flex-shrink", "flex-basis"))
    ra = {}
    for i, ten in enumerate(("grow", "shrink", "basis")):
        cac = [x for x in uv if x[4].thuoc_tinh in ("flex", f"flex-{ten}")]
        if not cac:
            ra[ten] = (("0", "1", "auto")[i], "mặc định")
            continue
        tot = max(cac, key=_khoa_s10)
        gt = _doc_flex(tot[4].gia_tri)[i] if tot[4].thuoc_tinh == "flex" else tot[4].gia_tri.strip().lower()
        ra[ten] = (gt, _nguon_s10(tot) + (f", viết gọn flex: {tot[4].gia_tri}" if tot[4].thuoc_tinh == "flex" else ""))
    return ra


def gia_tri_gap_s10(self, nut):
    """Khoảng cách giữa hai dòng và giữa hai phần tử cùng dòng thắng của hộp: {'row': (giá trị, nguồn), 'column': (...)}."""
    uv = _cac_ung_vien_s10(self, nut, ("gap", "row-gap", "column-gap"))
    ra = {}
    for i, ten in enumerate(("row", "column")):
        cac = [x for x in uv if x[4].thuoc_tinh in ("gap", f"{ten}-gap")]
        if not cac:
            ra[ten] = ("normal", "chưa đặt (0)")
            continue
        tot = max(cac, key=_khoa_s10)
        g = tot[4].gia_tri.strip().lower()
        if tot[4].thuoc_tinh == "gap":
            p = g.split()
            g = p[i] if len(p) == 2 else p[0]
        ra[ten] = (g, _nguon_s10(tot))
    return ra


def _cung_nghia_s10(tt, thuc, mong):
    """So theo nghĩa như cung_nghia(), thêm độ dài (px và rem quy về px) cho các thuộc tính hộp, Flexbox."""
    if isinstance(mong, (tuple, list)):
        return any(_cung_nghia_s10(tt, thuc, m) for m in mong)
    if callable(mong):
        return bool(mong(thuc))
    if cung_nghia(tt, thuc, mong):
        return True
    a, b = px_s10(str(thuc)), px_s10(str(mong))
    return a is not None and b is not None and abs(a - b) < 0.01


def hop_linh_hoat(self, chon, ten_muc, mong=None, con=None, so_con=None, trang=None):
    """Mọi phần tử khớp `chon` là hộp linh hoạt: display thắng là flex. `mong` = {thuộc tính của hộp: giá trị} so với quy tắc thắng
    (gap so cả khoảng giữa hai dòng và giữa hai phần tử cùng dòng; độ dài px và rem quy về px). `con`, `so_con`: hộp có đúng
    `so_con` con trực tiếp khớp bộ chọn `con` (một chuỗi hoặc bộ nhiều bộ chọn), và không có con trực tiếp nào khác (hộp linh hoạt chỉ xếp con trực tiếp).
    Khi display: flex chưa thắng ở phần tử này, báo quy tắc đặt display: flex nhầm cho con hoặc cho tổ tiên của nó."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    phan = tach_bo_chon(chuan_bo_chon(chon))
    ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)]
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi = []
    for n in ds:
        gt, nguon, _ = self.gia_tri_thang_s10(n, "display")
        ten = f"{n.ten_goi()} ({chon})"
        if (gt or "").strip().lower() != "flex":
            hien = f"{gt}, lấy từ {nguon}" if gt is not None else "không đặt (các con vẫn xếp chồng từ trên xuống)"
            loi.append(f"{ten}: display thắng là {hien}; cần flex.")
            for c in n.phan_tu_con():
                g2, n2, _ = self.gia_tri_thang_s10(c, "display")
                if (g2 or "").strip().lower() == "flex":
                    loi.append(f"{n2} đặt display: flex cho {c.ten_goi()}, là CON của {chon}: mỗi con thành một hộp riêng, "
                               f"các con vẫn không xếp hàng. Đặt display: flex cho chính phần tử cha {chon}.")
                    break
            x = n.cha
            while x is not None and not x.ten.startswith("#"):
                g2, n2, _ = self.gia_tri_thang_s10(x, "display")
                if (g2 or "").strip().lower() == "flex":
                    loi.append(f"{n2} đặt display: flex cho {x.ten_goi()}, là tổ tiên của {chon}: hộp linh hoạt chỉ xếp con trực tiếp, "
                               f"không xếp các con của {chon}.")
                    break
                x = x.cha
            continue
        for tt, can in (mong or {}).items():
            can_ghi = " hoặc ".join(map(str, can)) if isinstance(can, (tuple, list)) else str(can)
            if tt == "gap":
                gap = self.gia_tri_gap_s10(n)
                for huong, nhan in (("row", "giữa hai dòng"), ("column", "giữa hai phần tử cùng dòng")):
                    g, ng = gap[huong]
                    if g == "normal" or not _cung_nghia_s10("gap", g, can):
                        loi.append(f"{ten}: khoảng cách {nhan} là {g if g != 'normal' else '0'}, lấy từ {ng}; đề cần {can_ghi}.")
                continue
            g, ng, _ = self.gia_tri_thang_s10(n, tt)
            if g is None or not _cung_nghia_s10(tt, g, can):
                hien = f"{g}, lấy từ {ng}" if g is not None else "không đặt (giá trị mặc định)"
                loi.append(f"{ten}: {tt} thắng là {hien}; đề cần {can_ghi}.")
        if con is not None:
            cac_chon = [con] if isinstance(con, str) else list(con)
            ghi_con = " hoặc ".join(cac_chon)
            cac_pc = [tach_bo_chon(chuan_bo_chon(x)) for x in cac_chon]
            cac_con = n.phan_tu_con()
            khop = [c for c in cac_con if any(pc and khop_phan_tu(c, pc) for pc in cac_pc)]
            if so_con is not None and len(khop) != so_con:
                loi.append(f"{ten} có {len(khop)} con trực tiếp khớp {ghi_con}, cần {so_con}.")
            la = [c for c in cac_con if c not in khop]
            if la:
                loi.append(f"{ten}: con trực tiếp {la[0].ten_goi()} không khớp {ghi_con}; hộp linh hoạt xếp mọi con trực tiếp, "
                           f"phần tử bọc thêm ở giữa làm các phần tử bên trong không còn là phần tử linh hoạt.")
    return self._ghi(not loi, ten_muc, loi)


def phan_tu_co_gian(self, chon, ten_muc, gian_toi_thieu=1, co_so=None, so=1, trang=None):
    """Mọi phần tử khớp `chon` (ít nhất `so` phần tử) có hệ số giãn thắng từ `gian_toi_thieu` trở lên và, nếu có `co_so`
    (độ dài như '240px', hoặc bộ (nhỏ nhất, lớn nhất) theo px), kích thước cơ sở thắng đúng giá trị đó. Tính cả flex viết gọn.
    Kích thước cơ sở 0% (flex: 1) hay auto được báo kèm hệ quả."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    phan = tach_bo_chon(chuan_bo_chon(chon))
    ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)]
    loi = []
    if len(ds) < so:
        loi.append(f"Trang mới có {len(ds)} phần tử khớp {chon}, cần {so}.")
    da_bao = set()
    for n in ds:
        f = self.gia_tri_flex_s10(n)
        gian, ng = f["grow"]
        if float(gian) < gian_toi_thieu:
            m = (f"{chon}: hệ số giãn thắng là {gian} ({ng}); cần từ {gian_toi_thieu} để các phần tử chia nhau chỗ thừa của dòng, "
                 "không để trống một khoảng ở cuối dòng.")
            if m not in da_bao:
                da_bao.add(m)
                loi.append(m)
        if co_so is not None:
            b, nb = f["basis"]
            px = px_s10(b)
            if isinstance(co_so, (tuple, list)):
                dung = px is not None and co_so[0] <= px <= co_so[1]
                can = f"từ {co_so[0]:g}px đến {co_so[1]:g}px"
            else:
                dung = px is not None and px_s10(co_so) is not None and abs(px - px_s10(co_so)) < 0.01
                can = co_so
            if not dung:
                them = ""
                if b in ("0%", "0", "0px"):
                    them = (" Kích thước cơ sở 0 (như flex: 1): mọi phần tử bắt đầu từ 0 nên chen nhau trên một dòng, chỉ xuống dòng khi "
                            "không còn chỗ cho chữ dài nhất; số phần tử mỗi dòng theo độ dài chữ, không theo bản thiết kế.")
                elif b == "auto":
                    them = " Kích thước cơ sở auto: theo nội dung, số phần tử mỗi dòng phụ thuộc độ dài chữ, không theo bản thiết kế."
                m = f"{chon}: kích thước cơ sở thắng là {b} ({nb}); đề cần {can}.{them}"
                if m not in da_bao:
                    da_bao.add(m)
                    loi.append(m)
    return self._ghi(not loi, ten_muc, loi)


def khong_dat_thuoc_tinh(self, chon, cac_thuoc_tinh, ten_muc, goi_y="", trang=None):
    """Không quy tắc nào (tệp CSS hay style nội tuyến) đặt các thuộc tính trong `cac_thuoc_tinh` cho phần tử khớp `chon`,
    trừ giá trị không gây tác dụng (0, auto, none). Dùng cho: bề rộng cố định của thẻ, lề thay cho gap, float."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    phan = tach_bo_chon(chuan_bo_chon(chon))
    ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)]
    loi, da = [], set()
    for n in ds:
        for uv in _cac_ung_vien_s10(self, n, tuple(cac_thuoc_tinh)):
            k = uv[4]
            g = k.gia_tri.strip().lower()
            if all(p in ("0", "auto", "none", "0px", "initial") for p in g.split()):
                continue
            m = f"Dòng {k.dong}: \"{uv[6]}\" đặt {k.thuoc_tinh}: {k.gia_tri} cho {chon}. {goi_y}".strip()
            if m not in da:
                da.add(m)
                loi.append(m)
    return self._ghi(not loi, ten_muc, loi)


def kieu_thang_s10(self, chon, mong_doi, ten_muc, so=1, trang=None):
    """Như kieu_thang() của Session 06, dùng gia_tri_thang_s10 và so độ dài theo px (rem quy về px)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    phan = tach_bo_chon(chuan_bo_chon(chon))
    ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)]
    loi = []
    if len(ds) < so:
        loi.append(f"Trang mới có {len(ds)} phần tử khớp {chon}, cần {so}.")
    for n in ds:
        for tt, mong in mong_doi.items():
            gt, nguon, _ = self.gia_tri_thang_s10(n, tt)
            if gt is None or not _cung_nghia_s10(tt, gt, mong):
                can = " hoặc ".join(map(str, mong)) if isinstance(mong, (tuple, list)) else str(mong)
                loi.append(f"{n.ten_goi()} (\"{n.chu()[:28]}\"): {tt} thắng là {gt if gt is not None else 'không đặt'}, "
                           f"lấy từ {nguon}; đề cần {can}.")
    return self._ghi(not loi, ten_muc, loi)


def gia_tri_hop_le_s10(self):
    """Như gia_tri_hop_le(), cộng thuộc tính hộp, định vị, Flexbox."""
    ten_muc = "Giá trị hợp lệ: mã màu có # và đủ chữ số, số đo có đơn vị, từ khóa viết đúng"
    if self.css is None:
        return self._chua_co_css(ten_muc)
    loi = []
    for q, k in self.css.tat_ca_khai_bao():
        van_de = kiem_gia_tri(k.thuoc_tinh, k.gia_tri) or kiem_gia_tri_s10(k.thuoc_tinh, k.gia_tri)
        if van_de:
            loi.append(f"Dòng {k.dong} ({k.thuoc_tinh}): {van_de}.")
    return self._ghi(not loi, ten_muc, loi)


def pham_vi_s10(self):
    """Chỉ dùng thuộc tính, đơn vị, bộ chọn đã học tới Session 09 (cộng box-shadow của buổi thực hành Session 08)."""
    ten_muc = "Chỉ dùng thuộc tính, đơn vị, bộ chọn đã học (tới Session 09); không float, Grid, media query"
    if self.css is None:
        return self._chua_co_css(ten_muc)
    loi = []
    for q in self.css.quy_tac:
        if q.lenh_at and q.lenh_at not in ("import", "charset"):
            them = (" (media query học ở Session 11; buổi này bố cục co giãn bằng flex-wrap và kích thước cơ sở)"
                    if q.lenh_at == "media" else "")
            loi.append(f"Dòng {q.dong}: lệnh @{q.lenh_at} chưa học{them}.")
    for q in self.css.cac_quy_tac_kieu():
        for b in q.cac_bo_chon:
            if not b:
                loi.append(f"Dòng {q.dong}: nhóm bộ chọn có một bộ chọn rỗng (thừa dấu phẩy).")
            elif tach_bo_chon(b) is None:
                loi.append(f"Dòng {q.dong}: bộ chọn \"{b}\" dùng cú pháp chưa học (lớp giả :, bộ chọn thuộc tính [ ], + hoặc ~).")
        for k in q.khai_bao:
            tt = k.thuoc_tinh
            if tt in THUOC_TINH_DA_HOC_S10:
                van_de = pham_vi_gia_tri_s10(tt, k.gia_tri)
                if van_de:
                    loi.append(f"Dòng {k.dong}: {van_de}")
            elif tt in GOI_Y_CHUA_HOC_S10:
                loi.append(f"Dòng {k.dong}: thuộc tính {tt}: {GOI_Y_CHUA_HOC_S10[tt]}.")
            elif tt in THUOC_TINH_CHUA_HOC_S05:
                loi.append(f"Dòng {k.dong}: thuộc tính {tt} chưa học ở buổi này.")
            else:
                loi.append(f"Dòng {k.dong}: không có thuộc tính \"{tt}\" trong danh sách đã học (gõ sai tên?).")
            if tt in ("font-size", "line-height"):
                m = re.fullmatch(r"[0-9]*\.?[0-9]+([a-z%]+)", k.gia_tri.lower())
                if m and m.group(1) not in DON_VI_S10:
                    loi.append(f"Dòng {k.dong}: đơn vị {m.group(1)} chưa học (đã học: {', '.join(DON_VI_S10)}).")
    return self._ghi(not loi, ten_muc, loi)


def kiem_tep_css_s10(self, cac_trang=()):
    """Như kiem_tep_css() nhưng dùng gia_tri_hop_le_s10() và pham_vi_s10() (phạm vi tới Session 09)."""
    self.cu_phap_css()
    self.gia_tri_hop_le_s10()
    self.pham_vi_s10()
    self.khong_important()
    self.khong_bo_chon_id()
    self.bo_chon_khop_html(cac_trang)
    self.import_dau_tep()
    self.quy_uoc_css()


for _ham in (gia_tri_thang_s10, gia_tri_flex_s10, gia_tri_gap_s10, hop_linh_hoat, phan_tu_co_gian, khong_dat_thuoc_tinh,
             kieu_thang_s10, gia_tri_hop_le_s10, pham_vi_s10, kiem_tep_css_s10):
    setattr(BaiKiemCss, _ham.__name__, _ham)
del _ham


# ======================================================================
# Bổ sung ở Session 09 (bài tập về nhà buổi lý thuyết "CSS Layout (01): Flexbox"). Không đổi hành vi các hàm phía trên:
# mọi hàm mới có tên mới (đuôi _s09 hoặc tên riêng) và được gắn thêm vào BaiKiemCss ở cuối tệp. Phạm vi CSS giữ như Session 10
# (tới Session 09: mô hình hộp, định vị, đơn vị tương đối, một bóng box-shadow, Flexbox).
# - huong_dong_s09, hop_huong_dong: hướng (flex-direction) và cách xuống dòng (flex-wrap) thắng của hộp, tính cả flex-flow viết gọn
#   (hop_linh_hoat của Session 10 chỉ đọc từng thuộc tính riêng nên không thấy flex-flow).
# - kiem_gap_s09: khoảng cách giữa hai dòng (row-gap) và giữa hai phần tử cùng dòng (column-gap) thắng, tính cả gap viết gọn.
# - khong_hop_linh_hoat: phần tử KHÔNG là hộp linh hoạt (giữ xếp dọc), dùng khi đề cấm đặt display: flex quá tay.
# - danh_sach_dat_lai: danh sách bỏ vùng đệm trái và dấu đầu dòng (padding hoặc padding-left bằng 0; list-style: none).
# - khong_gia_tri_s09: giá trị thắng của một thuộc tính không nằm trong danh sách cấm (flex-direction, flex-wrap tính cả flex-flow).
# - khong_le_giua_con: các con trực tiếp của hộp (và cháu, nếu sau=2) không có lề thay cho gap.
# - khoang_cach_toi_thieu: gap thắng (hai chiều, hoặc một chiều) từ một ngưỡng px trở lên (đề mở: sinh viên tự chọn khoảng cách).
# - chieu_cao_toi_thieu: height thắng là độ dài (px, rem) từ một ngưỡng trở lên (căn dọc cần hộp cao hơn nội dung).
# ======================================================================
def huong_dong_s09(self, nut):
    """Hướng và cách xuống dòng thắng của hộp, tính cả flex-flow: {'direction': (giá trị, nguồn), 'wrap': (giá trị, nguồn)}.
    flex-flow đặt cả hai: phần không ghi trong flex-flow lấy giá trị mặc định (row, nowrap)."""
    uv = _cac_ung_vien_s10(self, nut, ("flex-direction", "flex-wrap", "flex-flow"))
    ra = {}
    for ten, thuoc, tu_khoa, mac_dinh in (("direction", "flex-direction", GIA_TRI_TU_KHOA_S10["flex-direction"], "row"),
                                          ("wrap", "flex-wrap", GIA_TRI_TU_KHOA_S10["flex-wrap"], "nowrap")):
        cac = [x for x in uv if x[4].thuoc_tinh in (thuoc, "flex-flow")]
        if not cac:
            ra[ten] = (mac_dinh, "mặc định")
            continue
        tot = max(cac, key=_khoa_s10)
        g = tot[4].gia_tri.strip().lower()
        if tot[4].thuoc_tinh == "flex-flow":
            ra[ten] = (next((p for p in g.split() if p in tu_khoa), mac_dinh), _nguon_s10(tot))
        else:
            ra[ten] = (g, _nguon_s10(tot))
    return ra


def _cac_nut_s09(self, chon, trang=None):
    t = self._trang(trang)
    if t is None:
        return None, []
    phan = tach_bo_chon(chuan_bo_chon(chon))
    return t, [n for n in t.tim() if phan and khop_phan_tu(n, phan)]


def hop_huong_dong(self, chon, ten_muc, huong=None, dong=None, trang=None):
    """Mọi phần tử khớp `chon` có hướng thắng là `huong` (một chuỗi hoặc bộ giá trị chấp nhận) và cách xuống dòng thắng là `dong`.
    Tính cả flex-flow viết gọn. Không đặt display: flex ở đây (dùng hop_linh_hoat)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t, ds = _cac_nut_s09(self, chon, trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi = []
    for n in ds:
        hd = self.huong_dong_s09(n)
        for khoa, can, ten in (("direction", huong, "flex-direction"), ("wrap", dong, "flex-wrap")):
            if can is None:
                continue
            cac = [can] if isinstance(can, str) else list(can)
            g, nguon = hd[khoa]
            if g not in cac:
                loi.append(f"{n.ten_goi()} ({chon}): {ten} thắng là {g}, lấy từ {nguon}; đề cần {' hoặc '.join(cac)}.")
    return self._ghi(not loi, ten_muc, loi[:6])


def kiem_gap_s09(self, chon, ten_muc, hang=None, cot=None, trang=None):
    """Mọi phần tử khớp `chon` có khoảng cách giữa hai dòng (`hang`) và giữa hai phần tử cùng dòng (`cot`) thắng đúng giá trị
    (px và rem quy về px; chưa đặt là 0). Tính cả gap viết một hoặc hai giá trị."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t, ds = _cac_nut_s09(self, chon, trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi = []
    for n in ds:
        gap = self.gia_tri_gap_s10(n)
        for khoa, can, nhan in (("row", hang, "giữa hai dòng (row-gap)"), ("column", cot, "giữa hai phần tử cùng dòng (column-gap)")):
            if can is None:
                continue
            g, ng = gap[khoa]
            if g == "normal" or not _cung_nghia_s10("gap", g, can):
                loi.append(f"{n.ten_goi()} ({chon}): khoảng cách {nhan} là {g if g != 'normal' else '0'}, lấy từ {ng}; đề cần {can}.")
    return self._ghi(not loi, ten_muc, loi[:6])


def khong_hop_linh_hoat(self, chon, ten_muc, goi_y="", trang=None):
    """Mọi phần tử khớp `chon` KHÔNG là hộp linh hoạt (display thắng khác flex): giữ nguyên cách xếp dọc."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t, ds = _cac_nut_s09(self, chon, trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi = []
    for n in ds:
        gt, nguon, _ = self.gia_tri_thang_s10(n, "display")
        if (gt or "").strip().lower() == "flex":
            loi.append(f"{n.ten_goi()} ({chon}): display: flex, lấy từ {nguon}. {goi_y}".strip())
    return self._ghi(not loi, ten_muc, loi[:6])


def _dem_trai_s09(self, nut):
    """Vùng đệm trái thắng (chuỗi) từ padding hoặc padding-left, hoặc None nếu chưa đặt."""
    uv = _cac_ung_vien_s10(self, nut, ("padding", "padding-left"))
    if not uv:
        return None, "chưa đặt (danh sách có vùng đệm trái 40px mặc định)"
    tot = max(uv, key=_khoa_s10)
    g = tot[4].gia_tri.strip().lower()
    if tot[4].thuoc_tinh == "padding":
        p = g.split()
        g = p[3] if len(p) == 4 else (p[1] if len(p) in (2, 3) else p[0])
    return g, _nguon_s10(tot)


def danh_sach_dat_lai(self, chon, ten_muc, trang=None):
    """Danh sách khớp `chon` đã bỏ vùng đệm trái (padding: 0) và dấu đầu dòng (list-style: none)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t, ds = _cac_nut_s09(self, chon, trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi = []
    for n in ds:
        g, ng = self._dem_trai_s09(n)
        if g is None or px_s10(g) != 0:
            loi.append(f"{n.ten_goi()} ({chon}): vùng đệm trái là {g if g is not None else '40px'}, {ng}; cần padding: 0 để bỏ vùng đệm có sẵn của danh sách.")
        ls, nl, _ = self.gia_tri_thang_s10(n, "list-style")
        if (ls or "").strip().lower() != "none":
            loi.append(f"{n.ten_goi()} ({chon}): list-style là {ls if ls is not None else 'chưa đặt (còn dấu đầu dòng)'}; cần list-style: none.")
    return self._ghi(not loi, ten_muc, loi[:6])


def khong_gia_tri_s09(self, chon, thuoc_tinh, cac_gia_tri, ten_muc, goi_y="", trang=None):
    """Giá trị thắng của `thuoc_tinh` ở mọi phần tử khớp `chon` không nằm trong `cac_gia_tri` (chưa đặt thì coi là không vi phạm).
    flex-direction và flex-wrap tính cả flex-flow."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t, ds = _cac_nut_s09(self, chon, trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi = []
    for n in ds:
        if thuoc_tinh in ("flex-direction", "flex-wrap"):
            g, nguon = self.huong_dong_s09(n)["direction" if thuoc_tinh == "flex-direction" else "wrap"]
        else:
            g, nguon, _ = self.gia_tri_thang_s10(n, thuoc_tinh)
        if g is not None and g.strip().lower() in cac_gia_tri:
            loi.append(f"{n.ten_goi()} ({chon}): {thuoc_tinh} thắng là {g}, lấy từ {nguon}. {goi_y}".strip())
    return self._ghi(not loi, ten_muc, loi[:6])


def khong_le_giua_con(self, chon, ten_muc, sau=1, trang=None):
    """Các con trực tiếp (sau=2: cả cháu) của phần tử khớp `chon` không có lề khác 0 và auto: khoảng cách đặt bằng gap ở hộp cha."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t, ds = _cac_nut_s09(self, chon, trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    cac_le = ("margin", "margin-top", "margin-right", "margin-bottom", "margin-left")
    loi, da = [], set()
    for n in ds:
        tang = n.phan_tu_con()
        con = list(tang)
        if sau >= 2:
            con += [g for c in tang for g in c.phan_tu_con()]
        for c in con:
            for uv in _cac_ung_vien_s10(self, c, cac_le):
                k = uv[4]
                if all(p in ("0", "auto", "0px", "initial") for p in k.gia_tri.strip().lower().split()):
                    continue
                m = f"Dòng {k.dong}: \"{uv[6]}\" đặt {k.thuoc_tinh}: {k.gia_tri} cho con của {chon}; khoảng cách giữa các phần tử đặt bằng gap ở {chon}."
                if m not in da:
                    da.add(m)
                    loi.append(m)
    return self._ghi(not loi, ten_muc, loi[:6])


def khoang_cach_toi_thieu(self, chon, ten_muc, toi_thieu="0.5rem", huong=("row", "column"), trang=None):
    """gap thắng của hộp khớp `chon` từ `toi_thieu` trở lên ở các chiều trong `huong` ('row' giữa hai dòng, 'column' giữa hai phần tử cùng dòng)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t, ds = _cac_nut_s09(self, chon, trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    nguong = px_s10(toi_thieu)
    loi = []
    for n in ds:
        gap = self.gia_tri_gap_s10(n)
        for khoa, nhan in (("row", "giữa hai dòng"), ("column", "giữa hai phần tử cùng dòng")):
            if khoa not in huong:
                continue
            g, ng = gap[khoa]
            px = px_s10(g) if g != "normal" else 0
            if px is None or px < nguong:
                loi.append(f"{n.ten_goi()} ({chon}): khoảng cách {nhan} là {g if g != 'normal' else '0'}, {ng}; cần từ {toi_thieu} trở lên (đặt bằng gap).")
    return self._ghi(not loi, ten_muc, loi[:6])


def chieu_cao_toi_thieu(self, chon, ten_muc, toi_thieu="10rem", trang=None):
    """height thắng của phần tử khớp `chon` là độ dài px hoặc rem từ `toi_thieu` trở lên (hộp phải cao hơn nội dung thì căn dọc mới có chỗ)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t, ds = _cac_nut_s09(self, chon, trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    nguong = px_s10(toi_thieu)
    loi = []
    for n in ds:
        g, ng, _ = self.gia_tri_thang_s10(n, "height")
        px = px_s10(g) if g is not None else None
        if px is None or px < nguong:
            loi.append(f"{n.ten_goi()} ({chon}): height thắng là {g if g is not None else 'chưa đặt (cao bằng nội dung)'}, {ng}; cần độ dài px hoặc rem từ {toi_thieu} trở lên.")
    return self._ghi(not loi, ten_muc, loi[:6])


for _ham in (huong_dong_s09, _cac_nut_s09, hop_huong_dong, kiem_gap_s09, khong_hop_linh_hoat, _dem_trai_s09, danh_sach_dat_lai,
             khong_gia_tri_s09, khong_le_giua_con, khoang_cach_toi_thieu, chieu_cao_toi_thieu):
    setattr(BaiKiemCss, _ham.__name__, _ham)
del _ham



# ======================================================================
# Bổ sung ở Session 11 (bài tập về nhà buổi lý thuyết "CSS Layout (02): Responsive Web Design"). Không đổi hành vi các hàm phía trên:
# mọi hàm mới có đuôi _s11 (hoặc tên mới) và được gắn thêm vào BaiKiemCss ở cuối tệp; tệp CSS không có khối @media thì mọi hàm cũ
# chạy như trước.
# - Đọc khối @media: TepCss (Session 05) chỉ ghi khối @media thành một quy tắc lệnh @ và bỏ qua thân khối. Khối này đọc lại thân của
#   từng khối (giữ đúng số dòng) và tách điều kiện: loại phương tiện screen (bỏ được), từ nối and, điều kiện min-width ("bề rộng từ")
#   và max-width ("bề rộng đến") viết bằng px. Điều kiện sai (thiếu đơn vị px...) làm trình duyệt bỏ cả khối ở mọi bề rộng.
# - be_rong(W): nhìn tệp CSS như trình duyệt ở bề rộng khung nhìn W px (quy tắc ngoài truy vấn cộng quy tắc của các khối có điều kiện
#   đúng, giữ thứ tự viết). Mọi hàm kiểm cũ (hop_linh_hoat, kieu_thang_s10, phan_tu_co_gian...) chạy được trong  with k.be_rong(768): ...
#   be_rong(None): mọi quy tắc của tệp, kể cả trong khối @media (dùng cho cú pháp, giá trị, phạm vi, bộ chọn).
# - Phạm vi tới Session 11: phạm vi Session 09 cộng khối @media (screen, and, min-width, max-width theo px) và thuộc tính max-width
#   (bài đọc Lesson 01 dùng max-width: 100% cho ảnh). Chưa học: min-width làm thuộc tính, điều kiện khác (orientation...), dấu phẩy
#   nối nhiều truy vấn, cú pháp so sánh (width >= ...), only, not, print, khối @media lồng trong khối khác, hàm calc(), clamp().
# - Quy ước của buổi: truy_van_hop_le_s11, diem_ngat_s11 (768 px, 1024 px), khong_tron_s11 (không trộn min-width và max-width),
#   uu_tien_dien_thoai_s11 (chỉ min-width), thu_tu_truy_van_s11 (từ nhỏ đến lớn), khoi_sau_goc_s11 (khối đặt sau quy tắc gốc mà nó
#   sửa), the_viewport_s11, anh_co_gian_s11 (max-width: 100%, height: auto), anh_giu_cho_s11 (thẻ img có width, height đúng tỷ lệ tệp).
# ======================================================================
import struct  # noqa: E402
from contextlib import contextmanager  # noqa: E402

DIEM_NGAT_S11 = {"min-width": (768, 1024), "max-width": (767, 1023)}
DIEU_KIEN_DA_HOC_S11 = ("min-width", "max-width")
DIEU_KIEN_CHUA_HOC_S11 = ("width", "height", "min-height", "max-height", "orientation", "aspect-ratio", "min-aspect-ratio",
                          "max-aspect-ratio", "resolution", "min-resolution", "max-resolution", "hover", "any-hover", "pointer",
                          "any-pointer", "prefers-color-scheme", "prefers-reduced-motion", "color", "monochrome", "display-mode",
                          "device-width", "min-device-width", "max-device-width", "device-height")
LOAI_PHUONG_TIEN_S11 = ("screen", "all", "print", "speech")
THUOC_TINH_DA_HOC_S11 = set(THUOC_TINH_DA_HOC_S10) | {"max-width"}
GOI_Y_CHUA_HOC_S11 = dict(GOI_Y_CHUA_HOC_S10)
GOI_Y_CHUA_HOC_S11.pop("max-width", None)
GOI_Y_CHUA_HOC_S11["min-width"] = ("min-width dùng làm điều kiện trong truy vấn phương tiện (@media (min-width: 768px)); "
                                   "làm thuộc tính thì chưa học")
GOI_Y_CHUA_HOC_S11["object-fit"] = "chưa học; ảnh giữ tỷ lệ bằng max-width: 100% và height: auto"
NHOM_THUOC_TINH_S11 = {
    "flex-direction": {"flex-flow"}, "flex-wrap": {"flex-flow"}, "flex-flow": {"flex-direction", "flex-wrap"},
    "gap": {"row-gap", "column-gap"}, "row-gap": {"gap"}, "column-gap": {"gap"},
    "flex": {"flex-grow", "flex-shrink", "flex-basis"}, "flex-grow": {"flex"}, "flex-shrink": {"flex"}, "flex-basis": {"flex"},
}
for _c in ("margin", "padding"):
    for _p in ("top", "right", "bottom", "left"):
        NHOM_THUOC_TINH_S11.setdefault(_c, set()).add(f"{_c}-{_p}")
        NHOM_THUOC_TINH_S11[f"{_c}-{_p}"] = {_c}
del _c, _p


class TruyVanS11:
    """Một khối @media của tệp CSS: điều kiện đã tách, các quy tắc trong thân (QuyTac, đúng số dòng), lỗi cú pháp trong thân."""

    def __init__(self, qt, thu_tu):
        self.qt = qt
        self.dong = qt.dong
        self.thu_tu = thu_tu            # vị trí của khối trong danh sách quy tắc gốc của tệp
        self.ghi = re.sub(r"^@media\b", "", chuan(qt.bo_chon_tho), flags=re.I).strip()
        self.quy_tac = []
        self.loi_cu_phap = []
        self.long_nhau = []             # dòng của khối @ nằm trong thân khối này
        self.hop_le = True              # trình duyệt nhận điều kiện (sai thì cả khối bị bỏ ở mọi bề rộng)
        self.loi = []                   # vì sao điều kiện không hợp lệ
        self.chua_hoc = []              # phần đúng cú pháp nhưng chưa học
        self.khong_ro = False           # có điều kiện công cụ không tính được (orientation...)
        self.loai = None
        self.min = None                 # min-width theo px
        self.max = None                 # max-width theo px
        self.dieu_kien = []             # [(tên, giá trị như đã viết, px)]
        self._doc_dieu_kien()

    def _doc_dieu_kien(self):
        g = self.ghi.lower()
        if not g:
            self.chua_hoc.append("khối @media chưa có điều kiện (áp cho mọi màn hình, không cần khối)")
            return
        if "," in g:
            self.chua_hoc.append("nhiều truy vấn nối bằng dấu phẩy chưa học (mỗi khối một điều kiện)")
            self.khong_ro = True
            g = g.split(",")[0].strip()
        manh = re.findall(r"\([^()]*\)|[^\s()]+|[()]", g)
        i = 0
        if i < len(manh) and manh[i] in ("only", "not"):
            self.chua_hoc.append(f"từ khóa {manh[i]} chưa học")
            if manh[i] == "not":
                self.khong_ro = True
            i += 1
        if i < len(manh) and not manh[i].startswith("("):
            self.loai = manh[i]
            if self.loai not in LOAI_PHUONG_TIEN_S11:
                self.hop_le = False
                self.loi.append(f"\"{self.loai}\" không phải loại phương tiện (viết screen, hoặc bỏ hẳn)")
            elif self.loai != "screen":
                self.chua_hoc.append(f"loại phương tiện {self.loai} chưa học (buổi này dùng screen hoặc bỏ loại phương tiện)")
            i += 1
            if i < len(manh):
                if manh[i] != "and":
                    self.hop_le = False
                    self.loi.append(f"sau loại phương tiện {self.loai} cần từ nối and, đang là \"{manh[i]}\"")
                    return
                i += 1
                if i >= len(manh):
                    self.hop_le = False
                    self.loi.append("điều kiện kết thúc bằng từ nối and, thiếu điều kiện phía sau")
                    return
        can_dieu_kien = True
        while i < len(manh):
            m = manh[i]
            if can_dieu_kien:
                if not (m.startswith("(") and m.endswith(")") and len(m) > 1):
                    self.hop_le = False
                    self.loi.append(f"\"{m}\" không phải điều kiện; điều kiện đặt trong ngoặc, ví dụ (min-width: 768px)")
                    return
                self._doc_mot(m)
                can_dieu_kien = False
            else:
                if m == "or":
                    self.chua_hoc.append("từ nối or chưa học (buổi này dùng and)")
                    self.khong_ro = True
                elif m != "and":
                    self.hop_le = False
                    self.loi.append(f"hai điều kiện nối bằng and, đang là \"{m}\"")
                    return
                can_dieu_kien = True
            i += 1
        if can_dieu_kien and i > 0 and manh and manh[-1] in ("and", "or"):
            self.hop_le = False
            self.loi.append("điều kiện kết thúc bằng từ nối and, thiếu điều kiện phía sau")

    def _doc_mot(self, nhom):
        than = nhom[1:-1].strip()
        m = re.fullmatch(r"([a-z-]+)\s*:\s*(.+)", than)
        if not m:
            if re.search(r"[<>=]", than):
                self.chua_hoc.append(f"cú pháp so sánh {nhom} là phần tự học thêm (buổi này viết (min-width: 768px))")
                self.khong_ro = True
            elif than in ("hover", "color", "monochrome"):
                self.chua_hoc.append(f"điều kiện {than} chưa học")
                self.khong_ro = True
            else:
                self.hop_le = False
                self.loi.append(f"điều kiện {nhom} viết sai: cần dạng (tên: giá trị), ví dụ (min-width: 768px)")
            return
        ten, gt = m.group(1), m.group(2).strip()
        if ten in DIEU_KIEN_CHUA_HOC_S11:
            self.chua_hoc.append(f"điều kiện {ten} chưa học (buổi này dùng min-width, max-width)")
            self.khong_ro = True
            return
        if ten not in DIEU_KIEN_DA_HOC_S11:
            self.hop_le = False
            self.loi.append(f"không có điều kiện \"{ten}\" (gõ sai tên?)")
            return
        d = re.fullmatch(r"(-?[0-9]*\.?[0-9]+)([a-z%]*)", gt)
        if not d:
            self.hop_le = False
            self.loi.append(f"\"{gt}\" không phải số đo hợp lệ")
            return
        so, dv = float(d.group(1)), d.group(2)
        if not dv and so != 0:
            self.hop_le = False
            self.loi.append(f"({ten}: {gt}) thiếu đơn vị px: điều kiện không hợp lệ nên trình duyệt bỏ qua cả khối ở mọi bề rộng "
                            f"(viết {gt}px)")
            return
        if dv and (dv not in DON_VI_CSS_S10 or dv in ("%", "fr")):
            self.hop_le = False
            self.loi.append(f"\"{gt}\": đơn vị {dv} không dùng được trong điều kiện bề rộng")
            return
        px = so if dv in ("px", "") else (so * 16 if dv in ("em", "rem") else None)
        if dv not in ("px", ""):
            self.chua_hoc.append(f"điểm ngắt viết bằng {dv} là phần tự học thêm; buổi này viết bằng px")
        if px is None:
            self.khong_ro = True
            return
        self.dieu_kien.append((ten, gt, px))
        if ten == "min-width":
            self.min = px if self.min is None else max(self.min, px)
        else:
            self.max = px if self.max is None else min(self.max, px)

    def ap_dung(self, w):
        """Khối có chạy ở bề rộng khung nhìn w px không (màn hình)."""
        if not self.hop_le or self.khong_ro or self.loai in ("print", "speech"):
            return False
        return (self.min is None or w >= self.min) and (self.max is None or w <= self.max)

    def mo_ta(self, dong=False):
        return f"@media {self.ghi}" + (f" (dòng {self.dong})" if dong else "")


def _truy_van_s11(css):
    """Danh sách TruyVanS11 của tệp (tính một lần, theo danh sách quy tắc gốc của tệp)."""
    if getattr(css, "_tv_s11", None) is not None:
        return css._tv_s11
    goc = getattr(css, "_goc_s11", None) or css.quy_tac
    s = css.da_bo_chu_thich
    vt_dong = [0] + [i + 1 for i, ch in enumerate(s) if ch == "\n"]
    ra = []
    for thu_tu, q in enumerate(goc):
        if q.lenh_at != "media":
            continue
        tv = TruyVanS11(q, thu_tu)
        bat_dau = vt_dong[q.dong - 1] if q.dong - 1 < len(vt_dong) else len(s)
        a = s.find("@", bat_dau)
        mo = s.find("{", a) if a >= 0 else -1
        cham_phay = s.find(";", a) if a >= 0 else -1
        if mo >= 0 and (cham_phay < 0 or mo < cham_phay):
            dong_k, _ = TepCss._tim_dong_khoi(s, mo)
            than = "".join(c if (mo < j < dong_k or c == "\n") else " " for j, c in enumerate(s))
            con = TepCss.__new__(TepCss)
            con.duong_dan, con.nguon, con.loi_ma_hoa, con.loi, con.quy_tac = css.duong_dan, than, None, [], []
            con._doc()
            tv.quy_tac = [x for x in con.quy_tac if not x.lenh_at]
            tv.long_nhau = [x.dong for x in con.quy_tac if x.lenh_at]
            tv.loi_cu_phap = con.loi
        ra.append(tv)
    css._tv_s11 = ra
    return ra


def _quy_tac_xem_s11(css, w=None):
    """Quy tắc của tệp nhìn ở bề rộng w px (w None: mọi quy tắc, kể cả trong khối @media), giữ thứ tự viết."""
    goc = getattr(css, "_goc_s11", None) or css.quy_tac
    theo_vi_tri = {tv.thu_tu: tv for tv in _truy_van_s11(css)}
    ra = []
    for i, q in enumerate(goc):
        if q.lenh_at == "media":
            tv = theo_vi_tri.get(i)
            if tv is not None and (w is None or tv.ap_dung(w)):
                ra.extend(tv.quy_tac)
        else:
            ra.append(q)
    return ra


@contextmanager
def be_rong(self, w=None):
    """Trong khối with, self.css.quy_tac là các quy tắc trình duyệt dùng ở bề rộng khung nhìn w px (None: mọi quy tắc)."""
    if self.css is None or getattr(self.css, "_goc_s11", None) is not None:
        yield self
        return
    _truy_van_s11(self.css)
    self.css._goc_s11 = self.css.quy_tac
    self.css.quy_tac = _quy_tac_xem_s11(self.css, w)
    try:
        yield self
    finally:
        self.css.quy_tac = self.css._goc_s11
        self.css._goc_s11 = None


def cac_truy_van_s11(self):
    """Các khối @media của tệp CSS (TruyVanS11), theo thứ tự viết."""
    return _truy_van_s11(self.css) if self.css is not None else []


def kiem_gia_tri_s11(thuoc_tinh, gia_tri):
    """Như kiem_gia_tri_s10, thêm max-width, min-width (một độ dài không âm hoặc phần trăm; max-width nhận none)."""
    if thuoc_tinh in ("max-width", "min-width"):
        g = gia_tri.strip().lower()
        if not g or g in TU_KHOA_CHUNG or (g == "none" and thuoc_tinh == "max-width"):
            return None
        if len(g.split()) != 1:
            return f"{thuoc_tinh} nhận một giá trị; trình duyệt bỏ qua cả khai báo"
        return _mot_do_dai_s10(thuoc_tinh, g, am=False, tu_khoa=("auto",) if thuoc_tinh == "min-width" else ())
    return kiem_gia_tri_s10(thuoc_tinh, gia_tri)


def gia_tri_hop_le_s11(self):
    """Như gia_tri_hop_le_s10(), thêm max-width; gọi trong be_rong(None) để kiểm cả quy tắc trong khối @media."""
    ten_muc = "Giá trị hợp lệ: mã màu có # và đủ chữ số, số đo có đơn vị, từ khóa viết đúng"
    if self.css is None:
        return self._chua_co_css(ten_muc)
    loi = []
    for q, k in self.css.tat_ca_khai_bao():
        van_de = kiem_gia_tri(k.thuoc_tinh, k.gia_tri) or kiem_gia_tri_s11(k.thuoc_tinh, k.gia_tri)
        if van_de:
            loi.append(f"Dòng {k.dong} ({k.thuoc_tinh}): {van_de}.")
    return self._ghi(not loi, ten_muc, loi)


def pham_vi_s11(self):
    """Chỉ dùng thuộc tính, đơn vị, bộ chọn, khối @media đã học tới Session 11."""
    ten_muc = "Chỉ dùng thuộc tính, đơn vị, bộ chọn, truy vấn phương tiện đã học (tới Session 11); không float, Grid"
    if self.css is None:
        return self._chua_co_css(ten_muc)
    loi = []
    for q in (getattr(self.css, "_goc_s11", None) or self.css.quy_tac):
        if q.lenh_at and q.lenh_at not in ("import", "charset", "media"):
            loi.append(f"Dòng {q.dong}: lệnh @{q.lenh_at} chưa học.")
    for tv in _truy_van_s11(self.css):
        for c in tv.chua_hoc:
            loi.append(f"Dòng {tv.dong}: {tv.mo_ta()}: {c}.")
        for d in tv.long_nhau:
            loi.append(f"Dòng {d}: khối @ đặt trong thân khối {tv.mo_ta(True)}; mỗi khối @media đứng riêng, không lồng trong khối khác.")
    with self.be_rong(None):
        for q in self.css.cac_quy_tac_kieu():
            for b in q.cac_bo_chon:
                if not b:
                    loi.append(f"Dòng {q.dong}: nhóm bộ chọn có một bộ chọn rỗng (thừa dấu phẩy).")
                elif tach_bo_chon(b) is None:
                    loi.append(f"Dòng {q.dong}: bộ chọn \"{b}\" dùng cú pháp chưa học (lớp giả :, bộ chọn thuộc tính [ ], + hoặc ~).")
            for k in q.khai_bao:
                tt = k.thuoc_tinh
                if re.search(r"\b(calc|clamp|min|max|var|env)\(", k.gia_tri.lower()):
                    loi.append(f"Dòng {k.dong}: hàm trong giá trị \"{k.gia_tri}\" chưa học.")
                    continue
                if tt == "max-width":
                    d = _do_dai_s10(k.gia_tri.strip().lower())
                    if d and d[1] not in DON_VI_S10:
                        loi.append(f"Dòng {k.dong}: max-width: {k.gia_tri}: đơn vị {d[1]} chưa học (đã học: {', '.join(DON_VI_S10)}).")
                elif tt in THUOC_TINH_DA_HOC_S10:
                    van_de = pham_vi_gia_tri_s10(tt, k.gia_tri)
                    if van_de:
                        loi.append(f"Dòng {k.dong}: {van_de}")
                elif tt in GOI_Y_CHUA_HOC_S11:
                    loi.append(f"Dòng {k.dong}: thuộc tính {tt}: {GOI_Y_CHUA_HOC_S11[tt]}.")
                elif tt in THUOC_TINH_CHUA_HOC_S05:
                    loi.append(f"Dòng {k.dong}: thuộc tính {tt} chưa học.")
                else:
                    loi.append(f"Dòng {k.dong}: không có thuộc tính \"{tt}\" trong danh sách đã học (gõ sai tên?).")
                if tt in ("font-size", "line-height"):
                    m = re.fullmatch(r"[0-9]*\.?[0-9]+([a-z%]+)", k.gia_tri.lower())
                    if m and m.group(1) not in DON_VI_S10:
                        loi.append(f"Dòng {k.dong}: đơn vị {m.group(1)} chưa học (đã học: {', '.join(DON_VI_S10)}).")
    return self._ghi(not loi, ten_muc, loi)


def truy_van_hop_le_s11(self):
    """Điều kiện của mọi khối @media hợp lệ (trình duyệt không bỏ khối) và thân khối có quy tắc."""
    ten_muc = "Khối @media viết đúng: điều kiện trong ngoặc, số có đơn vị px, nối bằng and"
    if self.css is None:
        return self._chua_co_css(ten_muc)
    loi = []
    for tv in _truy_van_s11(self.css):
        for x in tv.loi:
            loi.append(f"Dòng {tv.dong}: {tv.mo_ta()}: {x}.")
        if not tv.quy_tac and not tv.loi_cu_phap:
            loi.append(f"Dòng {tv.dong}: {tv.mo_ta()} chưa có quy tắc nào trong thân khối.")
    return self._ghi(not loi, ten_muc, loi)


def kiem_tep_css_s11(self, cac_trang=()):
    """Mục chung của tệp CSS tới Session 11: cú pháp, giá trị, phạm vi, !important, id, bộ chọn, @import, quy ước (tính cả quy tắc
    trong khối @media); cộng điều kiện của khối @media hợp lệ và không trộn min-width với max-width."""
    loi_goc = None
    if self.css is not None:
        tv = _truy_van_s11(self.css)
        loi_goc = self.css.loi
        self.css.loi = loi_goc + [x for t in tv for x in t.loi_cu_phap]
    try:
        with self.be_rong(None):
            self.cu_phap_css()
            self.gia_tri_hop_le_s11()
        self.pham_vi_s11()
        with self.be_rong(None):
            self.khong_important()
            self.khong_bo_chon_id()
            self.bo_chon_khop_html(cac_trang)
            self.import_dau_tep()
            self.quy_uoc_css()
    finally:
        if self.css is not None:
            self.css.loi = loi_goc
    self.truy_van_hop_le_s11()
    self.khong_tron_s11()


def khong_tron_s11(self):
    """Không trộn min-width và max-width trong một tệp (khung chương trình Lesson 03 cấm)."""
    ten_muc = "Không trộn min-width và max-width trong một tệp (một hướng viết)"
    if self.css is None:
        return self._chua_co_css(ten_muc)
    tv = [t for t in _truy_van_s11(self.css) if t.hop_le]
    co_min = [t for t in tv if t.min is not None]
    co_max = [t for t in tv if t.max is not None]
    if co_min and co_max:
        return self._ghi(False, ten_muc, [
            "Tệp vừa có min-width (" + ", ".join(f"dòng {t.dong}" for t in co_min) + ") vừa có max-width ("
            + ", ".join(f"dòng {t.dong}" for t in co_max) + "): hai hướng viết dễ để hở hoặc chồng một khoảng bề rộng. "
            "Viết ưu tiên điện thoại trước: quy tắc gốc cho điện thoại, chỉ dùng min-width."])
    return self._ghi(True, ten_muc)


def uu_tien_dien_thoai_s11(self, ten_muc="Viết ưu tiên điện thoại trước (mobile-first): có khối @media, mọi khối chỉ dùng min-width",
                           it_nhat=1):
    """Mobile-first: có ít nhất `it_nhat` khối @media, mọi khối chỉ dùng min-width (không max-width)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    tv = _truy_van_s11(self.css)
    loi = []
    if len(tv) < it_nhat:
        loi.append(f"Tệp có {len(tv)} khối @media, cần ít nhất {it_nhat}.")
    for t in tv:
        if t.max is not None:
            loi.append(f"Dòng {t.dong}: {t.mo_ta()} dùng max-width (bề rộng đến): cách viết ưu tiên máy tính trước. Đưa bản điện thoại "
                       "lên quy tắc gốc (ngoài mọi khối), mở rộng cho màn hình lớn bằng min-width.")
        elif t.hop_le and t.min is None:
            loi.append(f"Dòng {t.dong}: {t.mo_ta()} không có điều kiện min-width.")
    return self._ghi(not loi, ten_muc, loi)


def diem_ngat_s11(self, ten_muc="Điểm ngắt theo quy ước của môn: 768 px và 1024 px"):
    """Điều kiện chỉ dùng 768px, 1024px (min-width) hoặc 767px, 1023px (max-width)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    loi = []
    for t in _truy_van_s11(self.css):
        for ten, gt, px in t.dieu_kien:
            if px not in DIEM_NGAT_S11[ten]:
                hop = " hoặc ".join(f"{x:g}px" for x in DIEM_NGAT_S11[ten])
                loi.append(f"Dòng {t.dong}: ({ten}: {gt}) không phải điểm ngắt của môn ({ten} dùng {hop}). Điểm ngắt đặt theo chỗ "
                           "nội dung cần bố cục khác, không theo bề rộng của một dòng máy cụ thể.")
    return self._ghi(not loi, ten_muc, loi)


def thu_tu_truy_van_s11(self, ten_muc="Khối min-width xếp từ nhỏ đến lớn (khối max-width từ lớn đến nhỏ)"):
    """Khối viết sau thắng khi nhiều khối cùng đúng: min-width phải tăng dần theo thứ tự viết, max-width giảm dần."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    loi = []
    tv = [t for t in _truy_van_s11(self.css) if t.hop_le]
    for a in range(len(tv)):
        for b in range(a + 1, len(tv)):
            x, y = tv[a], tv[b]
            if x.min is not None and y.min is not None and x.max is None and y.max is None and x.min > y.min:
                loi.append(f"Khối (min-width: {x.min:g}px) ở dòng {x.dong} đứng trước khối (min-width: {y.min:g}px) ở dòng {y.dong}: từ "
                           f"{x.min:g} px cả hai khối cùng đúng, khối viết sau thắng nên quy tắc của khối {y.min:g}px đè lên. "
                           "Viết khối nhỏ trước, lớn sau.")
            if x.max is not None and y.max is not None and x.min is None and y.min is None and x.max < y.max:
                loi.append(f"Khối (max-width: {x.max:g}px) ở dòng {x.dong} đứng trước khối (max-width: {y.max:g}px) ở dòng {y.dong}: "
                           f"đến {x.max:g} px cả hai cùng đúng, khối viết sau thắng. Viết khối lớn trước, nhỏ sau.")
    return self._ghi(not loi, ten_muc, loi)


def khoi_sau_goc_s11(self, ten_muc="Khối @media đặt sau quy tắc gốc mà nó sửa (không bị quy tắc gốc viết sau đè)"):
    """Không có quy tắc gốc (ngoài truy vấn) nào viết SAU một khối @media mà cùng bộ chọn, đặt lại cùng thuộc tính (hoặc cách viết gọn
    của nó): khối @media không tăng độ ưu tiên, nên quy tắc viết sau thắng và khối mất tác dụng."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    goc = getattr(self.css, "_goc_s11", None) or self.css.quy_tac
    loi, da = [], set()
    for tv in _truy_van_s11(self.css):
        for q in tv.quy_tac:
            for b in q.cac_bo_chon:
                for k in q.khai_bao:
                    can = {k.thuoc_tinh} | NHOM_THUOC_TINH_S11.get(k.thuoc_tinh, set())
                    for sau in goc[tv.thu_tu + 1:]:
                        if sau.lenh_at or b not in sau.cac_bo_chon:
                            continue
                        trung = [x for x in sau.khai_bao if x.thuoc_tinh in can]
                        if trung:
                            m = (f"Dòng {trung[0].dong}: quy tắc gốc \"{b}\" viết sau khối {tv.mo_ta(True)} và đặt lại {trung[0].thuoc_tinh}: "
                                 f"khối @media không tăng độ ưu tiên, quy tắc viết sau thắng nên {k.thuoc_tinh} ở dòng {k.dong} không có "
                                 "tác dụng. Đặt khối @media ở cuối tệp.")
                            if m not in da:
                                da.add(m)
                                loi.append(m)
    return self._ghi(not loi, ten_muc, loi)


def the_viewport_s11(self, trang=None):
    """Đúng một thẻ viewport trong head, nội dung width=device-width, initial-scale=1.0 (không thêm khóa khác)."""
    t = self._trang(trang)
    ten_muc = f"{self._ten_trang(trang)}: đúng một thẻ viewport, nội dung width=device-width, initial-scale=1.0"
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    dau = t.tim("head")
    vp = [m for m in (dau[0].tim("meta") if dau else []) if m.tt.get("name", "").strip().lower() == "viewport"]
    loi = []
    if not vp:
        loi.append("Chưa có thẻ <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\"> trong head: trên điện thoại "
                   "trang dựng ở bề rộng mặc định (980 px trên điện thoại giả lập) rồi thu nhỏ, chữ rất nhỏ, khối @media cho điện thoại "
                   "không chạy.")
    elif len(vp) > 1:
        loi.append(f"Có {len(vp)} thẻ viewport (dòng " + ", ".join(str(m.dong) for m in vp) + "); mỗi trang đúng một thẻ.")
    else:
        phan = {}
        for manh in re.split(r"[,;]", vp[0].tt.get("content", "")):
            if manh.strip():
                k, _, v = manh.partition("=")
                phan[k.strip().lower()] = v.strip().lower()
        if phan.get("width") != "device-width":
            loi.append(f"Dòng {vp[0].dong}: width={phan.get('width', '(chưa có)')}; cần width=device-width (bề rộng bố cục bằng bề rộng "
                       "màn hình). Số cố định khóa bố cục ở số đó rồi thu nhỏ trang.")
        if phan.get("initial-scale") not in ("1", "1.0"):
            loi.append(f"Dòng {vp[0].dong}: initial-scale={phan.get('initial-scale', '(chưa có)')}; cần initial-scale=1.0.")
        la = [k for k in phan if k not in ("width", "initial-scale")]
        if la:
            loi.append(f"Dòng {vp[0].dong}: thẻ viewport có thêm {', '.join(la)}; môn dùng đúng dòng width=device-width, initial-scale=1.0.")
    return self._ghi(not loi, ten_muc, loi)


def _kich_thuoc_anh_s11(tep):
    """(rộng, cao) của tệp PNG hoặc GIF đọc từ phần đầu tệp; None nếu không đọc được."""
    try:
        dau = Path(tep).read_bytes()[:32]
    except OSError:
        return None
    if dau[:8] == b"\x89PNG\r\n\x1a\n" and dau[12:16] == b"IHDR":
        return struct.unpack(">II", dau[16:24])
    if dau[:6] in (b"GIF87a", b"GIF89a"):
        return struct.unpack("<HH", dau[6:10])
    return None


def anh_giu_cho_s11(self, ten_muc="Thẻ img nào cũng có width, height (số nguyên) đúng tỷ lệ tệp ảnh: chỗ của ảnh được giữ sẵn",
                    trang=None):
    """Mỗi thẻ img có width, height là số nguyên dương, cùng tỷ lệ với tệp ảnh PNG/GIF (đọc phần đầu tệp)."""
    t = self._trang(trang)
    if t is None:
        return self._ghi(False, ten_muc, [f"Chưa thấy tệp {trang}."])
    ds = t.tim("img")
    if not ds:
        return self._ghi(False, ten_muc, ["Trang chưa có thẻ img nào."])
    goc_tep = (self.tep.parent / trang).parent if trang else self.tep.parent
    loi = []
    for n in ds:
        w, h = n.tt.get("width", "").strip(), n.tt.get("height", "").strip()
        if not (w.isdigit() and h.isdigit() and int(w) > 0 and int(h) > 0):
            loi.append(f"{n.ten_goi()} (src=\"{n.tt.get('src', '')}\"): cần width và height là số nguyên không kèm đơn vị (đang có "
                       f"width=\"{w}\", height=\"{h}\"); thiếu thì trình duyệt chưa biết tỷ lệ ảnh, nội dung bên dưới nhảy xuống khi ảnh "
                       "tải xong.")
            continue
        kt = _kich_thuoc_anh_s11(goc_tep / n.tt.get("src", "").strip()) if n.tt.get("src") else None
        if kt and abs(int(w) * kt[1] - int(h) * kt[0]) > max(kt) * 0.01:
            loi.append(f"{n.ten_goi()}: width=\"{w}\" height=\"{h}\" khác tỷ lệ tệp ảnh {kt[0]} x {kt[1]}.")
    return self._ghi(not loi, ten_muc, loi)


def anh_co_gian_s11(self, ten_muc="Ảnh co theo hộp chứa, giữ tỷ lệ (max-width: 100%, height: auto) ở 390, 768, 1024, 1280 px",
                    chon="img", cac_be_rong=(390, 768, 1024, 1280), trang=None):
    """Mọi phần tử khớp `chon`, ở từng bề rộng: max-width thắng là 100%, height thắng là auto, width không đặt bằng độ dài cố định
    (px, rem: không co theo hộp) hay phần trăm (ảnh nhỏ hơn hộp bị phóng to)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    phan = tach_bo_chon(chuan_bo_chon(chon))
    ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)] if t is not None else []
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi, da = [], set()
    for w in cac_be_rong:
        with self.be_rong(w):
            for n in ds:
                ten = f"{n.ten_goi()} (src=\"{n.tt.get('src', '')}\")"
                mw, nmw, _ = self.gia_tri_thang_s10(n, "max-width")
                h, nh, _ = self.gia_tri_thang_s10(n, "height")
                rw, nrw, _ = self.gia_tri_thang_s10(n, "width")
                cau = []
                if (mw or "").strip().lower() != "100%":
                    cau.append(f"max-width thắng là {mw if mw is not None else 'chưa đặt'} ({nmw}); cần 100% để ảnh không rộng hơn hộp chứa")
                if h is None:
                    if n.tt.get("height"):
                        cau.append(f"height chưa đặt trong CSS nên ảnh giữ height=\"{n.tt.get('height')}\" của thẻ img trong khi bề rộng co "
                                   "lại: ảnh bị méo; cần height: auto")
                elif h.strip().lower() != "auto":
                    cau.append(f"height thắng là {h} ({nh}): chiều cao cố định bỏ tỷ lệ của ảnh; cần height: auto")
                if rw is not None and rw.strip().lower() != "auto":
                    if rw.strip().endswith("%"):
                        cau.append(f"width thắng là {rw} ({nrw}): ảnh nhỏ hơn hộp bị phóng to cho đủ {rw}, mờ và vỡ; dùng max-width: 100% "
                                   "để ảnh không vượt hộp")
                    else:
                        cau.append(f"width thắng là {rw} ({nrw}): bề rộng cố định không co theo hộp")
                for c in cau:
                    m = f"{ten}: {c}."
                    if m not in da:
                        da.add(m)
                        loi.append(m + (f" (đo ở {w} px)" if len(cac_be_rong) > 1 else ""))
    return self._ghi(not loi, ten_muc, loi)


for _ham in (be_rong, cac_truy_van_s11, gia_tri_hop_le_s11, pham_vi_s11, truy_van_hop_le_s11, kiem_tep_css_s11, khong_tron_s11,
             uu_tien_dien_thoai_s11, diem_ngat_s11, thu_tu_truy_van_s11, khoi_sau_goc_s11, the_viewport_s11, anh_giu_cho_s11,
             anh_co_gian_s11):
    setattr(BaiKiemCss, _ham.__name__, _ham)
del _ham


def co_khoi_s11(self, ten_muc, cac_min=(768,), chi_nhung_khoi_nay=True):
    """Tệp có khối @media hợp lệ với điều kiện (min-width: X px) cho từng X trong `cac_min` (chỉ min-width); chi_nhung_khoi_nay=True:
    không có khối nào khác (điều kiện khác, khối sai cú pháp)."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    tv = _truy_van_s11(self.css)
    loi = []
    for x in cac_min:
        if not [t for t in tv if t.hop_le and t.min == x and t.max is None]:
            sai = [t for t in tv if any(px == x for _, _, px in t.dieu_kien) or re.search(rf"\b{x}\b", t.ghi)]
            them = f" (có {sai[0].mo_ta(True)} nhưng điều kiện chưa đúng)" if sai else ""
            loi.append(f"Chưa có khối @media (min-width: {x}px) hợp lệ{them}.")
    if chi_nhung_khoi_nay:
        for t in tv:
            if not (t.hop_le and t.max is None and t.min in cac_min):
                loi.append(f"Dòng {t.dong}: khối @media {t.ghi} ngoài các khối đề yêu cầu ({', '.join(f'min-width: {x}px' for x in cac_min)}).")
    return self._ghi(not loi, ten_muc, loi)


def _so_phan_tram_s11(g):
    m = re.fullmatch(r"(-?[0-9]*\.?[0-9]+)%", (g or "").strip())
    return float(m.group(1)) if m else None


def co_so_s11(self, chon, ten_muc, co_so, so=1, trang=None):
    """Kích thước cơ sở thắng (flex-basis, tính cả flex viết gọn) của mọi phần tử khớp `chon` bằng `co_so` (phần trăm so số, px và rem
    quy về px). Dùng trong with k.be_rong(W): để kiểm ở từng bề rộng."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    phan = tach_bo_chon(chuan_bo_chon(chon))
    ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)] if t is not None else []
    loi = []
    if len(ds) < so:
        loi.append(f"Trang mới có {len(ds)} phần tử khớp {chon}, cần {so}.")
    da = set()
    for n in ds:
        b, nb = self.gia_tri_flex_s10(n)["basis"]
        a, c = _so_phan_tram_s11(b), _so_phan_tram_s11(co_so)
        dung = (a is not None and c is not None and abs(a - c) < 0.01) or (
            px_s10(b) is not None and px_s10(co_so) is not None and abs(px_s10(b) - px_s10(co_so)) < 0.01)
        if not dung:
            m = f"{chon}: kích thước cơ sở thắng là {b} ({nb}); đề cần {co_so}."
            if m not in da:
                da.add(m)
                loi.append(m)
    return self._ghi(not loi, ten_muc, loi)


def uoc_so_moi_dong_s11(self, cha, con, ten_muc, mong, trang=None):
    """Ước số phần tử mỗi dòng của hộp `cha` (xuống dòng, gap) ở từng bề rộng theo mã đã viết: `mong` = {bề rộng khung nhìn: (bề rộng vùng
    nội dung của hộp theo px, số phần tử mỗi dòng cần có)}. Số mỗi dòng = số n lớn nhất mà n x kích thước cơ sở + (n - 1) x khoảng cách
    giữa hai phần tử cùng dòng vừa bề rộng hộp (kích thước cơ sở phần trăm tính theo bề rộng hộp). Chỉ ước được khi kích thước cơ sở
    là phần trăm, px hoặc rem và hộp đã xuống dòng (flex-wrap: wrap); số thật đo bằng trình duyệt."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    pc = tach_bo_chon(chuan_bo_chon(cha))
    hop = [n for n in t.tim() if pc and khop_phan_tu(n, pc)] if t is not None else []
    if not hop:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {cha}."])
    pcon = tach_bo_chon(chuan_bo_chon(con))
    loi = []
    for w, (rong, can) in mong.items():
        with self.be_rong(w):
            cac_con = [c for c in hop[0].phan_tu_con() if pcon and khop_phan_tu(c, pcon)]
            if not cac_con:
                loi.append(f"{cha} chưa có con khớp {con}.")
                break
            dong = self.huong_dong_s09(hop[0])["wrap"][0]
            if dong != "wrap":
                loi.append(f"Ở {w} px {cha} không xuống dòng (flex-wrap thắng là {dong}): mọi phần tử chen trên một dòng.")
                continue
            g = self.gia_tri_gap_s10(hop[0])["column"][0]
            gap = 0.0 if g == "normal" else (px_s10(g) if px_s10(g) is not None else (_so_phan_tram_s11(g) or 0) * rong / 100)
            b = self.gia_tri_flex_s10(cac_con[0])["basis"][0]
            pt = _so_phan_tram_s11(b)
            co_so = pt * rong / 100 if pt is not None else px_s10(b)
            if co_so is None:
                loi.append(f"Ở {w} px kích thước cơ sở của {con} là {b}: không ước được số phần tử mỗi dòng (cơ sở theo nội dung chữ).")
                continue
            n = 1
            while (n + 1) * co_so + n * gap <= rong + 0.01 and n < len(cac_con):
                n += 1
            if co_so > rong + 0.01:
                n = 1
            if n != can:
                loi.append(f"Ở {w} px (hộp rộng khoảng {rong:g} px): kích thước cơ sở {b}, khoảng cách {g if g != 'normal' else '0'} cho "
                           f"{n} phần tử mỗi dòng; đề cần {can}.")
    return self._ghi(not loi, ten_muc, loi)


for _ham in (co_khoi_s11, co_so_s11, uoc_so_moi_dong_s11):
    setattr(BaiKiemCss, _ham.__name__, _ham)
del _ham



# ======================================================================
# Bổ sung ở Session 12 (buổi thực hành "Xây dựng trang web tương thích đa thiết bị"). Không đổi hành vi các hàm phía trên:
# phần trên tệp này giữ nguyên từng byte như bản Session 11; mọi hàm mới có đuôi _s12 và được gắn thêm vào BaiKiemCss ở cuối tệp.
# - Phạm vi tới Session 12: phạm vi Session 11 cộng display: none (ẩn một vùng ở bề rộng nhỏ, hiện lại bằng display: block trong khối
#   @media; lab Session 12 dạy). pham_vi_s12, kiem_tep_css_s12 thay cho pham_vi_s11, kiem_tep_css_s11.
# - quy_tac_khoi_s12(min, bo_chon, mong, ...): quy tắc nằm đúng trong khối @media (min-width: min px) (min None: quy tắc gốc, ngoài
#   mọi khối), khai báo đủ các thuộc tính, so theo nghĩa.
# - an_hien_s12(chon, {bề rộng: True/False}): display thắng ở từng bề rộng (none là ẩn).
# - vung_cham_s12(chon, toi_thieu=44): ƯỚC chiều cao vùng chạm trên mã ở từng bề rộng = đệm trên + đệm dưới + viền trên + viền dưới
#   + dòng cao (line-height nhân cỡ chữ). Phần tử nội tuyến (liên kết không đặt display: block và không là con của hộp linh hoạt):
#   đệm trên dưới không làm dòng cao thêm, nên báo cần display: block. Số thật đo bằng trình duyệt (getBoundingClientRect).
# ======================================================================
def pham_vi_s12(self):
    """Như pham_vi_s11, cộng display: none (Session 12)."""
    ten_muc = "Chỉ dùng thuộc tính, đơn vị, bộ chọn, truy vấn phương tiện đã học (tới Session 12); không float, Grid"
    if self.css is None:
        return self._chua_co_css(ten_muc)
    loi = []
    for q in (getattr(self.css, "_goc_s11", None) or self.css.quy_tac):
        if q.lenh_at and q.lenh_at not in ("import", "charset", "media"):
            loi.append(f"Dòng {q.dong}: lệnh @{q.lenh_at} chưa học.")
    for tv in _truy_van_s11(self.css):
        for c in tv.chua_hoc:
            loi.append(f"Dòng {tv.dong}: {tv.mo_ta()}: {c}.")
        for d in tv.long_nhau:
            loi.append(f"Dòng {d}: khối @ đặt trong thân khối {tv.mo_ta(True)}; mỗi khối @media đứng riêng, không lồng trong khối khác.")
    with self.be_rong(None):
        for q in self.css.cac_quy_tac_kieu():
            for b in q.cac_bo_chon:
                if not b:
                    loi.append(f"Dòng {q.dong}: nhóm bộ chọn có một bộ chọn rỗng (thừa dấu phẩy).")
                elif tach_bo_chon(b) is None:
                    loi.append(f"Dòng {q.dong}: bộ chọn \"{b}\" dùng cú pháp chưa học (lớp giả :, bộ chọn thuộc tính [ ], + hoặc ~).")
            for k in q.khai_bao:
                tt = k.thuoc_tinh
                if re.search(r"\b(calc|clamp|min|max|var|env)\(", k.gia_tri.lower()):
                    loi.append(f"Dòng {k.dong}: hàm trong giá trị \"{k.gia_tri}\" chưa học.")
                    continue
                if tt == "display" and k.gia_tri.strip().lower() == "none":
                    continue
                if tt == "max-width":
                    d = _do_dai_s10(k.gia_tri.strip().lower())
                    if d and d[1] not in DON_VI_S10:
                        loi.append(f"Dòng {k.dong}: max-width: {k.gia_tri}: đơn vị {d[1]} chưa học (đã học: {', '.join(DON_VI_S10)}).")
                elif tt in THUOC_TINH_DA_HOC_S10:
                    van_de = pham_vi_gia_tri_s10(tt, k.gia_tri)
                    if van_de:
                        loi.append(f"Dòng {k.dong}: {van_de}".replace("(đã học: block, inline, flex)", "(đã học: block, inline, flex, none)"))
                elif tt in GOI_Y_CHUA_HOC_S11:
                    loi.append(f"Dòng {k.dong}: thuộc tính {tt}: {GOI_Y_CHUA_HOC_S11[tt]}.")
                elif tt in THUOC_TINH_CHUA_HOC_S05:
                    loi.append(f"Dòng {k.dong}: thuộc tính {tt} chưa học.")
                else:
                    loi.append(f"Dòng {k.dong}: không có thuộc tính \"{tt}\" trong danh sách đã học (gõ sai tên?).")
                if tt in ("font-size", "line-height"):
                    m = re.fullmatch(r"[0-9]*\.?[0-9]+([a-z%]+)", k.gia_tri.lower())
                    if m and m.group(1) not in DON_VI_S10:
                        loi.append(f"Dòng {k.dong}: đơn vị {m.group(1)} chưa học (đã học: {', '.join(DON_VI_S10)}).")
    return self._ghi(not loi, ten_muc, loi)


def kiem_tep_css_s12(self, cac_trang=()):
    """Như kiem_tep_css_s11 nhưng phạm vi tới Session 12 (pham_vi_s12)."""
    loi_goc = None
    if self.css is not None:
        tv = _truy_van_s11(self.css)
        loi_goc = self.css.loi
        self.css.loi = loi_goc + [x for t in tv for x in t.loi_cu_phap]
    try:
        with self.be_rong(None):
            self.cu_phap_css()
            self.gia_tri_hop_le_s11()
        self.pham_vi_s12()
        with self.be_rong(None):
            self.khong_important()
            self.khong_bo_chon_id()
            self.bo_chon_khop_html(cac_trang)
            self.import_dau_tep()
            self.quy_uoc_css()
    finally:
        if self.css is not None:
            self.css.loi = loi_goc
    self.truy_van_hop_le_s11()
    self.khong_tron_s11()


def quy_tac_khoi_s12(self, min_px, bo_chon, mong_doi, ten_muc):
    """Có quy tắc với bộ chọn `bo_chon` nằm trong khối @media (min-width: `min_px`px) hợp lệ (min_px None: quy tắc gốc, ngoài mọi
    khối @media), khai báo đủ `mong_doi` = {thuộc tính: giá trị} (so theo nghĩa, độ dài px và rem quy về px). Nhiều quy tắc cùng bộ
    chọn trong cùng chỗ: lấy khai báo viết sau cùng."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    can = chuan_bo_chon(bo_chon)
    tv = _truy_van_s11(self.css)
    goc = [q for q in (getattr(self.css, "_goc_s11", None) or self.css.quy_tac) if not q.lenh_at]
    if min_px is None:
        cho = "quy tắc gốc (ngoài mọi khối @media)"
        qt = goc
    else:
        cho = f"khối @media (min-width: {min_px}px)"
        khoi = [t for t in tv if t.hop_le and not t.khong_ro and t.min == min_px and t.max is None]
        if not khoi:
            return self._ghi(False, ten_muc, [f"Chưa có {cho} hợp lệ."])
        qt = [q for t in khoi for q in t.quy_tac]
    qt = [q for q in qt if can in q.cac_bo_chon]
    if not qt:
        o_cho_khac = [t.mo_ta(True) for t in tv if any(can in q.cac_bo_chon for q in t.quy_tac)]
        if min_px is not None and any(can in q.cac_bo_chon for q in goc):
            o_cho_khac.insert(0, "quy tắc gốc")
        them = f" Đang có quy tắc {bo_chon} ở: {', '.join(o_cho_khac)}." if o_cho_khac else ""
        return self._ghi(False, ten_muc, [f"Chưa có quy tắc {bo_chon} trong {cho}.{them}"])
    loi = []
    for tt, mong in mong_doi.items():
        co = self._khai_bao_cuoi(qt, tt)
        if co is None:
            loi.append(f"Quy tắc {bo_chon} trong {cho} chưa khai báo {tt} (cần {mong}).")
            continue
        _, k = co
        van_de = kiem_gia_tri(tt, k.gia_tri) or kiem_gia_tri_s10(tt, k.gia_tri)
        if van_de:
            loi.append(f"Dòng {k.dong}: {tt}: {van_de}.")
        elif not (cung_nghia(tt, k.gia_tri, mong) or _cung_nghia_s10(tt, k.gia_tri, mong) or _bon_canh_bang_s12(k.gia_tri, mong)):
            can_ghi = " hoặc ".join(map(str, mong)) if isinstance(mong, (tuple, list)) else str(mong)
            loi.append(f"Dòng {k.dong}: {tt} đang là {k.gia_tri}, đề cần {can_ghi}.")
    return self._ghi(not loi, ten_muc, loi)


def _bon_canh_bang_s12(thuc, mong):
    """Đệm hoặc lề viết 1 đến 4 giá trị, so theo px với giá trị mong đợi Dem (rem nhân 16), để 0.625rem 0.75rem bằng 10px 12px."""
    if not isinstance(mong, Dem) or mong.bon is None:
        return False
    p = (thuc or "").strip().lower().split()
    if not 1 <= len(p) <= 4:
        return False
    px = [_px_s12(x, 16.0) for x in p]
    if None in px:
        return False
    px = px + [None] * (4 - len(px))
    tren, phai, duoi, trai = px
    phai = tren if phai is None else phai
    duoi = tren if duoi is None else duoi
    trai = phai if trai is None else trai
    return all(abs(a - b) < 0.01 for a, b in zip((tren, phai, duoi, trai), mong.bon))


def an_hien_s12(self, chon, mong, ten_muc, trang=None):
    """`mong` = {bề rộng khung nhìn: True nếu phần tử phải hiện, False nếu phải ẩn}: display thắng ở bề rộng đó là none khi ẩn,
    khác none khi hiện."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    phan = tach_bo_chon(chuan_bo_chon(chon))
    ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)] if t is not None else []
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi = []
    for w, hien in mong.items():
        with self.be_rong(w):
            for n in ds:
                gt, nguon, _ = self.gia_tri_thang_s10(n, "display")
                an = (gt or "").strip().lower() == "none"
                if hien and an:
                    loi.append(f"Ở {w} px {chon} đang ẩn: display thắng là none ({nguon}); đề cần hiện.")
                elif not hien and not an:
                    loi.append(f"Ở {w} px {chon} đang hiện: display thắng là {gt if gt is not None else 'không đặt (mặc định)'}"
                               f" ({nguon}); đề cần ẩn (display: none).")
    return self._ghi(not loi, ten_muc, loi)


def _px_s12(g, co_chu):
    """Độ dài -> px: px, rem (x16), em (x cỡ chữ của phần tử); None nếu không tính được."""
    d = _do_dai_s10((g or "").strip().lower())
    if d is None:
        return None
    so, dv = d
    if so == 0:
        return 0.0
    return {"px": so, "rem": so * 16, "em": so * co_chu}.get(dv)


def _co_chu_s12(self, nut):
    """Cỡ chữ thắng (px) của phần tử, tính kế thừa: px, rem; em và % nhân cỡ chữ của cha; mặc định 16."""
    gt, _, _ = self.gia_tri_thang_s10(nut, "font-size")
    d = _do_dai_s10((gt or "").strip().lower())
    if d is None:
        return 16.0
    so, dv = d
    if dv == "px":
        return so
    if dv == "rem":
        return so * 16
    if dv in ("em", "%"):
        cha = nut.cha if nut.cha is not None and not nut.cha.ten.startswith("#") else None
        return so * (_co_chu_s12(self, cha) if cha is not None else 16.0) / (100 if dv == "%" else 1)
    return 16.0


def _hai_canh_s12(self, nut, goc, tren, duoi, co_chu, la_vien=False):
    """(trên, dưới) theo px của đệm (hoặc viền) thắng, tính cả cách viết gọn; phần tử None nếu không đọc được."""
    uv = _cac_ung_vien_s10(self, nut, (goc, tren, duoi))
    kq = []
    for vi_tri, ten in ((0, tren), (2, duoi)):
        cac = [x for x in uv if x[4].thuoc_tinh in (goc, ten)]
        if not cac:
            kq.append(0.0)
            continue
        tot = max(cac, key=_khoa_s10)
        g = tot[4].gia_tri.strip().lower()
        if la_vien:
            phan = g.split()
            do = [p for p in phan if _do_dai_s10(p) is not None]
            co_net = any(p in KIEU_NET and p not in ("none", "hidden") for p in phan)
            kq.append(_px_s12(do[0], co_chu) if do and co_net else (3.0 if co_net else 0.0))
        elif tot[4].thuoc_tinh == goc:
            p = g.split()
            if not 1 <= len(p) <= 4:
                kq.append(None)
                continue
            p = p + [None] * (4 - len(p))
            bon = [p[0], p[1] if p[1] is not None else p[0]]
            bon.append(p[2] if p[2] is not None else p[0])
            kq.append(_px_s12(bon[vi_tri], co_chu))
        else:
            kq.append(_px_s12(g, co_chu))
    return kq[0], kq[1]


def _so_s12(v):
    """Số theo cách viết của bài: tối đa một chữ số thập phân, dấu phẩy thập phân."""
    return f"{round(v, 1):g}".replace(".", ",")


def vung_cham_s12(self, chon, ten_muc, toi_thieu=44, cac_be_rong=(390, 768, 1024, 1280), trang=None):
    """ƯỚC chiều cao vùng chạm (px) trên mã của mọi phần tử khớp `chon` ở từng bề rộng: đệm trên + đệm dưới + viền trên + viền dưới
    + dòng cao (line-height không đơn vị nhân cỡ chữ, hoặc theo px, normal tính 1,2 lần cỡ chữ); có height cố định thì lấy height.
    Bỏ qua phần tử đang ẩn (nó hoặc tổ tiên có display: none). Phần tử nội tuyến (display thắng không phải block, flex và cha không
    phải hộp linh hoạt): đệm trên dưới không làm dòng cao thêm, báo cần display: block."""
    if self.css is None:
        return self._chua_co_css(ten_muc)
    t = self._trang(trang)
    phan = tach_bo_chon(chuan_bo_chon(chon))
    ds = [n for n in t.tim() if phan and khop_phan_tu(n, phan)] if t is not None else []
    if not ds:
        return self._ghi(False, ten_muc, [f"Trang chưa có phần tử khớp {chon}."])
    loi, da = [], set()

    def them(m):
        if m not in da:
            da.add(m)
            loi.append(m)

    for w in cac_be_rong:
        with self.be_rong(w):
            for n in ds:
                x, an = n, False
                while x is not None and not x.ten.startswith("#"):
                    if (self.gia_tri_thang_s10(x, "display")[0] or "").strip().lower() == "none":
                        an = True
                        break
                    x = x.cha
                if an:
                    continue
                hien = (self.gia_tri_thang_s10(n, "display")[0] or "").strip().lower()
                cha_flex = (n.cha is not None and not n.cha.ten.startswith("#")
                            and (self.gia_tri_thang_s10(n.cha, "display")[0] or "").strip().lower() == "flex")
                ten = f"{chon} \"{n.chu()[:24]}\""
                if hien not in ("block", "flex") and not cha_flex and n.ten in ("a", "span", "label"):
                    them(f"Ở {w} px {ten} là phần tử nội tuyến (display thắng là {hien or 'không đặt'}): đệm trên dưới không làm dòng "
                         "cao thêm, vùng chạm chỉ cao bằng chữ; đặt display: block.")
                    continue
                co_chu = _co_chu_s12(self, n)
                cao_dat = self.gia_tri_thang_s10(n, "height")[0]
                cao = _px_s12(cao_dat, co_chu) if cao_dat else None
                if cao is not None:
                    cach = f"height {_so_s12(cao)}"
                else:
                    g = (self.gia_tri_thang_s10(n, "line-height")[0] or "normal").strip().lower()
                    if _la_so_khong_don_vi(g):
                        dong = float(g) * co_chu
                    elif g == "normal":
                        dong = 1.2 * co_chu
                    elif g.endswith("%") and _la_so_khong_don_vi(g[:-1]):
                        dong = float(g[:-1]) * co_chu / 100
                    else:
                        dong = _px_s12(g, co_chu)
                    dt, dd = _hai_canh_s12(self, n, "padding", "padding-top", "padding-bottom", co_chu)
                    vt, vd = _hai_canh_s12(self, n, "border", "border-top", "border-bottom", co_chu, la_vien=True)
                    if None in (dong, dt, dd, vt, vd):
                        them(f"Ở {w} px {ten}: không ước được chiều cao trên mã (đơn vị khác px, rem); đo bằng trình duyệt.")
                        continue
                    cao = dt + dd + vt + vd + dong
                    cach = f"đệm {_so_s12(dt)} + {_so_s12(dd)}, viền {_so_s12(vt)} + {_so_s12(vd)}, dòng cao {_so_s12(dong)}"
                if cao < toi_thieu - 0.01:
                    them(f"Ở {w} px {ten}: ước cao {_so_s12(cao)} px ({cach}), dưới {toi_thieu} px.")
    return self._ghi(not loi, ten_muc, loi)


for _ham in (pham_vi_s12, kiem_tep_css_s12, quy_tac_khoi_s12, an_hien_s12, vung_cham_s12):
    setattr(BaiKiemCss, _ham.__name__, _ham)
del _ham
