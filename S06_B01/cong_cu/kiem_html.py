"""kiem_html.py - công cụ kiểm cấu trúc tệp HTML cho bài tập IT-104 (bản của Session 04).

Bản này giữ nguyên mọi hàm của bản Session 02 và thêm sáu hàm ở cuối lớp BaiKiem:
nhom, co_tep, khong_co_tep, thuoc_muc, thu_tu_noi_dung, moi_bang (xem phần "bổ sung ở Session 03"). Hàm ket_luan thêm việc in tên nhóm khi bài có gọi nhom().

Session 04 (biểu mẫu, thẻ ngữ nghĩa) thêm các hàm ở phần "bổ sung ở Session 04", không đổi hành vi hàm cũ:
khong_dung_s03, khong_tu_dong, bieu_mau, o_trong_bieu_mau, moi_o_co_nhan, moi_o_co_name, quy_uoc_id_name, o_nhap,
nhom_chon, danh_sach_chon, nut, mot_main, vung, thu_tu_vung, nav_co_lien_ket, lien_ket_trong_trang,
khong_div_thay_vung, head_dung_cho, section_co_tieu_de, so_vung (và hàm phụ vung_tinh, ước lượng vùng như Chrome).

Session 05 (buổi thực hành) thêm một hàm ở cuối lớp BaiKiem, không đổi hành vi hàm cũ: o_thuoc_tinh
(kiểm thuộc tính bất kỳ của một ô theo name, dùng cho minlength).

Chỉ dùng thư viện chuẩn của Python (từ bản 3.10). Mỗi bài có một tệp kiem_tra.py ngắn
gọi các hàm ở đây; sinh viên chạy:  python kiem_tra.py

Công cụ đọc ĐÚNG NHỮNG GÌ VIẾT TRONG TỆP, không dựng lại cây phần tử như trình duyệt:
không tự đóng thẻ, không tự thêm html, head, body, tbody. Vì vậy:
- thẻ quên đóng, thẻ lồng sai được báo đúng chỗ viết sai (trình duyệt thì lặng lẽ tự sửa);
- hàng của bảng được nhận dù viết ngay trong table hay trong thead, tbody, tfoot;
- công cụ không biết trang trông thế nào trên màn hình: ảnh có hiện không, có phải cuộn ngang
  không, thiếu thẻ viewport thì chữ nhỏ ra sao. Những việc đó xem bằng trình duyệt.
Công cụ cũng không thay trình kiểm W3C: hãy gửi tệp cho trình kiểm sau khi script báo đạt.
"""
import re
import sys
import unicodedata
from html.parser import HTMLParser
from pathlib import Path

THE_RONG = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
TIEU_DE = ("h1", "h2", "h3", "h4", "h5", "h6")
KHOI = TIEU_DE + ("p", "ul", "ol", "table", "blockquote", "hr")

THE_CSS_SCRIPT = {"style", "script"}
THE_LOI_THOI = {"font", "center", "big", "strike", "tt", "marquee"}
THUOC_TINH_LOI_THOI = {"align", "bgcolor", "border", "cellpadding", "cellspacing", "color", "face",
                       "valign", "background", "size", "nowrap"}
THE_CHUA_HOC = {"form", "input", "button", "select", "textarea", "label", "fieldset",
                "header", "nav", "main", "section", "article", "aside", "footer", "figure", "figcaption",
                "caption", "colgroup", "col", "video", "audio", "iframe"}
THUOC_TINH_CHUA_HOC = {"scope"}
THE_CHI_NHAC = {"div", "span"}

# ----- Session 04: biểu mẫu và thẻ ngữ nghĩa -----
THE_DA_HOC_S03 = {"form", "input", "button", "select", "option", "textarea", "label",
                  "header", "nav", "main", "section", "article", "aside", "footer", "div"}
THE_CHUA_HOC_S03 = {"legend", "datalist", "optgroup", "output", "address", "search",
                    "details", "summary", "dialog", "meter", "progress"}  # fieldset, figure... đã có trong THE_CHUA_HOC
KIEU_O_DA_HOC = ("text", "password", "email", "number", "date", "tel", "radio", "checkbox")
O_NHAP = ("input", "select", "textarea")
THUOC_TINH_DA_HOC_S03 = {
    "form": {"action", "method"},
    "input": {"type", "id", "name", "value", "required", "pattern", "placeholder", "min", "max", "maxlength"},
    "select": {"id", "name", "required"},
    "option": {"value"},
    "textarea": {"id", "name", "maxlength", "required", "placeholder"},
    "label": {"for"},
    "button": {"type"},
    "header": set(), "nav": set(), "main": set(), "section": set(), "article": set(),
    "aside": set(), "footer": set(), "div": set(),
}
THUOC_TINH_CHUNG_S03 = {"id", "class"}
THUOC_TINH_CHUA_HOC_S03 = {"role", "tabindex", "hidden", "autofocus", "novalidate", "formnovalidate", "checked",
                           "selected", "disabled", "readonly", "multiple", "minlength", "step", "autocomplete",
                           "rows", "cols", "enctype", "formaction", "formmethod", "accesskey", "contenteditable",
                           "list", "title"}
# tên lớp hoặc id gợi ý một vùng có sẵn thẻ ngữ nghĩa
TU_VUNG = [("header", "header"), ("top", "header"), ("banner", "header"), ("nav", "nav"), ("navbar", "nav"),
           ("menu", "nav"), ("main", "main"), ("content", "main"), ("footer", "footer"), ("bottom", "footer"),
           ("sidebar", "aside"), ("aside", "aside"), ("article", "article"), ("section", "section")]
TO_TIEN_CAT_VUNG = ("article", "aside", "main", "nav", "section")


def chuan(chu):
    """Chuẩn hóa chữ để so: dạng NFC, gộp khoảng trắng, bỏ khoảng trắng hai đầu."""
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", chu or "")).strip()


def _hoa_dau(chu):
    return chu[:1].upper() + chu[1:]


def khop(chu):
    """Như chuan() nhưng không phân biệt hoa thường."""
    return chuan(chu).casefold()


class Nut:
    """Một phần tử như đã viết trong tệp."""

    def __init__(self, ten, thuoc_tinh=None, cha=None, dong=0):
        self.ten = ten
        self.tt = dict(thuoc_tinh or {})
        self.cha = cha
        self.dong = dong
        self.con = []  # Nut hoặc str (chữ)

    def phan_tu_con(self):
        return [c for c in self.con if isinstance(c, Nut)]

    def tim(self, *ten):
        """Mọi phần tử hậu duệ có tên trong `ten`, theo thứ tự viết trong tệp."""
        kq = []
        for c in self.con:
            if isinstance(c, Nut):
                if not ten or c.ten in ten:
                    kq.append(c)
                kq.extend(c.tim(*ten))
        return kq

    def to_tien(self, *ten):
        """Tổ tiên gần nhất có tên trong `ten` (hoặc None)."""
        n = self.cha
        while n is not None:
            if n.ten in ten:
                return n
            n = n.cha
        return None

    def chu(self):
        """Chữ hiển thị bên trong phần tử (đã chuẩn hóa)."""
        manh = []

        def di(n):
            for c in n.con:
                if isinstance(c, str):
                    manh.append(c)
                elif c.ten in ("br", "hr"):
                    manh.append(" ")
                elif c.ten not in THE_CSS_SCRIPT:
                    di(c)
                    if c.ten in KHOI + ("li", "td", "th", "tr"):
                        manh.append(" ")
        di(self)
        return chuan("".join(manh))

    def ten_goi(self):
        return f"<{self.ten}> ở dòng {self.dong}"


class _DocTep(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.goc = Nut("#gốc")
        self.ngan = [self.goc]
        self.doctype = None       # (nội dung, dòng)
        self.the_truoc_doctype = False
        self.chua_dong = []       # Nut
        self.dong_thua = []       # (tên, dòng)

    def handle_decl(self, decl):
        if self.doctype is None and decl.lower().startswith("doctype"):
            self.doctype = (chuan(decl), self.getpos()[0])
            self.the_truoc_doctype = bool(self.goc.con and any(isinstance(c, Nut) or c.strip() for c in self.goc.con))

    def handle_starttag(self, ten, tt):
        nut = Nut(ten, {k: (v if v is not None else "") for k, v in tt}, self.ngan[-1], self.getpos()[0])
        self.ngan[-1].con.append(nut)
        if ten not in THE_RONG:
            self.ngan.append(nut)

    def handle_startendtag(self, ten, tt):
        nut = Nut(ten, {k: (v if v is not None else "") for k, v in tt}, self.ngan[-1], self.getpos()[0])
        self.ngan[-1].con.append(nut)

    def handle_endtag(self, ten):
        if ten in THE_RONG:
            return
        for i in range(len(self.ngan) - 1, 0, -1):
            if self.ngan[i].ten == ten:
                self.chua_dong.extend(self.ngan[i + 1:])
                del self.ngan[i:]
                return
        self.dong_thua.append((ten, self.getpos()[0]))

    def handle_data(self, du_lieu):
        self.ngan[-1].con.append(du_lieu)

    def close(self):
        super().close()
        self.chua_dong.extend(self.ngan[1:])
        self.ngan = [self.goc]


class Trang:
    """Tệp HTML đã đọc: cây theo đúng cách viết, cùng các ghi nhận về thẻ đóng."""

    def __init__(self, duong_dan):
        self.duong_dan = Path(duong_dan)
        du_lieu = self.duong_dan.read_bytes()
        self.loi_ma_hoa = None
        try:
            self.nguon = du_lieu.decode("utf-8-sig")
        except UnicodeDecodeError:
            self.loi_ma_hoa = "Tệp không lưu bằng bảng mã UTF-8 (trong VS Code: góc dưới bên phải, chọn Save with Encoding, UTF-8)."
            self.nguon = du_lieu.decode("utf-8", errors="replace")
        doc = _DocTep()
        doc.feed(self.nguon)
        doc.close()
        self.goc = doc.goc
        self.doctype = doc.doctype
        self.the_truoc_doctype = doc.the_truoc_doctype
        self.chua_dong = doc.chua_dong
        self.dong_thua = doc.dong_thua

    def tim(self, *ten):
        return self.goc.tim(*ten)


def _luoi_mot_phan(cac_hang):
    """Xếp các ô của một phần bảng (danh sách tr) lên lưới, tính cả colspan, rowspan.

    Trả về danh sách hàng; mỗi hàng là dict {cột: (ô, loại)} với loại là 'goc', 'tren' (phần trải
    xuống của ô ở hàng trên) hoặc 'trai' (phần trải sang phải của ô bên trái).
    rowspan bị cắt ở cuối phần bảng, như trình duyệt làm.
    """
    luoi = [dict() for _ in cac_hang]
    for y, tr in enumerate(cac_hang):
        x = 0
        for o in [c for c in tr.phan_tu_con() if c.ten in ("td", "th")]:
            while x in luoi[y]:
                x += 1
            cs = _so_nguyen(o.tt.get("colspan"), 1)
            rs = min(_so_nguyen(o.tt.get("rowspan"), 1), len(cac_hang) - y)
            for dy in range(rs):
                for dx in range(cs):
                    loai = "goc" if (dy == 0 and dx == 0) else ("tren" if dy > 0 else "trai")
                    luoi[y + dy].setdefault(x + dx, (o, loai))
            x += cs
    return luoi


def _so_nguyen(gia_tri, mac_dinh):
    try:
        so = int(str(gia_tri).strip())
        return so if so >= 1 else mac_dinh
    except (TypeError, ValueError):
        return mac_dinh


class Bang:
    """Một bảng: các phần (đầu, thân, chân) và lưới ô của từng phần."""

    TEN_PHAN = {"dau": "đầu bảng", "than": "thân bảng", "chan": "chân bảng"}

    def __init__(self, table):
        self.table = table
        con = table.phan_tu_con()
        self.thead = [c for c in con if c.ten == "thead"]
        self.tbody = [c for c in con if c.ten == "tbody"]
        self.tfoot = [c for c in con if c.ten == "tfoot"]
        self.tr_truc_tiep = [c for c in con if c.ten == "tr"]
        hang = lambda ds: [tr for p in ds for tr in p.phan_tu_con() if tr.ten == "tr"]
        self.hang = {"dau": hang(self.thead), "than": self.tr_truc_tiep + hang(self.tbody), "chan": hang(self.tfoot)}
        # rowspan không vượt qua ranh giới phần bảng: mỗi tbody, nhóm tr viết trực tiếp, thead, tfoot là một nhóm
        self.luoi = {
            "dau": [h for p in self.thead for h in _luoi_mot_phan([t for t in p.phan_tu_con() if t.ten == "tr"])],
            "than": _luoi_mot_phan(self.tr_truc_tiep)
                    + [h for p in self.tbody for h in _luoi_mot_phan([t for t in p.phan_tu_con() if t.ten == "tr"])],
            "chan": [h for p in self.tfoot for h in _luoi_mot_phan([t for t in p.phan_tu_con() if t.ten == "tr"])],
        }

    def so_cot_tung_hang(self):
        """Danh sách (tên phần, số thứ tự hàng trong phần, số cột hàng đó chiếm, dòng trong tệp)."""
        kq = []
        for phan in ("dau", "than", "chan"):
            for i, h in enumerate(self.luoi[phan]):
                kq.append((phan, i + 1, (max(h) + 1) if h else 0, self.hang[phan][i].dong))
        return kq

    def so_cot(self):
        ds = [s for _, _, s, _ in self.so_cot_tung_hang()]
        return max(ds) if ds else 0

    def co_gop_o(self):
        return any(_so_nguyen(o.tt.get("colspan"), 1) > 1 or _so_nguyen(o.tt.get("rowspan"), 1) > 1
                   for o in self.table.tim("td", "th"))


class BaiKiem:
    """Gom các mục kiểm của một bài và in kết quả bằng tiếng Việt."""

    def __init__(self, tep_kiem_tra, ma_bai, mac_dinh="starter/index.html"):
        for luong in (sys.stdout, sys.stderr):
            try:
                luong.reconfigure(encoding="utf-8", errors="replace")
            except (AttributeError, ValueError):
                pass
        self.ma_bai = ma_bai
        thu_muc = Path(tep_kiem_tra).resolve().parent
        doi_so = [a for a in sys.argv[1:] if not a.startswith("--")]
        self.tep = Path(doi_so[0]).resolve() if doi_so else thu_muc / mac_dinh
        self.kq = []       # (đạt?, tên mục, [dòng chi tiết])
        self.nhac = []     # lưu ý không tính điểm
        if not self.tep.is_file():
            print(f"Không thấy tệp cần kiểm: {self.tep}")
            print("Hãy kiểm tra tên tệp, hoặc chạy: python kiem_tra.py duong/dan/toi/index.html")
            sys.exit(2)
        self.trang = Trang(self.tep)
        if self.trang.loi_ma_hoa:
            self._ghi(False, "Tệp lưu bằng bảng mã UTF-8", [self.trang.loi_ma_hoa])

    # ---------- ghi nhận ----------
    def _ghi(self, dat, ten_muc, chi_tiet=None):
        chi_tiet = list(chi_tiet or [])
        if len(chi_tiet) > 5:
            chi_tiet = chi_tiet[:5] + [f"... và {len(chi_tiet) - 5} chỗ khác."]
        self.kq.append((bool(dat), ten_muc, [] if dat else chi_tiet))
        return bool(dat)

    def _vi_tri_chu(self, chu):
        """Mô tả phần tử trong cùng đang chứa `chu` (để chỉ cho người làm biết chữ đang nằm ở đâu)."""
        can = khop(chu)
        tot = None
        for n in self.trang.tim():
            if n.ten in ("html", "head", "title") or n.to_tien("head"):
                continue
            if can in khop(n.chu()):
                tot = n
        if tot is None:
            return f"chưa thấy chữ \"{chu}\" trong phần thân trang"
        if tot.ten == "body":
            return f"chữ \"{chu}\" đang nằm trực tiếp trong <body>, chưa có thẻ nào bao"
        return f"chữ \"{chu}\" đang nằm trong {tot.ten_goi()}"

    # ---------- bộ khung ----------
    def bo_khung(self, tieu_de=None):
        """Bộ khung trang: DOCTYPE, html lang="vi", head (charset, viewport, title), body."""
        t = self.trang
        if t.doctype is None:
            self._ghi(False, "Dòng khai báo loại tài liệu", ["Chưa thấy <!DOCTYPE html> ở đầu tệp."])
        elif khop(t.doctype[0]) != "doctype html":
            self._ghi(False, "Dòng khai báo loại tài liệu", [f"Dòng {t.doctype[1]} đang ghi <!{t.doctype[0]}>, cần là <!DOCTYPE html>."])
        elif t.the_truoc_doctype:
            self._ghi(False, "Dòng khai báo loại tài liệu", [f"<!DOCTYPE html> đang ở dòng {t.doctype[1]}, sau nội dung khác; nó phải là dòng đầu tiên."])
        else:
            self._ghi(True, "Dòng khai báo loại tài liệu ở đầu tệp")

        html, head, body = t.tim("html"), t.tim("head"), t.tim("body")
        loi = []
        if len(html) != 1:
            loi.append(f"Cần đúng một phần tử html, tệp đang có {len(html)}.")
        elif html[0].tt.get("lang", "").strip().lower() != "vi":
            co = html[0].tt.get("lang")
            loi.append("Thẻ <html> chưa có thuộc tính lang=\"vi\"." if co is None else f"Thẻ <html> đang ghi lang=\"{co}\", nội dung tiếng Việt cần lang=\"vi\".")
        self._ghi(not loi, "Phần tử gốc html có lang=\"vi\"", loi)

        loi = []
        if len(head) != 1:
            loi.append(f"Cần đúng một phần tử head, tệp đang có {len(head)}.")
        if len(body) != 1:
            loi.append(f"Cần đúng một phần tử body, tệp đang có {len(body)}.")
        if len(html) == 1 and len(head) == 1 and len(body) == 1:
            con = html[0].phan_tu_con()
            if head[0].cha is not html[0] or body[0].cha is not html[0]:
                loi.append("head và body phải là hai con trực tiếp của html (kiểm lại thẻ đóng </head>, </html>).")
            elif [c.ten for c in con] != ["head", "body"]:
                loi.append("Trong html chỉ có head rồi tới body, theo đúng thứ tự đó; đang có: " + ", ".join(c.ten for c in con) + ".")
        self._ghi(not loi, "head và body nằm trong html, head đứng trước", loi)

        dau = head[0] if len(head) == 1 else None
        meta = dau.tim("meta") if dau else []
        charset = [m for m in meta if "charset" in m.tt]
        loi = []
        if not charset:
            ngoai = [m for m in t.tim("meta") if "charset" in m.tt]
            loi.append("Chưa thấy <meta charset=\"UTF-8\"> trong head." + (f" (Có một thẻ ở dòng {ngoai[0].dong} nhưng nằm ngoài head.)" if ngoai else ""))
        else:
            if charset[0].tt["charset"].strip().lower() != "utf-8":
                loi.append(f"Dòng {charset[0].dong}: charset đang là \"{charset[0].tt['charset']}\", cần \"UTF-8\".")
            if dau.phan_tu_con()[0] is not charset[0]:
                loi.append(f"Dòng khai báo bảng mã (dòng {charset[0].dong}) phải đứng đầu tiên trong head; đang đứng sau <{dau.phan_tu_con()[0].ten}>.")
        self._ghi(not loi, "Khai báo bảng mã UTF-8 đứng đầu head", loi)

        vp = [m for m in meta if m.tt.get("name", "").strip().lower() == "viewport"]
        loi = []
        if not vp:
            loi.append("Chưa thấy thẻ viewport (<meta name=\"viewport\" ...>) trong head.")
        else:
            phan = {}
            for manh in re.split(r"[,;]", vp[0].tt.get("content", "")):
                if "=" in manh:
                    k, v = manh.split("=", 1)
                    phan[k.strip().lower()] = v.strip().lower()
            if phan.get("width") != "device-width":
                loi.append(f"Dòng {vp[0].dong}: content của thẻ viewport cần có width=device-width.")
            try:
                ti_le = float(phan.get("initial-scale", "x"))
            except ValueError:
                ti_le = None
            if ti_le != 1.0:
                loi.append(f"Dòng {vp[0].dong}: content của thẻ viewport cần có initial-scale=1.0.")
        self._ghi(not loi, "Thẻ viewport trong head", loi)

        title = dau.tim("title") if dau else []
        loi = []
        if len(title) != 1:
            loi.append(f"head cần đúng một thẻ title, đang có {len(title)}.")
        elif not title[0].chu():
            loi.append(f"Thẻ title ở dòng {title[0].dong} đang rỗng.")
        elif tieu_de is not None and chuan(title[0].chu()) != chuan(tieu_de):
            loi.append(f"Tên trang đang là \"{title[0].chu()}\", đề yêu cầu \"{tieu_de}\".")
        self._ghi(not loi, "Tên trang (title)" + (f" là \"{tieu_de}\"" if tieu_de else " không rỗng"), loi)

        loi = []
        duoc_ngoai_body = {"html", "head", "body", "meta", "title", "link", "base"}
        for n in t.tim():
            if n.ten not in duoc_ngoai_body and not n.to_tien("body") and not n.to_tien("head"):
                loi.append(f"{n.ten_goi()} nằm ngoài body; mọi nội dung người xem thấy phải ở trong body.")
        for n in (dau.phan_tu_con() if dau else []):
            if n.ten not in duoc_ngoai_body | THE_CSS_SCRIPT:
                loi.append(f"{n.ten_goi()} nằm trong head; head chỉ chứa thông tin cho trình duyệt.")
        for c in t.goc.con + (html[0].con if len(html) == 1 else []):
            if isinstance(c, str) and c.strip():
                loi.append(f"Có chữ \"{chuan(c)[:40]}\" nằm ngoài body.")
        self._ghi(not loi, "Nội dung hiển thị nằm trong body", loi)

    # ---------- thẻ đóng và quan hệ cha con ----------
    def dong_the(self):
        """Mọi thẻ không rỗng đều có thẻ đóng (quy ước viết mã của môn), không có thẻ đóng thừa."""
        loi = [f"{n.ten_goi()} chưa có thẻ đóng </{n.ten}> đúng chỗ." for n in self.trang.chua_dong]
        loi += [f"Thẻ đóng </{ten}> ở dòng {dong} không khớp với thẻ mở nào." for ten, dong in self.trang.dong_thua]
        return self._ghi(not loi, "Thẻ mở nào cũng có thẻ đóng, đóng đúng thứ tự", loi)

    def long_nhau(self):
        """Quan hệ cha con đúng: li trong danh sách, ô trong hàng, hàng trong bảng, không đặt khối trong p hay tiêu đề."""
        loi = []
        for n in self.trang.tim():
            cha = n.cha.ten if n.cha else ""
            if n.ten == "li" and cha not in ("ul", "ol"):
                loi.append(f"{n.ten_goi()} không nằm trực tiếp trong ul hoặc ol (đang nằm trong <{cha}>).")
            elif n.ten in ("ul", "ol"):
                for c in n.phan_tu_con():
                    if c.ten != "li":
                        loi.append(f"{c.ten_goi()} nằm trực tiếp trong <{n.ten}>; danh sách chỉ chứa các li.")
                for c in n.con:
                    if isinstance(c, str) and c.strip():
                        loi.append(f"Chữ \"{chuan(c)[:30]}\" nằm trực tiếp trong <{n.ten}> ở dòng {n.dong}, ngoài mọi li.")
            elif n.ten in ("td", "th") and cha != "tr":
                loi.append(f"{n.ten_goi()} không nằm trực tiếp trong một hàng tr (đang nằm trong <{cha}>).")
            elif n.ten == "tr":
                if cha not in ("table", "thead", "tbody", "tfoot"):
                    loi.append(f"{n.ten_goi()} không nằm trong table (đang nằm trong <{cha}>).")
                for c in n.phan_tu_con():
                    if c.ten not in ("td", "th"):
                        loi.append(f"{c.ten_goi()} nằm trực tiếp trong tr; hàng chỉ chứa ô th, td.")
            elif n.ten in ("thead", "tbody", "tfoot"):
                if cha != "table":
                    loi.append(f"{n.ten_goi()} không nằm trực tiếp trong table.")
                for c in n.phan_tu_con():
                    if c.ten != "tr":
                        loi.append(f"{c.ten_goi()} nằm trực tiếp trong <{n.ten}>; phần này chỉ chứa các hàng tr.")
            elif n.ten == "table":
                for c in n.phan_tu_con():
                    if c.ten not in ("thead", "tbody", "tfoot", "tr", "caption", "colgroup"):
                        loi.append(f"{c.ten_goi()} nằm trực tiếp trong table; bảng chỉ chứa thead, tbody, tfoot hoặc tr.")
            if n.ten in KHOI + ("li",) and cha in ("p",) + TIEU_DE:
                loi.append(f"{n.ten_goi()} nằm trong <{cha}> ở dòng {n.cha.dong}; không đặt khối này trong đoạn văn hay tiêu đề (xem lại thẻ đóng </{cha}>).")
            if n.ten == "a" and n.to_tien("a"):
                loi.append(f"{n.ten_goi()} nằm trong một liên kết khác.")
        return self._ghi(not loi, "Thẻ lồng nhau đúng quan hệ cha con", loi)

    # ---------- thứ bị cấm ở buổi này ----------
    def khong_dung(self, cho_phep=()):
        """Không CSS, không script, không thẻ và thuộc tính trình bày lỗi thời, không thẻ chưa học, không dùng bảng để dàn trang."""
        css, cu, chua_hoc, dan_trang = [], [], [], []
        for n in self.trang.tim():
            if n.ten in THE_CSS_SCRIPT:
                css.append(f"{n.ten_goi()}: buổi này chưa dùng CSS và không viết JavaScript.")
            if n.ten == "link" and "stylesheet" in n.tt.get("rel", "").lower():
                css.append(f"{n.ten_goi()} nạp tệp CSS: buổi này chưa dùng CSS.")
            for k in n.tt:
                if k == "style":
                    css.append(f"Thuộc tính style ở {n.ten_goi()}: buổi này chưa dùng CSS.")
                elif k.startswith("on"):
                    css.append(f"Thuộc tính {k} ở {n.ten_goi()}: môn này không viết JavaScript.")
                elif k in THUOC_TINH_LOI_THOI:
                    cu.append(f"Thuộc tính {k} ở {n.ten_goi()} là thuộc tính trình bày đã lỗi thời.")
                elif k in ("width", "height") and n.ten != "img":
                    cu.append(f"Thuộc tính {k} ở {n.ten_goi()}: kích thước chỉ ghi cho ảnh, phần còn lại là việc của CSS.")
                elif k in THUOC_TINH_CHUA_HOC and k not in cho_phep:
                    chua_hoc.append(f"Thuộc tính {k} ở {n.ten_goi()} chưa học ở buổi này.")
            if n.ten in THE_LOI_THOI:
                cu.append(f"{n.ten_goi()} là thẻ trình bày, không dùng (trình bày là việc của CSS ở các buổi sau).")
            if n.ten in THE_CHUA_HOC and n.ten not in cho_phep:
                chua_hoc.append(f"{n.ten_goi()} chưa học ở buổi này.")
            if n.ten in THE_CHI_NHAC and n.ten not in cho_phep:
                self.nhac.append(f"{n.ten_goi()} chưa học ở buổi này; bài này không cần tới.")
        for tb in self.trang.tim("table"):
            if tb.to_tien("table"):
                dan_trang.append(f"{tb.ten_goi()} nằm trong một bảng khác.")
            la = [c for c in tb.tim(*(TIEU_DE + ("ul", "ol", "blockquote", "hr", "img"))) if c.to_tien("table") is tb]
            if la:
                dan_trang.append(f"Bảng ở dòng {tb.dong} chứa {la[0].ten_goi()}: bảng chỉ dành cho dữ liệu có hàng và cột, không dùng để xếp bố cục.")
            if not tb.tim("th"):
                dan_trang.append(f"Bảng ở dòng {tb.dong} không có ô tiêu đề (th) nào: hàng hoặc cột của bảng dữ liệu phải có tên.")
        self._ghi(not css, "Không có CSS và JavaScript", css)
        self._ghi(not cu, "Không có thẻ, thuộc tính trình bày lỗi thời", cu)
        self._ghi(not chua_hoc, "Chỉ dùng thẻ đã học ở buổi này", chua_hoc)
        if self.trang.tim("table"):
            self._ghi(not dan_trang, "Bảng chỉ dùng cho dữ liệu, có ô tiêu đề", dan_trang)

    # ---------- nội dung ----------
    def dan_y(self, mong_doi=None, so_h2_it_nhat=None):
        """Tiêu đề: đúng một h1, cấp không nhảy bậc; nếu có `mong_doi` thì so cả dàn ý [(cấp, chữ), ...]."""
        ds = [(int(n.ten[1]), n.chu(), n) for n in self.trang.tim(*TIEU_DE)]
        loi = []
        so_h1 = sum(1 for c, _, _ in ds if c == 1)
        if so_h1 != 1:
            loi.append(f"Trang cần đúng một tiêu đề cấp 1 (h1), đang có {so_h1}.")
        elif ds[0][0] != 1:
            loi.append(f"Tiêu đề đầu tiên của trang phải là h1, đang là {ds[0][2].ten_goi()}.")
        truoc = 0
        for cap, chu_td, n in ds:
            if cap > truoc + 1 and truoc > 0:
                loi.append(f"Tiêu đề \"{chu_td}\" (h{cap}, dòng {n.dong}) đứng sau một tiêu đề h{truoc}: nhảy cấp, cần h{truoc + 1}.")
            if not chu_td:
                loi.append(f"Tiêu đề h{cap} ở dòng {n.dong} đang rỗng.")
            truoc = cap
        self._ghi(not loi, "Đúng một h1, cấp tiêu đề không nhảy bậc", loi)
        if so_h2_it_nhat is not None:
            so = sum(1 for c, _, _ in ds if c == 2)
            self._ghi(so >= so_h2_it_nhat, f"Có ít nhất {so_h2_it_nhat} mục lớn (h2)", [f"Trang đang có {so} tiêu đề h2."])
        if mong_doi is not None:
            loi = []
            co = [(c, khop(t_)) for c, t_, _ in ds]
            for cap, chu_td in mong_doi:
                if (cap, khop(chu_td)) in co:
                    continue
                khac = [c for c, t_ in co if t_ == khop(chu_td)]
                if khac:
                    loi.append(f"\"{chu_td}\" đang là tiêu đề cấp {khac[0]}; theo dàn ý của đề nó ở cấp {cap}.")
                else:
                    loi.append(f"Chưa có tiêu đề cấp {cap} \"{chu_td}\" ({self._vi_tri_chu(chu_td)}).")
            thua = [f"\"{t_}\" (h{c})" for c, t_, _ in ds if (c, khop(t_)) not in [(a, khop(b)) for a, b in mong_doi]]
            if thua and not loi:
                loi.append("Có tiêu đề ngoài dàn ý của đề: " + ", ".join(thua) + ".")
            if not loi and co != [(a, khop(b)) for a, b in mong_doi]:
                loi.append("Các tiêu đề đủ nhưng sai thứ tự so với đề.")
            self._ghi(not loi, "Dàn ý của trang khớp với đề", loi)

    def noi_dung(self, chu, the, ten_muc, trong=None):
        """Chữ `chu` phải nằm trong một phần tử `the` (tên hoặc bộ tên); `trong`: phần tử đó phải có tổ tiên này."""
        ten = (the,) if isinstance(the, str) else tuple(the)
        can = khop(chu)
        ung_vien = [n for n in self.trang.tim(*ten) if can in khop(n.chu())]
        if trong:
            ung_vien = [n for n in ung_vien if n.to_tien(trong)]
        return self._ghi(bool(ung_vien), ten_muc, [_hoa_dau(self._vi_tri_chu(chu)) + "."])

    def chu_rieng(self, chu, the, ten_muc):
        """Như noi_dung nhưng phần tử `the` chỉ bao đúng chữ đó (dùng cho strong, b, em: không bao cả câu)."""
        ten = (the,) if isinstance(the, str) else tuple(the)
        dung = [n for n in self.trang.tim(*ten) if khop(n.chu()).strip(" .,:;") == khop(chu).strip(" .,:;")]
        if dung:
            return self._ghi(True, ten_muc)
        rong = [n for n in self.trang.tim(*ten) if khop(chu) in khop(n.chu())]
        if rong:
            return self._ghi(False, ten_muc, [f"{rong[0].ten_goi()} đang bao \"{rong[0].chu()[:60]}\"; chỉ đánh dấu đúng cụm \"{chu}\"."])
        return self._ghi(False, ten_muc, [_hoa_dau(self._vi_tri_chu(chu)) + "."])

    def danh_sach(self, loai, cac_muc, ten_muc):
        """Một danh sách `loai` ('ul' hoặc 'ol') có đúng các mục `cac_muc`, mỗi mục một li; với ol còn phải đúng thứ tự."""
        can = [khop(m) for m in cac_muc]
        ten_loai = {"ul": "danh sách không thứ tự (ul)", "ol": "danh sách có thứ tự (ol)"}
        tot = None
        for ds in self.trang.tim("ul", "ol"):
            li = [khop(c.chu()) for c in ds.phan_tu_con() if c.ten == "li"]
            trung = sum(1 for m in can if any(m in x for x in li))
            if trung and (tot is None or trung > tot[1]):
                tot = (ds, trung, li)
        if tot is None:
            return self._ghi(False, ten_muc, [f"Chưa có danh sách nào chứa các mục này ({self._vi_tri_chu(cac_muc[0])}).",
                                              "Mỗi mục cần là một li trong " + ten_loai[loai] + "."])
        ds, _, li = tot
        loi = []
        if ds.ten != loai:
            loi.append(f"Các mục đang nằm trong <{ds.ten}> ở dòng {ds.dong}; theo ý nghĩa của nội dung, cần {ten_loai[loai]}.")
        thieu = [m for m, c in zip(cac_muc, can) if not any(c in x for x in li)]
        for m in thieu:
            loi.append(f"Danh sách ở dòng {ds.dong} chưa có mục \"{m}\".")
        if not thieu:
            if len(li) != len(can):
                loi.append(f"Danh sách ở dòng {ds.dong} có {len(li)} mục (li), đề có {len(can)} mục; mỗi mục một li.")
            else:
                vi_tri = [next(i for i, x in enumerate(li) if c in x) for c in can]
                if loai == "ol" and vi_tri != sorted(vi_tri):
                    loi.append(f"Các mục của danh sách ở dòng {ds.dong} chưa theo đúng thứ tự của đề.")
        return self._ghi(not loi, ten_muc, loi)

    # ---------- ảnh và liên kết ----------
    def anh(self, src, ten_muc="Ảnh", goc=None, rong=None, rong_toi_da=None, alt_it_nhat=8):
        """Ảnh có đúng `src`, tệp ảnh tồn tại, có alt mô tả, có width và height đúng tỷ lệ ảnh gốc `goc`=(rộng, cao)."""
        ds = self.trang.tim("img")
        anh = [n for n in ds if n.tt.get("src", "").strip() == src]
        if not anh:
            co = ", ".join(f"\"{n.tt.get('src', '')}\" (dòng {n.dong})" for n in ds) or "chưa có thẻ img nào"
            self._ghi(False, f"{ten_muc}: đường dẫn tới tệp ảnh", [f"Chưa có ảnh với src=\"{src}\"; trong tệp: {co}."])
            return
        n = anh[0]
        tep_anh = self.tep.parent / src
        self._ghi(tep_anh.is_file(), f"{ten_muc}: đường dẫn tới tệp ảnh",
                  [f"Không thấy tệp {src} tính từ thư mục chứa trang ({self.tep.parent.name}/)."])
        alt = n.tt.get("alt")
        loi = []
        if alt is None:
            loi.append(f"{n.ten_goi()} chưa có thuộc tính alt.")
        elif len(chuan(alt)) < alt_it_nhat:
            loi.append(f"alt ở dòng {n.dong} đang là \"{alt}\": cần một câu ngắn mô tả ảnh cho người không nhìn thấy ảnh.")
        elif re.search(r"\.(png|jpe?g|gif|svg|webp)\b", alt, re.I) or khop(alt) in ("ảnh", "hình ảnh", "image", "picture"):
            loi.append(f"alt ở dòng {n.dong} đang là \"{alt}\": mô tả nội dung ảnh, không ghi tên tệp.")
        self._ghi(not loi, f"{ten_muc}: chữ thay thế (alt) mô tả ảnh", loi)
        loi = []
        w, h = n.tt.get("width", ""), n.tt.get("height", "")
        if not (w.isdigit() and h.isdigit()):
            loi.append(f"{n.ten_goi()} cần đủ width và height, giá trị là số nguyên không kèm đơn vị (đang có width=\"{w}\", height=\"{h}\").")
        else:
            if rong is not None and int(w) != rong:
                loi.append(f"Đề yêu cầu ảnh hiện rộng {rong} px, đang ghi width=\"{w}\".")
            if rong_toi_da is not None and int(w) > rong_toi_da:
                loi.append(f"width=\"{w}\" rộng hơn phần thân trang ở màn hình 390 px ({rong_toi_da} px): trang sẽ phải cuộn ngang.")
            if goc and abs(int(w) * goc[1] - int(h) * goc[0]) > max(goc):
                loi.append(f"width=\"{w}\" height=\"{h}\" làm ảnh méo: ảnh gốc {goc[0]} x {goc[1]}, hai số phải cùng tỷ lệ.")
        self._ghi(not loi, f"{ten_muc}: kích thước hiển thị đúng tỷ lệ", loi)

    def lien_ket(self, chu, ten_muc, href=None, href_bat_dau=None, tab_moi=None):
        """Liên kết có chữ bấm chứa `chu`; kiểm địa chỉ đích và cách mở (tab_moi=True: target="_blank" kèm rel="noopener")."""
        ds = [n for n in self.trang.tim("a") if khop(chu) in khop(n.chu())]
        if not ds:
            return self._ghi(False, ten_muc, [f"Chưa có liên kết nào có chữ bấm \"{chu}\" ({self._vi_tri_chu(chu)})."])
        n, loi = ds[0], []
        dich = n.tt.get("href", "").strip()
        if not dich or dich == "#":
            loi.append(f"{n.ten_goi()} chưa có địa chỉ đích (href).")
        elif href is not None and dich != href:
            loi.append(f"href ở dòng {n.dong} đang là \"{dich}\", đề yêu cầu \"{href}\".")
        elif href_bat_dau is not None and not dich.startswith(href_bat_dau):
            loi.append(f"href ở dòng {n.dong} đang là \"{dich}\", cần bắt đầu bằng \"{href_bat_dau}\".")
        muc_tieu = n.tt.get("target")
        rel = n.tt.get("rel", "").lower().split()
        if tab_moi is True:
            if muc_tieu != "_blank":
                loi.append(f"Liên kết ở dòng {n.dong} cần mở ở tab mới (target=\"_blank\").")
            elif "noopener" not in rel:
                loi.append(f"Liên kết ở dòng {n.dong} mở tab mới nhưng thiếu rel=\"noopener\".")
        elif tab_moi is False and muc_tieu is not None:
            loi.append(f"Liên kết ở dòng {n.dong} cần mở ngay trong tab hiện tại: bỏ target.")
        return self._ghi(not loi, ten_muc, loi)

    def moi_anh_va_lien_ket(self):
        """Quy tắc chung: ảnh nào cũng có src, alt, width, height và tệp ảnh tồn tại; liên kết nào cũng có href, chữ bấm; mở tab mới thì kèm rel="noopener"."""
        loi = []
        for n in self.trang.tim("img"):
            src = n.tt.get("src", "").strip()
            if not src:
                loi.append(f"{n.ten_goi()} chưa có src.")
            elif not re.match(r"^[a-z]+:", src) and not (self.tep.parent / src).is_file():
                loi.append(f"{n.ten_goi()}: không thấy tệp {src} tính từ thư mục chứa trang.")
            if not chuan(n.tt.get("alt", "")):
                loi.append(f"{n.ten_goi()} chưa có chữ thay thế (alt).")
            if not (n.tt.get("width", "").isdigit() and n.tt.get("height", "").isdigit()):
                loi.append(f"{n.ten_goi()} chưa đủ width và height (số nguyên).")
        self._ghi(not loi, "Ảnh nào cũng có src đúng, alt, width, height", loi) if self.trang.tim("img") else None
        loi = []
        for n in self.trang.tim("a"):
            dich = n.tt.get("href", "").strip()
            if not dich or dich == "#":
                loi.append(f"{n.ten_goi()} chưa có địa chỉ đích (href).")
            if not n.chu() and not n.tim("img"):
                loi.append(f"{n.ten_goi()} không có chữ để bấm.")
            if n.tt.get("target") == "_blank" and "noopener" not in n.tt.get("rel", "").lower().split():
                loi.append(f"{n.ten_goi()} mở tab mới nhưng thiếu rel=\"noopener\".")
        self._ghi(not loi, "Liên kết nào cũng có href, chữ bấm; mở tab mới thì kèm rel=\"noopener\"", loi) if self.trang.tim("a") else None

    # ---------- bảng ----------
    def _lay_bang(self, vi_tri, ten_muc):
        ds = [t for t in self.trang.tim("table") if not t.to_tien("table")]
        if len(ds) <= vi_tri:
            for phan in ("các phần của bảng (đầu, thân, chân)", "số cột của từng hàng", "nội dung và loại ô đúng vị trí"):
                self._ghi(False, f"{ten_muc}: {phan}", [f"Chưa thấy bảng thứ {vi_tri + 1} trong trang (trang đang có {len(ds)} bảng)."])
            return None
        return Bang(ds[vi_tri])

    def bang(self, ten_muc, dau=None, than=None, chan=None, vi_tri=0):
        """So bảng thứ `vi_tri` với lưới ô mong đợi.

        Mỗi phần (dau, than, chan) là danh sách hàng; mỗi hàng là danh sách ô theo CỘT CỦA LƯỚI:
        "#chữ" là ô tiêu đề (th), "chữ" là ô dữ liệu (td), "^" là chỗ đã bị ô ở hàng trên trải xuống (rowspan),
        "<" là chỗ đã bị ô bên trái trải sang (colspan).
        """
        b = self._lay_bang(vi_tri, ten_muc)
        if b is None:
            return
        mong = {"dau": dau, "than": than, "chan": chan}
        # 1. các phần của bảng
        loi = []
        if dau is not None and not b.thead:
            loi.append("Bảng có hàng tiêu đề cột: hàng đó cần nằm trong đầu bảng (thead).")
        if chan is not None and not b.tfoot:
            loi.append("Bảng có hàng ghi chú hoặc tổng kết: hàng đó cần nằm trong chân bảng (tfoot).")
        if (dau is not None or chan is not None) and (b.tr_truc_tiep or not b.tbody):
            loi.append("Bảng đã chia phần thì các hàng dữ liệu cần nằm trong thân bảng (tbody), không viết tr ngay trong table.")
        thu_tu = [c.ten for c in b.table.phan_tu_con() if c.ten in ("thead", "tbody", "tfoot")]
        if thu_tu != sorted(thu_tu, key=["thead", "tbody", "tfoot"].index):
            loi.append("Thứ tự các phần trong table phải là thead, tbody, tfoot; đang là: " + ", ".join(thu_tu) + ".")
        if len(b.thead) > 1 or len(b.tfoot) > 1:
            loi.append("Mỗi bảng chỉ có một thead và một tfoot.")
        self._ghi(not loi, f"{ten_muc}: các phần của bảng (đầu, thân, chân)", loi)
        # 2. số cột từng hàng
        so_cot_mong = max(len(h) for p in mong.values() if p for h in p)
        loi = []
        for phan, stt, so, dong in b.so_cot_tung_hang():
            if so != so_cot_mong:
                loi.append(f"Hàng {stt} của {Bang.TEN_PHAN[phan]} (dòng {dong}) chiếm {so} cột, bảng có {so_cot_mong} cột: đếm lại số ô và các ô gộp.")
        if not b.so_cot_tung_hang():
            loi.append("Bảng chưa có hàng nào.")
        self._ghi(not loi, f"{ten_muc}: mọi hàng chiếm đúng {so_cot_mong} cột", loi)
        # 3. nội dung và loại ô
        loi = []
        for phan in ("dau", "than", "chan"):
            hang_mong = mong[phan] or []
            luoi = b.luoi[phan]
            if len(luoi) != len(hang_mong):
                loi.append(f"{Bang.TEN_PHAN[phan].capitalize()} đang có {len(luoi)} hàng, đề có {len(hang_mong)} hàng.")
                continue
            for y, hang in enumerate(hang_mong):
                for x, o_mong in enumerate(hang):
                    cho = f"{Bang.TEN_PHAN[phan].capitalize()}, hàng {y + 1}, cột {x + 1}"
                    thuc = luoi[y].get(x)
                    if thuc is None:
                        loi.append(f"{cho}: chưa có ô nào (cần \"{o_mong.lstrip('#')}\").")
                        continue
                    o, loai = thuc
                    if o_mong == "^":
                        if loai != "tren":
                            loi.append(f"{cho}: chỗ này thuộc về ô ở hàng trên trải xuống (gộp hàng), đang là ô riêng \"{o.chu()[:30]}\".")
                    elif o_mong == "<":
                        if loai != "trai":
                            loi.append(f"{cho}: chỗ này thuộc về ô bên trái trải sang (gộp cột), đang là ô riêng \"{o.chu()[:30]}\".")
                    else:
                        la_th = o_mong.startswith("#")
                        chu_mong = o_mong.lstrip("#")
                        if loai != "goc":
                            loi.append(f"{cho}: cần ô \"{chu_mong}\", chỗ này đang bị ô \"{o.chu()[:30]}\" (dòng {o.dong}) gộp sang.")
                        elif khop(o.chu()) != khop(chu_mong):
                            loi.append(f"{cho}: cần \"{chu_mong}\", đang là \"{o.chu()[:40]}\".")
                        elif la_th != (o.ten == "th"):
                            loi.append(f"{cho} (\"{chu_mong}\"): " + ("ô này gọi tên cột hoặc hàng, cần là ô tiêu đề (th)." if la_th else "ô này là dữ liệu, cần là ô dữ liệu (td)."))
        self._ghi(not loi, f"{ten_muc}: nội dung và loại ô đúng vị trí", loi)

    def bang_tu_thiet_ke(self, ten_muc, vi_tri=0, cot_it_nhat=2, hang_than_it_nhat=2, can_dau=False, can_chan=False, can_gop=False):
        """Bảng do sinh viên tự thiết kế: lưới ô nhất quán và các ràng buộc tối thiểu."""
        b = self._lay_bang(vi_tri, ten_muc)
        if b is None:
            return
        ds = b.so_cot_tung_hang()
        so_cot = b.so_cot()
        loi = [f"Hàng {stt} của {Bang.TEN_PHAN[p]} (dòng {dong}) chiếm {so} cột, hàng rộng nhất chiếm {so_cot} cột." for p, stt, so, dong in ds if so != so_cot]
        self._ghi(not loi and bool(ds), f"{ten_muc}: mọi hàng chiếm cùng số cột", loi or ["Bảng chưa có hàng nào."])
        loi = []
        if so_cot < cot_it_nhat:
            loi.append(f"Bảng có {so_cot} cột, cần ít nhất {cot_it_nhat}.")
        if len(b.hang["than"]) < hang_than_it_nhat:
            loi.append(f"Thân bảng có {len(b.hang['than'])} hàng, cần ít nhất {hang_than_it_nhat}.")
        if not b.table.tim("th"):
            loi.append("Bảng chưa có ô tiêu đề (th).")
        if can_dau and not (b.thead and b.tbody and not b.tr_truc_tiep):
            loi.append("Bảng cần đầu bảng (thead) cho hàng tiêu đề cột và thân bảng (tbody) cho dữ liệu.")
        if can_dau and b.hang["dau"] and any(o.ten != "th" for tr in b.hang["dau"] for o in tr.phan_tu_con()):
            loi.append("Các ô trong đầu bảng gọi tên cột nên phải là ô tiêu đề (th).")
        if can_chan and not b.tfoot:
            loi.append("Bảng cần chân bảng (tfoot) cho hàng tổng kết hoặc ghi chú.")
        thu_tu = [c.ten for c in b.table.phan_tu_con() if c.ten in ("thead", "tbody", "tfoot")]
        if thu_tu != sorted(thu_tu, key=["thead", "tbody", "tfoot"].index):
            loi.append("Thứ tự các phần trong table phải là thead, tbody, tfoot.")
        if can_gop and not b.co_gop_o():
            loi.append("Bảng cần ít nhất một ô gộp (colspan hoặc rowspan) đúng với dữ liệu.")
        self._ghi(not loi, f"{ten_muc}: đủ ràng buộc tối thiểu của đề", loi)

    # ---------- đếm ----------
    def it_nhat(self, the, so, ten_muc, trong=None):
        """Có ít nhất `so` phần tử `the` (tên hoặc bộ tên), tùy chọn chỉ đếm bên trong tổ tiên `trong`."""
        ten = (the,) if isinstance(the, str) else tuple(the)
        ds = [n for n in self.trang.tim(*ten) if not trong or n.to_tien(trong)]
        return self._ghi(len(ds) >= so, ten_muc, [f"Trang đang có {len(ds)}, cần ít nhất {so}."])

    def danh_sach_it_nhat(self, loai, so_muc, ten_muc):
        """Có ít nhất một danh sách `loai` với từ `so_muc` mục trở lên."""
        ds = [len([c for c in n.phan_tu_con() if c.ten == "li"]) for n in self.trang.tim(loai)]
        return self._ghi(any(s >= so_muc for s in ds), ten_muc,
                         [f"Chưa có <{loai}> nào đủ {so_muc} mục (các danh sách <{loai}> đang có số mục: {ds or 'không có'})."])

    def khong_con(self, the, ten_muc, goi_y):
        """Trang không còn phần tử `the` nào (ví dụ đoạn văn cũ dùng br đã được thay bằng bảng)."""
        ds = self.trang.tim(the)
        return self._ghi(not ds, ten_muc, [f"Vẫn còn {ds[0].ten_goi()}: {goi_y}"] if ds else [])

    # ---------- bổ sung ở Session 03 (không đổi hành vi các hàm phía trên) ----------
    def nhom(self, ten):
        """Mở một nhóm mục kiểm: ket_luan() in dòng `ten` trước các mục được ghi từ đây trở đi."""
        if not hasattr(self, "_moc_nhom"):
            self._moc_nhom = {}
        self._moc_nhom[len(self.kq)] = ten

    def co_tep(self, duong_dan, ten_muc, goi_y=""):
        """Tệp hoặc thư mục `duong_dan` (tính từ thư mục chứa trang) phải có; kết thúc bằng "/" nghĩa là thư mục."""
        dich = self.tep.parent / duong_dan
        dat = dich.is_dir() if duong_dan.endswith("/") else dich.is_file()
        loai = "thư mục" if duong_dan.endswith("/") else "tệp"
        return self._ghi(dat, ten_muc, [f"Chưa thấy {loai} {duong_dan} tính từ thư mục chứa trang ({self.tep.parent.name}/). {goi_y}".strip()])

    def khong_co_tep(self, duong_dan, ten_muc, goi_y=""):
        """Tệp `duong_dan` (tính từ thư mục chứa trang) không còn nằm ở đó (ví dụ ảnh đã được chuyển vào images/)."""
        dich = self.tep.parent / duong_dan
        return self._ghi(not dich.exists(), ten_muc, [f"Vẫn còn {duong_dan} trong thư mục {self.tep.parent.name}/. {goi_y}".strip()])

    def thuoc_muc(self, tieu_de, the, ten_muc, so=1):
        """Trong mục mở đầu bằng tiêu đề có chữ `tieu_de` (tới trước tiêu đề kế tiếp cùng cấp hoặc cấp cao hơn)
        có ít nhất `so` phần tử `the` (tên hoặc bộ tên)."""
        ten = (the,) if isinstance(the, str) else tuple(the)
        tat_ca = self.trang.tim()
        dau = [i for i, n in enumerate(tat_ca) if n.ten in TIEU_DE and khop(n.chu()) == khop(tieu_de)]
        if not dau:
            return self._ghi(False, ten_muc, [f"Chưa có tiêu đề \"{tieu_de}\" ({self._vi_tri_chu(tieu_de)})."])
        cap = int(tat_ca[dau[0]].ten[1])
        dem = 0
        for n in tat_ca[dau[0] + 1:]:
            if n.ten in TIEU_DE and int(n.ten[1]) <= cap:
                break
            if n.ten in ten:
                dem += 1
        goi = ", ".join(f"<{t}>" for t in ten)
        return self._ghi(dem >= so, ten_muc,
                         [f"Trong mục \"{tieu_de}\" (tiêu đề ở dòng {tat_ca[dau[0]].dong}) đang có {dem} phần tử {goi}, cần ít nhất {so}: "
                          f"nội dung của mục phải viết sau tiêu đề của mục và trước tiêu đề kế tiếp."])

    def thu_tu_noi_dung(self, cac_chu, ten_muc):
        """Các cụm chữ `cac_chu` xuất hiện trong phần thân trang theo đúng thứ tự đã cho."""
        body = self.trang.tim("body")
        toan_bo = khop(body[0].chu()) if body else ""
        vi_tri, loi = [], []
        for c in cac_chu:
            i = toan_bo.find(khop(c))
            if i < 0:
                loi.append(f"Chưa thấy \"{c}\" trong phần thân trang.")
            vi_tri.append(i)
        if not loi:
            for truoc, sau, a, b in zip(vi_tri, vi_tri[1:], cac_chu, cac_chu[1:]):
                if sau < truoc:
                    loi.append(f"\"{b}\" đang đứng trước \"{a}\"; theo đề nó đứng sau.")
        return self._ghi(not loi, ten_muc, loi)

    def moi_bang(self):
        """Quy tắc chung cho mọi bảng trong trang: mọi hàng chiếm cùng số cột (tính cả ô gộp); ô trong đầu bảng là th."""
        ds = [t for t in self.trang.tim("table") if not t.to_tien("table")]
        if not ds:
            return None
        loi = []
        for tb in ds:
            b = Bang(tb)
            so_cot = b.so_cot()
            if not b.so_cot_tung_hang():
                loi.append(f"Bảng ở dòng {tb.dong} chưa có hàng nào.")
            for p, stt, so, dong in b.so_cot_tung_hang():
                if so != so_cot:
                    loi.append(f"Bảng ở dòng {tb.dong}: hàng {stt} của {Bang.TEN_PHAN[p]} (dòng {dong}) chiếm {so} cột, hàng rộng nhất chiếm {so_cot} cột.")
            for tr in b.hang["dau"]:
                for o in tr.phan_tu_con():
                    if o.ten == "td":
                        loi.append(f"Bảng ở dòng {tb.dong}: {o.ten_goi()} nằm trong đầu bảng; ô gọi tên cột cần là ô tiêu đề (th).")
        return self._ghi(not loi, "Bảng nào cũng có số cột nhất quán, ô trong đầu bảng là th", loi)

    # ---------- bổ sung ở Session 04: biểu mẫu (không đổi hành vi các hàm phía trên) ----------
    def khong_dung_s03(self, cho_phep=()):
        """Thứ bị cấm ở Session 04: gọi khong_dung() với các thẻ biểu mẫu, thẻ ngữ nghĩa, div đã được học,
        rồi thêm một mục: không thẻ, kiểu ô, thuộc tính chưa học; không ARIA (role, aria-*)."""
        self.khong_dung(cho_phep=THE_DA_HOC_S03 | set(cho_phep))
        loi = []
        for n in self.trang.tim():
            if n.ten in THE_CHUA_HOC_S03 and n.ten not in cho_phep:
                loi.append(f"{n.ten_goi()} chưa học ở buổi này.")
            if n.ten == "input":
                kieu = n.tt.get("type")
                if kieu is None:
                    loi.append(f"{n.ten_goi()} chưa ghi type; quy ước của môn là luôn ghi kiểu ô.")
                elif kieu.strip().lower() not in KIEU_O_DA_HOC:
                    loi.append(f"{n.ten_goi()}: kiểu ô type=\"{kieu}\" chưa học (đã học: {', '.join(KIEU_O_DA_HOC)}).")
            if n.ten == "button" and n.tt.get("type", "").strip().lower() not in ("submit", "reset"):
                loi.append(f"{n.ten_goi()} cần ghi rõ type=\"submit\" hoặc type=\"reset\".")
            for k in n.tt:
                if k == "role" or k.startswith("aria-"):
                    loi.append(f"Thuộc tính {k} ở {n.ten_goi()}: buổi này không dùng ARIA; vai trò của vùng đến từ thẻ ngữ nghĩa.")
                elif k in THUOC_TINH_CHUA_HOC_S03 and k not in cho_phep:
                    loi.append(f"Thuộc tính {k} ở {n.ten_goi()} chưa học ở buổi này.")
                elif (n.ten in THUOC_TINH_DA_HOC_S03 and k not in THUOC_TINH_DA_HOC_S03[n.ten]
                      and k not in THUOC_TINH_CHUNG_S03 and k != "style" and not k.startswith("on")
                      and k not in THUOC_TINH_LOI_THOI and k not in ("width", "height") and k not in cho_phep):
                    loi.append(f"Thuộc tính {k} ở {n.ten_goi()} chưa học cho thẻ <{n.ten}>.")
        self._ghi(not loi, "Chỉ dùng kiểu ô, thuộc tính đã học; không dùng ARIA", loi)
        return self.khong_tu_dong()

    def khong_tu_dong(self):
        """Thẻ không rỗng (textarea, select, label...) không viết kiểu tự đóng "<textarea ... />":
        trình duyệt bỏ qua dấu "/" và coi mọi thứ phía sau là nội dung của thẻ đó."""
        loi = []
        for m in re.finditer(r"<([a-zA-Z][a-zA-Z0-9]*)\b[^<>]*/\s*>", self.trang.nguon):
            ten = m.group(1).lower()
            if ten not in THE_RONG:
                dong = self.trang.nguon.count("\n", 0, m.start()) + 1
                loi.append(f"<{ten}> ở dòng {dong} viết kiểu tự đóng \"/>\"; thẻ này cần thẻ đóng </{ten}>.")
        return self._ghi(not loi, "Thẻ không rỗng không viết kiểu tự đóng", loi)

    def _cac_bieu_mau(self):
        return [f for f in self.trang.tim("form")]

    def bieu_mau(self, ten_muc, action=None, method=None, vi_tri=0):
        """Biểu mẫu thứ `vi_tri` (đếm từ 0, theo thứ tự trong tệp) có địa chỉ nhận `action` và phương thức `method`."""
        ds = self._cac_bieu_mau()
        if len(ds) <= vi_tri:
            return self._ghi(False, ten_muc, [f"Chưa thấy biểu mẫu thứ {vi_tri + 1} (<form>) trong trang; trang đang có {len(ds)} biểu mẫu."])
        f, loi = ds[vi_tri], []
        dich = f.tt.get("action")
        if dich is None or not dich.strip():
            loi.append(f"{f.ten_goi()} chưa có địa chỉ nhận (action).")
        elif action is not None and dich.strip() != action:
            loi.append(f"action ở dòng {f.dong} đang là \"{dich}\", đề yêu cầu \"{action}\".")
        pt = f.tt.get("method")
        if pt is None:
            loi.append(f"{f.ten_goi()} chưa ghi method; không ghi thì trình duyệt mặc định gửi bằng get. Hãy ghi rõ.")
        elif pt.strip().lower() not in ("get", "post"):
            loi.append(f"method ở dòng {f.dong} đang là \"{pt}\"; chỉ có get hoặc post.")
        elif method is not None and pt.strip().lower() != method:
            ly_do = ("dữ liệu cá nhân không được nằm trên địa chỉ và lịch sử" if method == "post"
                     else "địa chỉ kết quả cần lưu và gửi lại được")
            loi.append(f"method ở dòng {f.dong} đang là \"{pt}\", cần \"{method}\": {ly_do}.")
        return self._ghi(not loi, ten_muc, loi)

    def o_trong_bieu_mau(self):
        """Mọi ô nhập và nút nằm trong một biểu mẫu; không lồng biểu mẫu; option chỉ nằm trong select; nhãn không lồng nhãn."""
        loi = []
        for n in self.trang.tim(*(O_NHAP + ("button",))):
            if not n.to_tien("form"):
                loi.append(f"{n.ten_goi()} nằm ngoài mọi <form>: bấm gửi thì ô này không được gửi.")
        for f in self.trang.tim("form"):
            if f.to_tien("form"):
                loi.append(f"{f.ten_goi()} nằm trong một biểu mẫu khác; không lồng biểu mẫu.")
        for n in self.trang.tim("option"):
            if not n.cha or n.cha.ten != "select":
                loi.append(f"{n.ten_goi()} không nằm trực tiếp trong <select>.")
        for s in self.trang.tim("select"):
            for c in s.phan_tu_con():
                if c.ten != "option":
                    loi.append(f"{c.ten_goi()} nằm trực tiếp trong <select>; danh sách thả xuống chỉ chứa option.")
        for n in self.trang.tim("label"):
            if n.to_tien("label"):
                loi.append(f"{n.ten_goi()} nằm trong một nhãn khác.")
            for o in n.tim(*O_NHAP):
                loi.append(f"{o.ten_goi()} nằm trong <label> ở dòng {n.dong}; theo cách của môn, nhãn đứng riêng và gắn với ô bằng for.")
        if not self.trang.tim("form") and not self.trang.tim(*O_NHAP):
            loi.append("Trang chưa có biểu mẫu nào.")
        return self._ghi(not loi, "Ô nhập và nút nằm trong biểu mẫu, đúng quan hệ cha con", loi)

    def _id_cua_trang(self):
        ids = {}
        for n in self.trang.tim():
            if "id" in n.tt:
                ids.setdefault(n.tt["id"].strip(), []).append(n)
        return ids

    def _nhan_cua(self, o):
        """Các nhãn có for trùng id của ô `o`."""
        i = o.tt.get("id", "").strip()
        return [l for l in self.trang.tim("label") if i and l.tt.get("for", "").strip() == i]

    def moi_o_co_nhan(self):
        """Mọi ô (input, select, textarea) có id riêng và đúng một nhãn có for trùng id; mọi nhãn trỏ tới một ô có thật.
        placeholder không thay được nhãn."""
        loi, ids = [], self._id_cua_trang()
        for i, ds in ids.items():
            if len(ds) > 1:
                loi.append(f"id=\"{i}\" dùng cho {len(ds)} phần tử (dòng " + ", ".join(str(n.dong) for n in ds) + "); id trong một trang không được trùng.")
        for o in self.trang.tim(*O_NHAP):
            if o.ten == "input" and o.tt.get("type", "text").lower() in ("submit", "reset", "button", "hidden"):
                continue
            nhan = self._nhan_cua(o)
            if not o.tt.get("id", "").strip():
                goi = " (chỉ có placeholder; chữ gợi ý biến mất khi gõ, không thay được nhãn)" if "placeholder" in o.tt else ""
                loi.append(f"{o.ten_goi()} chưa có id nên không nhãn nào gắn được{goi}.")
            elif not nhan:
                goi = "; placeholder không thay được nhãn" if "placeholder" in o.tt else ""
                loi.append(f"{o.ten_goi()} (id=\"{o.tt['id']}\") chưa có nhãn <label for=\"{o.tt['id']}\">{goi}.")
            elif len(nhan) > 1:
                loi.append(f"{o.ten_goi()} có {len(nhan)} nhãn cùng trỏ tới; mỗi ô một nhãn.")
            elif not nhan[0].chu():
                loi.append(f"Nhãn ở dòng {nhan[0].dong} không có chữ.")
        for l in self.trang.tim("label"):
            dich = l.tt.get("for")
            if dich is None or not dich.strip():
                loi.append(f"{l.ten_goi()} (\"{l.chu()[:30]}\") chưa có for.")
            elif not any(n.ten in O_NHAP for n in ids.get(dich.strip(), [])):
                goi = ""
                gan = [n for n in self.trang.tim(*O_NHAP) if n.tt.get("name", "") == dich.strip()]
                if gan:
                    goi = f"; ô ở dòng {gan[0].dong} có name=\"{dich}\" nhưng id là \"{gan[0].tt.get('id', '')}\": for trỏ tới id, không trỏ tới name"
                loi.append(f"Nhãn \"{l.chu()[:30]}\" ở dòng {l.dong} có for=\"{dich}\", không ô nào có id=\"{dich}\"{goi}.")
        return self._ghi(not loi, "Ô nào cũng có nhãn, for của nhãn trùng id của ô", loi)

    def moi_o_co_name(self):
        """Mọi ô trong biểu mẫu có tên trường (name); thiếu name thì ô không được gửi."""
        loi = []
        for o in self.trang.tim(*O_NHAP):
            if not o.tt.get("name", "").strip():
                loi.append(f"{o.ten_goi()}" + (f" (id=\"{o.tt['id']}\")" if o.tt.get("id") else "") + " chưa có name: bấm gửi thì ô này không được gửi.")
        if not self.trang.tim(*O_NHAP):
            loi.append("Trang chưa có ô nhập nào.")
        return self._ghi(not loi, "Ô nào cũng có tên trường (name)", loi)

    def quy_uoc_id_name(self):
        """Quy ước của môn: id viết thường, không dấu, nối bằng gạch ngang; name viết thường, không dấu, nối bằng gạch dưới."""
        loi = []
        for n in self.trang.tim():
            i = n.tt.get("id")
            if i is not None and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", i):
                loi.append(f"id=\"{i}\" ở dòng {n.dong}: viết thường, không dấu, nối bằng gạch ngang (ví dụ so-dien-thoai).")
            if n.ten in O_NHAP:
                t = n.tt.get("name")
                if t and not re.fullmatch(r"[a-z0-9]+(_[a-z0-9]+)*", t):
                    loi.append(f"name=\"{t}\" ở dòng {n.dong}: viết thường, không dấu, nối bằng gạch dưới (ví dụ so_dien_thoai).")
        return self._ghi(not loi, "id nối bằng gạch ngang, name nối bằng gạch dưới", loi)

    def _tim_o(self, name):
        return [o for o in self.trang.tim(*O_NHAP) if o.tt.get("name", "").strip() == name]

    def o_nhap(self, name, ten_muc, kieu=None, nhan=None, bat_buoc=None, pattern=None, min=None, max=None,
               maxlength=None, gia_tri=None, co_goi_y=None, khop_mau=None):
        """Ô có name=`name`. kieu: 'text', 'email'... hoặc 'select', 'textarea'. nhan: chữ của nhãn gắn với ô.
        bat_buoc: True/False (có hay không có required). pattern, min, max, maxlength, gia_tri (value): chuỗi đúng như đề.
        co_goi_y: True thì cần placeholder (vẫn phải có nhãn).
        khop_mau=([giá trị phải khớp], [giá trị phải bị từ chối]): kiểm pattern theo nghĩa thay vì so chuỗi
        (pattern của HTML luôn so cả giá trị, như re.fullmatch)."""
        ds = self._tim_o(name)
        if not ds:
            goi = ""
            if nhan:
                l = [x for x in self.trang.tim("label") if khop(nhan) in khop(x.chu())]
                if l:
                    o = self._id_cua_trang().get(l[0].tt.get("for", "").strip(), [])
                    o = [x for x in o if x.ten in O_NHAP]
                    goi = (f" Ô gắn với nhãn \"{nhan}\" (dòng {o[0].dong}) đang có name=\"{o[0].tt.get('name', '')}\"." if o
                           else f" Có nhãn \"{nhan}\" ở dòng {l[0].dong} nhưng chưa gắn được với ô nào.")
            return self._ghi(False, ten_muc, [f"Chưa có ô nào có name=\"{name}\".{goi}"])
        o, loi = ds[0], []
        if kieu in ("select", "textarea"):
            if o.ten != kieu:
                loi.append(f"{o.ten_goi()}: dữ liệu này cần <{kieu}>.")
        elif kieu is not None:
            thuc = o.tt.get("type", "text").strip().lower() if o.ten == "input" else o.ten
            if thuc != kieu:
                loi.append(f"{o.ten_goi()} đang là kiểu \"{thuc}\", đề cần kiểu \"{kieu}\".")
        if nhan is not None:
            l = self._nhan_cua(o)
            if not l:
                loi.append(f"{o.ten_goi()} chưa có nhãn gắn bằng for trùng id" + (f" (id đang là \"{o.tt.get('id')}\")." if o.tt.get("id") else " (ô chưa có id)."))
            elif khop(nhan) not in khop(l[0].chu()):
                loi.append(f"Nhãn của ô đang là \"{l[0].chu()}\", đề cần \"{nhan}\".")
        if bat_buoc is True and "required" not in o.tt:
            loi.append(f"{o.ten_goi()} chưa có required: để trống vẫn gửi được.")
        if bat_buoc is False and "required" in o.tt:
            loi.append(f"{o.ten_goi()} có required, nhưng theo đề ô này được để trống.")
        for ten_tt, mong in (("pattern", pattern), ("min", min), ("max", max), ("maxlength", maxlength), ("value", gia_tri)):
            if mong is None:
                continue
            thuc = o.tt.get(ten_tt)
            if thuc is None:
                loi.append(f"{o.ten_goi()} chưa có {ten_tt}=\"{mong}\".")
            elif thuc.strip() != str(mong):
                loi.append(f"{o.ten_goi()}: {ten_tt} đang là \"{thuc}\", đề cần \"{mong}\".")
        if khop_mau is not None:
            mau = o.tt.get("pattern")
            if mau is None:
                loi.append(f"{o.ten_goi()} chưa có pattern: giá trị sai dạng vẫn được gửi.")
            else:
                try:
                    bt = re.compile(mau)
                    for g in khop_mau[0]:
                        if not bt.fullmatch(g):
                            loi.append(f"pattern=\"{mau}\" ở dòng {o.dong} từ chối \"{g}\", nhưng theo đề giá trị này hợp lệ.")
                    for g in khop_mau[1]:
                        if bt.fullmatch(g):
                            loi.append(f"pattern=\"{mau}\" ở dòng {o.dong} vẫn nhận \"{g}\", nhưng theo đề giá trị này sai.")
                except re.error:
                    loi.append(f"pattern=\"{mau}\" ở dòng {o.dong} viết sai cú pháp mẫu.")
        if co_goi_y and not o.tt.get("placeholder", "").strip():
            loi.append(f"{o.ten_goi()} chưa có chữ gợi ý (placeholder) như đề yêu cầu.")
        return self._ghi(not loi, ten_muc, loi)

    def nhom_chon(self, name, ten_muc, kieu="radio", cac_gia_tri=None, cac_nhan=None, bat_buoc=None):
        """Nhóm nút chọn một (radio) hoặc ô đánh dấu (checkbox): các nút có value trong `cac_gia_tri` cùng name=`name`,
        mỗi nút có nhãn (chữ trong `cac_nhan` nếu có); bat_buoc=True với radio: ít nhất một nút có required."""
        loi = []
        nut = [o for o in self.trang.tim("input") if o.tt.get("type", "").strip().lower() == kieu]
        if not nut:
            return self._ghi(False, ten_muc, [f"Chưa có ô <input type=\"{kieu}\"> nào."])
        gia_tri = list(cac_gia_tri or [o.tt.get("value", "") for o in nut if o.tt.get("name") == name])
        thanh_vien = []
        for i, g in enumerate(gia_tri):
            co = [o for o in nut if o.tt.get("value", "").strip() == g]
            if not co and cac_nhan:
                co = [o for o in nut if any(khop(cac_nhan[i]) in khop(l.chu()) for l in self._nhan_cua(o))]
                if co:
                    loi.append(f"{co[0].ten_goi()} (nhãn \"{cac_nhan[i]}\") đang có value=\"{co[0].tt.get('value', '')}\", đề cần value=\"{g}\".")
            if not co:
                loi.append(f"Chưa có nút <input type=\"{kieu}\"> nào có value=\"{g}\".")
                continue
            thanh_vien.append(co[0])
        for o in thanh_vien:
            if o.tt.get("name", "").strip() != name:
                loi.append(f"{o.ten_goi()} (value=\"{o.tt.get('value', '')}\") đang có name=\"{o.tt.get('name', '')}\", cần name=\"{name}\""
                           + (": khác name là thành nhóm riêng, chọn được cả hai nút." if kieu == "radio" else "."))
        if cac_nhan:
            for o, chu in zip(thanh_vien, cac_nhan):
                l = self._nhan_cua(o)
                if not l:
                    loi.append(f"{o.ten_goi()} chưa có nhãn gắn bằng for trùng id.")
                elif khop(chu) not in khop(l[0].chu()):
                    loi.append(f"Nhãn của {o.ten_goi()} đang là \"{l[0].chu()}\", đề cần \"{chu}\".")
        if bat_buoc is True and kieu == "radio" and thanh_vien and not any("required" in o.tt for o in thanh_vien):
            loi.append(f"Nhóm name=\"{name}\" chưa có required ở nút nào: không chọn vẫn gửi được.")
        return self._ghi(not loi, ten_muc, loi)

    def danh_sach_chon(self, name, ten_muc, cac_lua_chon, nhan=None):
        """Danh sách thả xuống <select name=`name`> có đúng các lựa chọn [(value, chữ hiện), ...] theo thứ tự."""
        ds = [s for s in self.trang.tim("select") if s.tt.get("name", "").strip() == name]
        if not ds:
            co = [o for o in self._tim_o(name)]
            goi = f" Ô name=\"{name}\" đang là {co[0].ten_goi()}; khách phải chọn trong danh sách cho sẵn." if co else ""
            return self._ghi(False, ten_muc, [f"Chưa có <select name=\"{name}\">.{goi}"])
        s, loi = ds[0], []
        op = [c for c in s.phan_tu_con() if c.ten == "option"]
        thuc = [(o.tt.get("value"), o.chu()) for o in op]
        for o in op:
            if o.tt.get("value") is None:
                loi.append(f"{o.ten_goi()} (\"{o.chu()}\") chưa có value: giá trị gửi đi sẽ là chữ hiện ra.")
        if len(op) != len(cac_lua_chon):
            loi.append(f"Danh sách ở dòng {s.dong} có {len(op)} lựa chọn, đề có {len(cac_lua_chon)}.")
        else:
            for (gt, chu), (tgt, tchu) in zip(cac_lua_chon, thuc):
                if tgt is not None and (tgt != gt or khop(tchu) != khop(chu)):
                    loi.append(f"Lựa chọn \"{tchu}\" (value=\"{tgt}\") chưa khớp đề: cần \"{chu}\" (value=\"{gt}\"), đúng thứ tự.")
        if nhan is not None:
            l = self._nhan_cua(s)
            if not l:
                loi.append(f"{s.ten_goi()} chưa có nhãn gắn bằng for trùng id.")
            elif khop(nhan) not in khop(l[0].chu()):
                loi.append(f"Nhãn của danh sách đang là \"{l[0].chu()}\", đề cần \"{nhan}\".")
        return self._ghi(not loi, ten_muc, loi)

    def nut(self, kieu, chu, ten_muc):
        """Có <button type=`kieu`> chữ `chu` nằm trong biểu mẫu."""
        ds = [b for b in self.trang.tim("button") if khop(chu) in khop(b.chu())]
        if not ds:
            return self._ghi(False, ten_muc, [f"Chưa có nút <button> chữ \"{chu}\" ({self._vi_tri_chu(chu)})."])
        b, loi = ds[0], []
        if b.tt.get("type", "").strip().lower() != kieu:
            loi.append(f"{b.ten_goi()} cần type=\"{kieu}\"" + (f", đang là \"{b.tt.get('type')}\"." if "type" in b.tt else "."))
        if not b.to_tien("form"):
            loi.append(f"{b.ten_goi()} nằm ngoài <form>.")
        return self._ghi(not loi, ten_muc, loi)

    # ---------- bổ sung ở Session 04: thẻ ngữ nghĩa ----------
    @staticmethod
    def vung_tinh(n):
        """Vai trò vùng (landmark) mà Chrome gán cho phần tử `n`, ước lượng từ cây như đã viết; None nếu không là vùng.
        header/footer chỉ là vùng khi không nằm trong article, aside, main, nav, section; aside khi không nằm trong
        article, aside, nav, section. Đã đối chiếu với cây trợ năng thật của Chrome trên các tệp của ngân hàng bài tập."""
        if n.ten == "nav":
            return "navigation"
        if n.ten == "main":
            return "main"
        if n.ten in ("header", "footer") and not n.to_tien(*TO_TIEN_CAT_VUNG):
            return "banner" if n.ten == "header" else "contentinfo"
        if n.ten == "aside" and not n.to_tien("article", "aside", "nav", "section"):
            return "complementary"
        return None

    def so_vung(self, ten_muc, dung=None, it_nhat=None, phai_co=()):
        """Số vùng (landmark) ước lượng như Chrome: đúng `dung` hoặc ít nhất `it_nhat`; `phai_co`: các vai trò phải có."""
        vt = [(n, self.vung_tinh(n)) for n in self.trang.tim()]
        vt = [(n, v) for n, v in vt if v]
        loi = []
        co = ", ".join(f"{v} ({n.ten_goi()})" for n, v in vt) or "không có vùng nào"
        if dung is not None and len(vt) != dung:
            loi.append(f"Trang có {len(vt)} vùng, đề cần {dung}. Đang có: {co}.")
        if it_nhat is not None and len(vt) < it_nhat:
            loi.append(f"Trang có {len(vt)} vùng, cần ít nhất {it_nhat}. Đang có: {co}.")
        for v in phai_co:
            if v not in [x for _, x in vt]:
                loi.append(f"Chưa có vùng {v}. Đang có: {co}.")
        return self._ghi(not loi, ten_muc, loi)

    def mot_main(self):
        """Đúng một <main>; main không nằm trong header, footer, nav, aside, article, section."""
        ds, loi = self.trang.tim("main"), []
        if len(ds) != 1:
            loi.append(f"Trang cần đúng một <main> (nội dung chính), đang có {len(ds)}" + (": " + ", ".join(n.ten_goi() for n in ds) if ds else "") + ".")
        for n in ds:
            t = n.to_tien("header", "footer", "nav", "aside", "article", "section")
            if t:
                loi.append(f"{n.ten_goi()} nằm trong {t.ten_goi()}; nội dung chính không nằm trong vùng khác.")
        return self._ghi(not loi, "Đúng một main (nội dung chính)", loi)

    def vung(self, the, ten_muc, so_luong=1, truc_tiep_body=True, chua=()):
        """Có `so_luong` phần tử `the`; truc_tiep_body: là con trực tiếp của body; chua: các thẻ phải có bên trong."""
        ds = self.trang.tim(the)
        loi = []
        if len(ds) != so_luong:
            goi = ""
            if not ds:
                goi = self._goi_y_div(the)
            loi.append(f"Trang cần {so_luong} <{the}>, đang có {len(ds)}.{goi}")
        for n in ds:
            if truc_tiep_body and (not n.cha or n.cha.ten != "body"):
                loi.append(f"{n.ten_goi()} đang nằm trong <{n.cha.ten if n.cha else '?'}>, cần là con trực tiếp của body.")
            for c in chua:
                if not n.tim(c):
                    loi.append(f"{n.ten_goi()} chưa chứa <{c}>.")
        return self._ghi(not loi, ten_muc, loi)

    def _goi_y_div(self, the):
        for n in self.trang.tim("div", "span", "p"):
            ten = " ".join([n.tt.get("class", ""), n.tt.get("id", "")]).lower()
            if any(t == the for tu, t in TU_VUNG if re.search(rf"(^|[\s_-]){tu}([\s_-]|$)", ten)):
                return f" Vùng này đang viết bằng {n.ten_goi()} (class/id \"{ten.strip()}\")."
        return ""

    def thu_tu_vung(self, cac_the, ten_muc):
        """Các thẻ `cac_the` là con trực tiếp của body và xuất hiện theo đúng thứ tự đã cho (bỏ qua thẻ khác như hr)."""
        body = self.trang.tim("body")
        con = [c.ten for c in body[0].phan_tu_con()] if body else []
        thuc = [t for t in con if t in cac_the]
        loi = [] if thuc == list(cac_the) else [f"Các vùng ngay trong body đang theo thứ tự: {', '.join(thuc) or 'không có'}; cần: {', '.join(cac_the)}."]
        return self._ghi(not loi, ten_muc, loi)

    def nav_co_lien_ket(self, ten_muc, so_it_nhat=2, cac_lien_ket=()):
        """Có <nav> chứa ít nhất `so_it_nhat` liên kết; cac_lien_ket: [(chữ bấm, href), ...] phải nằm trong nav."""
        ds, loi = self.trang.tim("nav"), []
        if not ds:
            return self._ghi(False, ten_muc, ["Chưa có <nav> (thanh điều hướng)." + self._goi_y_div("nav")])
        a = [x for n in ds for x in n.tim("a")]
        if len(a) < so_it_nhat:
            loi.append(f"Thanh điều hướng đang có {len(a)} liên kết, cần ít nhất {so_it_nhat}.")
        for chu, href in cac_lien_ket:
            co = [x for x in a if khop(chu) in khop(x.chu())]
            if not co:
                ngoai = [x for x in self.trang.tim("a") if khop(chu) in khop(x.chu())]
                loi.append(f"Liên kết \"{chu}\" " + (f"đang ở dòng {ngoai[0].dong}, ngoài <nav>." if ngoai else "chưa có."))
            elif co[0].tt.get("href", "").strip() != href:
                loi.append(f"Liên kết \"{chu}\" (dòng {co[0].dong}) đang trỏ tới \"{co[0].tt.get('href', '')}\", đề cần \"{href}\".")
        return self._ghi(not loi, ten_muc, loi)

    def lien_ket_trong_trang(self):
        """Mọi liên kết href="#..." trỏ tới một id có thật trong trang."""
        ids, loi = self._id_cua_trang(), []
        noi_bo = [a for a in self.trang.tim("a") if a.tt.get("href", "").strip().startswith("#")]
        for a in noi_bo:
            dich = a.tt["href"].strip()[1:]
            if not dich:
                loi.append(f"{a.ten_goi()} có href=\"#\": chưa trỏ tới đâu.")
            elif dich not in ids:
                loi.append(f"{a.ten_goi()} trỏ tới \"#{dich}\" nhưng trang không có phần tử id=\"{dich}\".")
        if not noi_bo:
            return None
        return self._ghi(not loi, "Liên kết trong trang (#...) trỏ tới id có thật", loi)

    def khong_div_thay_vung(self):
        """Không dùng div (hay span, p) có class, id mang tên vùng thay cho thẻ ngữ nghĩa có sẵn."""
        loi = []
        for n in self.trang.tim("div", "span"):
            ten = " ".join([n.tt.get("class", ""), n.tt.get("id", "")]).lower()
            for tu, the in TU_VUNG:
                if re.search(rf"(^|[\s_-]){tu}([\s_-]|$)", ten):
                    loi.append(f"{n.ten_goi()} có class/id \"{ten.strip()}\": vùng này có thẻ ngữ nghĩa riêng là <{the}>.")
                    break
        return self._ghi(not loi, "Không dùng div có tên vùng thay cho thẻ ngữ nghĩa", loi)

    def head_dung_cho(self):
        """head chỉ là phần đầu trang (con của html); trong body, phần đầu trang hiển thị là header."""
        loi = [f"{n.ten_goi()} nằm trong <{n.cha.ten}>: trong body, phần đầu trang hiển thị viết bằng <header>, không phải <head>."
               for n in self.trang.tim("head") if n.cha and n.cha.ten != "html"]
        return self._ghi(not loi, "head chỉ dùng cho phần đầu trang (không nhầm với header)", loi)

    def section_co_tieu_de(self):
        """Mỗi section, article có tiêu đề (h1 đến h6) của chính nó."""
        loi = []
        for n in self.trang.tim("section", "article"):
            rieng = [h for h in n.tim(*TIEU_DE) if h.to_tien("section", "article") is n]
            if not rieng:
                loi.append(f"{n.ten_goi()} chưa có tiêu đề: {('mục' if n.ten == 'section' else 'bài viết')} phải có tiêu đề; không có thì đó không phải một mục (dùng div hoặc bỏ thẻ).")
        if not self.trang.tim("section", "article"):
            return None
        return self._ghi(not loi, "section, article nào cũng có tiêu đề", loi)

    # ---------- bổ sung ở Session 05 (không đổi hành vi các hàm phía trên) ----------
    def o_thuoc_tinh(self, name, ten_muc, cac_thuoc_tinh):
        """Ô đầu tiên có name=`name` mang đúng các thuộc tính trong `cac_thuoc_tinh` = {tên: giá trị}.
        Giá trị là chuỗi: thuộc tính phải có đúng giá trị đó; True: chỉ cần có; None: không được có.
        Dùng cho thuộc tính mà o_nhap() không kiểm, ví dụ minlength (giới thiệu ở buổi thực hành Session 05)."""
        ds = self._tim_o(name)
        if not ds:
            return self._ghi(False, ten_muc, [f"Chưa có ô nào có name=\"{name}\"."])
        o, loi = ds[0], []
        for ten_tt, mong in cac_thuoc_tinh.items():
            thuc = o.tt.get(ten_tt)
            if mong is None:
                if thuc is not None:
                    loi.append(f"{o.ten_goi()} có {ten_tt}, nhưng theo đề ô này không cần thuộc tính đó.")
            elif mong is True:
                if thuc is None:
                    loi.append(f"{o.ten_goi()} chưa có thuộc tính {ten_tt}.")
            elif thuc is None:
                loi.append(f"{o.ten_goi()} chưa có {ten_tt}=\"{mong}\".")
            elif thuc.strip() != str(mong):
                loi.append(f"{o.ten_goi()}: {ten_tt} đang là \"{thuc}\", đề cần \"{mong}\".")
        return self._ghi(not loi, ten_muc, loi)

    # ---------- kết luận ----------
    def ket_luan(self, thoat=True):
        try:
            ten_tep = self.tep.relative_to(Path.cwd())
        except ValueError:
            ten_tep = self.tep
        print(f"Kiểm bài {self.ma_bai} - tệp: {ten_tep}")
        moc = getattr(self, "_moc_nhom", {})   # chỉ có khi bài gọi nhom(); không gọi thì đầu ra như bản Session 02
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
            print("Còn hai việc script không làm thay bạn:")
            print("  1. Gửi tệp tới trình kiểm W3C (https://validator.w3.org/nu/, chọn file upload): không lỗi, không cảnh báo.")
            print("  2. Mở trang bằng trình duyệt, F12, chế độ thiết bị 390 px: đọc được, ảnh hiện, không phải cuộn ngang.")
        if thoat:
            sys.exit(0 if tat_ca else 1)
        return tat_ca
