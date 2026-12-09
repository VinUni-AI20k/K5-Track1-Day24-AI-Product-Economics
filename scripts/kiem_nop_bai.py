"""Tự kiểm HÌNH THỨC bài Lab 24 trước khi nộp.

Cách chạy:  python3 scripts/kiem_nop_bai.py        (Windows: py scripts/kiem_nop_bai.py)

✗ = lỗi phải sửa · ! = dấu hiệu dễ mất điểm, đọc lại rồi tự quyết · ✓ = phần đó đã điền đủ.
✓ không có nghĩa là đúng hay đạt điểm: script không biết số của bạn có thật, có hợp lý không.
Script đọc giá trị Excel đã tính lúc bạn lưu file lần cuối; nó không tự tính lại công thức.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _chung import (FILE_EXCEL, GOC, NGAY, PY, bo_comment, dinh_dang, doc_md, khong_dau,  # noqa: E402
                    mo_excel, nfc, so_chu)

loi, canh_bao = [], []


def X(msg):
    loi.append(msg)
    print(f"  ✗ {msg}")


def W(msg):
    canh_bao.append(msg)
    print(f"  ! {msg}")


def OK(msg):
    print(f"  ✓ {msg}")


def quyet_dinh_trong(text):
    """Quyết định nhắc tới đầu tiên: Làm / Thử nghiệm nhỏ / Dừng, hoặc None.

    So khớp có dấu, vì bỏ dấu thì "dừng" lẫn với "dùng" và "làm" có mặt ở khắp nơi.
    """
    t = nfc(text).lower()
    vi_tri = []
    for ten, mau in (("Thử nghiệm nhỏ", r"thử nghiệm"), ("Dừng", r"(?<!\w)dừng(?!\w)"),
                     ("Làm", r"(?<!\w)làm(?!\w)")):
        m = re.search(mau, t)
        if m:
            vi_tri.append((m.start(), ten))
    return min(vi_tri)[1] if vi_tri else None


# ---------------------------------------------------------------- README
def kiem_readme():
    print("README · mục 1")
    text = doc_md(GOC / "README.md")
    muc = text.split("## 1. Thông tin người nộp", 1)
    if len(muc) < 2:
        X("README không còn mục '## 1. Thông tin người nộp'. Lấy lại từ repo lớp.")
        return
    nhan = ["Họ và tên", "Mã học viên", "Lớp", "Sản phẩm AI", "Nguồn số liệu"]
    thieu = []
    nguon = ""
    for n in nhan:
        m = re.search(rf"^\s*-\s*{re.escape(n)}\s*:(.*)$", muc[1], flags=re.M)
        gia = bo_comment(m.group(1)) if m else ""
        if not gia:
            thieu.append(n)
        if n == "Nguồn số liệu":
            nguon = gia
    if thieu:
        X("README mục 1 còn trống: " + ", ".join(thieu))
    else:
        OK("README mục 1 đã điền đủ 5 dòng")
    return nguon


# ---------------------------------------------------------------- Excel
def la_trong(b, ref):
    return b.chu(ref) == ""


def kiem_trang_thai(b, cac_o, ten):
    """Ô tự kiểm: 'Chưa điền' là lỗi, không bắt đầu bằng 'Đạt' là cảnh báo."""
    chua, xem = [], []
    for r in cac_o:
        v = b.chu(r)
        if v == "" or v.startswith("Chưa điền"):
            chua.append(r)
        elif not v.startswith("Đạt"):
            xem.append(f"{r} ({v[:40]})")
    if chua:
        X(f"{ten}: ô tự kiểm còn 'Chưa điền': {', '.join(chua)}")
    if xem:
        W(f"{ten}: ô tự kiểm chưa Đạt: {'; '.join(xem)}. Sửa nếu nhập sai; số đúng thì giữ và giải thích.")
    if not chua and not xem:
        OK(f"{ten}: mọi ô tự kiểm báo Đạt")


def kiem_nguon(b, hang, cot_gia, cot_nguon, ten, can_nguon=None):
    """Mỗi dòng phải có giá trị; dòng trong can_nguon (mặc định: mọi dòng) phải có nguồn / lý do."""
    trong, khong_nguon, nguon_yeu = [], [], []
    for r in hang:
        if la_trong(b, f"{cot_gia}{r}"):
            trong.append(f"{cot_gia}{r}")
        if can_nguon is not None and r not in can_nguon:
            continue
        n = b.chu(f"{cot_nguon}{r}")
        if not n:
            khong_nguon.append(f"{cot_nguon}{r}")
        elif so_chu(n) < 3 or khong_dau(n) in {"gia dinh", "uoc luong", "tu do", "tu tinh", "nganh", "de bai"}:
            nguon_yeu.append(f"{cot_nguon}{r}")
    if trong:
        X(f"{ten}: còn ô giá trị trống: {', '.join(trong)}")
    if khong_nguon:
        X(f"{ten}: thiếu nguồn / lý do: {', '.join(khong_nguon)}")
    if nguon_yeu:
        W(f"{ten}: nguồn chỉ có nhãn, chưa có lý do hay chỗ lấy số: {', '.join(nguon_yeu)}. "
          "Ví dụ: 'Giả định: … vì … · sẽ đo bằng …', hoặc 'Đề bài 2, trang 1'.")
    if not (trong or khong_nguon or nguon_yeu):
        OK(f"{ten}: đủ giá trị và nguồn / lý do")


def kiem_excel(nguon_readme):
    print("\nFile Excel · ngay-24/CS9_Workshop.xlsx")
    if not FILE_EXCEL.exists():
        cac = sorted(p.name for p in NGAY.glob("*.xlsx"))
        X("Không thấy ngay-24/CS9_Workshop.xlsx" + (f" (đang có: {', '.join(cac)}). Đổi tên đúng như trên." if cac else "."))
        return
    f = mo_excel()
    thieu = f.thieu_sheet()
    if thieu:
        X("File thiếu sheet: " + ", ".join(thieu) + ". Dùng đúng file của repo, không xoá hay đổi tên sheet.")
        return
    chua, tong = f.cong_thuc_chua_tinh()
    if tong and chua > tong * 0.5:
        X(f"{chua}/{tong} ô công thức chưa có giá trị tính sẵn. Mở file bằng Excel, Google Sheets hoặc "
          "LibreOffice, lưu lại dạng .xlsx rồi chạy lại.")
        return
    s0, sA, s1, s2, s3, s4, s5, s7 = (f[m] for m in "0A123457")

    # Ô công thức bị ghi đè: một số ô kết quả chính phải còn công thức.
    mat = [f"{b.ten}!{r}" for b, rs in ((s1, ["B21", "B24", "B26"]), (s2, ["D17", "F17", "B32"]),
                                         (s4, ["C9", "C11", "C12"]), (s5, ["C44", "D47", "B66", "C72"]),
                                         (s7, ["C5", "C10", "C12"])) for r in rs if b.cong_thuc(r) is None]
    if mat:
        X("Ô kết quả đã bị gõ đè, mất công thức: " + ", ".join(mat) + ". Lấy lại file gốc từ repo lớp "
          "và chép phần ô vàng của bạn sang.")

    # NV0
    tt = [s0.chu(f"B{r}") for r in range(5, 11)]
    sai = [f"B{r}" for r, v in zip(range(5, 11), tt) if khong_dau(v) not in {"co", "chua"}]
    if sai:
        X(f"Sheet 0_Đầu vào: {', '.join(sai)} phải là 'Có' hoặc 'Chưa'")
    else:
        co_khong_ghi_chu = [f"E{r}" for r, v in zip(range(5, 11), tt) if khong_dau(v) == "co" and la_trong(s0, f"E{r}")]
        if co_khong_ghi_chu:
            W(f"Sheet 0_Đầu vào: dòng 'Có' chưa ghi tên file hoặc link ở {', '.join(co_khong_ghi_chu)}. "
              "Không có nguồn thì không được điểm thưởng.")
        else:
            OK(f"Sheet 0_Đầu vào: 6 dòng Có/Chưa, {tt.count('Có')} đầu vào có sẵn")
        if khong_dau(tt[5]) == "chua" and not re.search(r"de( bai)? [123]", khong_dau(s0.chu("E10") + " " + nguon_readme)):
            W("Sheet 0_Đầu vào: dòng 10 'Chưa' (không có sản phẩm nhóm) mà chưa ghi đề đã chọn (Đề bài 1, 2 hoặc 3) "
              "ở E10 hoặc README.")

    # Phần A
    kiem_trang_thai(sA, ["G23", "G25", "G27", "G29", "G31", "G33", "G41", "G46", "G50", "G51", "G52", "G53",
                         "G62", "G64", "G67", "G68", "G70", "G71", "G72"], "Phần A · ba báo cáo")
    g_trong = [f"G{r}" for r in range(7, 18) if la_trong(sA, f"G{r}")]
    if g_trong:
        X(f"Phần A · Bài 1: chưa ghi 'Có/Không · vì sao' ở {', '.join(g_trong)}")
    cau = [f"câu {i} (C{r})" for i, r in ((1, 75), (2, 76), (3, 77)) if so_chu(sA.chu(f"C{r}")) < 5]
    if cau:
        X(f"Phần A: chưa trả lời {', '.join(cau)}")
    else:
        OK("Phần A: đã trả lời câu 1–3")

    # NV1
    kiem_nguon(s1, range(5, 19), "B", "D", "NV1 · sheet 1 dòng 5–18", can_nguon=range(6, 19))
    d9 = s1.chu("D9") + " " + s1.chu("D10")
    if s1.chu("D9") and not re.search(r"\d{1,2}/\d{1,2}|\d{4}|de( bai)? [123]", khong_dau(d9)):
        W("NV1: nguồn giá token (D9) chưa có ngày tra giá. Ghi tên mô hình và ngày, ví dụ '… · tra 04/10/2026'.")
    b24 = s1.so("B24")
    if b24 is not None and b24 > 0:
        b25 = s1.so("B25") or 0
        if b25 < 0.3:
            W(f"NV1: phần chìm chỉ {dinh_dang(b25, '%')} tiền gọi AI (dưới 30%). Rà lại khoản bị quên, "
              "hoặc giải thích vì sao đủ ở sheet 7.")

    # NV2
    kiem_nguon(s2, range(5, 13), "B", "D", "NV2 · sheet 2 dòng 5–12", can_nguon=[5, 8, 9, 10, 11, 12])
    o_khach = [r for r in ("B15", "C15", "B16", "C16") if la_trong(s2, r)]
    if o_khach:
        X(f"NV2: chưa điền tỷ trọng hoặc số việc của nhóm khách: {', '.join(o_khach)}")
    if la_trong(s2, "I15") or la_trong(s2, "I16"):
        W("NV2: chưa ghi nguồn tỷ trọng và mức dùng của hai nhóm khách (I15, I16)")
    if la_trong(s2, "B26") or la_trong(s2, "D26"):
        X("NV2: chưa điền lương người được thay (B26) hoặc nguồn (D26)")
    kiem_trang_thai(s2, ["B18", "B19"], "NV2 · tỷ trọng và giá sàn")

    # NV3
    kiem_nguon(s3, range(7, 14), "C", "F", "NV3 · sheet 3 cơ sở dòng 7–13")
    kiem_trang_thai(s3, ["B21", "B22"], "NV3 · kịch bản xấu đủ sốc")
    if s4.chu("C13").startswith("Chưa điền"):
        X("NV3: sheet 4 báo 'Chưa điền trang 2–3'")
    if s5.chu("B66") == "Chưa đủ số liệu":
        X("NV3: bảng độ nhạy chưa ra biến nguy hiểm nhất (sheet 5, B66)")

    # NV4
    print("\nNV4 · Ghi chú quyết định (sheet 7)")
    cau7 = {1: "A15", 2: "A18", 3: "A21", 4: "A24", 5: "A27"}
    text7 = {i: s7.chu(r) for i, r in cau7.items()}
    trong7 = [f"câu {i} ({cau7[i]})" for i, t in text7.items() if so_chu(t) < 8]
    if trong7:
        X("Chưa viết hoặc quá ngắn: " + ", ".join(trong7))
    tong_chu = sum(so_chu(t) for t in text7.values())
    if not trong7:
        OK(f"Đủ 5 câu, khoảng {tong_chu} chữ")
    if tong_chu and (tong_chu < 120 or tong_chu > 450):
        W(f"5 câu đang khoảng {tong_chu} chữ; đề yêu cầu khoảng 200 chữ, mỗi câu 1–3 câu văn.")
    qd = quyet_dinh_trong(text7[1][:80])
    if text7[1] and not qd:
        X("Câu 1 chưa mở đầu bằng quyết định: Làm / Thử nghiệm nhỏ / Dừng")
    het_tien = s5.so("D47")
    if qd == "Thử nghiệm nhỏ" and not re.search(r"\d", text7[1]):
        W("Câu 1 chọn Thử nghiệm nhỏ nhưng chưa có quy mô và thời hạn bằng số")
    if het_tien is not None and het_tien < 12 and not re.search(r"cat|giam|hoan|thu hep", khong_dau(text7[1])):
        W(f"Kịch bản xấu hết tiền tháng {het_tien:.0f} (< 12) mà câu 1 chưa nói kế hoạch cắt giảm")
    t4 = nfc(text7[4]).lower()
    thieu4 = [k for k, m in (("NẾU", r"(?<!\w)nếu(?!\w)"), ("TRONG", r"(?<!\w)trong(?!\w)"),
                             ("THÌ", r"(?<!\w)thì(?!\w)"), ("KHÔNG THÌ", r"không thì"))
              if not re.search(m, t4)]
    if text7[4] and thieu4:
        X(f"Câu 4 (luật xử lý) thiếu phần: {', '.join(thieu4)}")
    if text7[4] and len(re.findall(r"\d", text7[4])) < 2:
        W("Câu 4: luật xử lý chưa có ngưỡng và thời gian bằng số")
    b66 = s5.chu("B66")
    if b66 and b66 != "Chưa đủ số liệu" and text7[3]:
        tu_khoa = [w for w in khong_dau(b66).split() if len(w) > 3][:2]
        if tu_khoa and not any(w in khong_dau(text7[3]) for w in tu_khoa):
            W(f"Câu 3 chưa nhắc biến nguy hiểm nhất mà file tính ra: '{b66}'. Nếu bạn chọn biến khác, nói vì sao.")
    muc_canh_bao = [s5.so(f"C{r}") for r in range(72, 78)]
    so_trong_cau5 = so_trong(text7[5])
    khop = sum(1 for m in muc_canh_bao if m is not None and any(gan_bang(m, x) for x in so_trong_cau5))
    if text7[5] and khop < 2:
        W(f"Câu 5: chỉ thấy {khop} mức cảnh báo khớp sheet 5 dòng 72–77 (cột C). Chép các mức tự tính, "
          "làm tròn cũng được.")
    return f


# ---------------------------------------------------------------- số trong văn bản
DON_VI = [("ty", 1e9), ("tỷ", 1e9), ("trieu", 1e6), ("triệu", 1e6), ("tr", 1e6), ("nghin", 1e3), ("nghìn", 1e3),
          ("ngan", 1e3), ("ngàn", 1e3), ("k", 1e3)]


def so_trong(text):
    """Các con số trong văn bản tiếng Việt, đã quy đơn vị (1,27 tỷ → 1,27e9; 73,7% → 0,737)."""
    kq = []
    for m in re.finditer(r"(-?\d[\d.,]*)\s*(%|tỷ|ty|triệu|trieu|tr|nghìn|nghin|ngàn|ngan|k)?(?![\w])", text or "",
                         flags=re.I):
        so, dv = m.group(1).rstrip(".,"), (m.group(2) or "").lower()
        if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", so):
            so = so.replace(".", "")
        elif "," in so:
            so = so.replace(".", "").replace(",", ".")
        try:
            x = float(so)
        except ValueError:
            continue
        if dv == "%":
            x /= 100
        else:
            x *= dict(DON_VI).get(dv, 1)
        kq.append(x)
    return kq


def gan_bang(goc, x, sai=0.03):
    if goc is None:
        return False
    if abs(goc) < 1e-9:
        return abs(x) < 1e-6
    return abs(x - goc) <= abs(goc) * sai or abs(x - goc) < 0.6 and abs(goc) >= 1


# ---------------------------------------------------------------- slide
def kiem_slide(f):
    print("\nNV5 · ngay-24/slide-trinh-bay.md")
    p = NGAY / "slide-trinh-bay.md"
    if not p.exists():
        X("Thiếu ngay-24/slide-trinh-bay.md")
        return
    text = doc_md(p)
    phan = re.split(r"^##\s+", text, flags=re.M)
    lay = {khong_dau(x.split("\n", 1)[0])[:7]: bo_comment(x.split("\n", 1)[1] if "\n" in x else "") for x in phan[1:]}
    s1, s2, s3 = lay.get("slide 1", ""), lay.get("slide 2", ""), lay.get("slide 3", "")
    for ten, nd in (("Slide 1", s1), ("Slide 3", s3)):
        if so_chu(re.sub(r"[-|*:]", " ", nd)) < 8:
            X(f"{ten} còn trống")
    cau_dau = re.split(r"(?<=[.!?])\s", s1.strip(), maxsplit=1)[0] if s1 else ""
    if s1 and not quyet_dinh_trong(cau_dau):
        X("Slide 1: câu đầu chưa có quyết định (Làm / Thử nghiệm nhỏ / Dừng)")
    elif s1 and not re.search(r"\d", cau_dau):
        W("Slide 1: câu đầu chưa có giá bán bằng số")
    elif s1:
        OK(f"Slide 1: câu đầu có quyết định ({quyet_dinh_trong(cau_dau)}) và con số")
    if f is not None:
        qd7 = quyet_dinh_trong(f["7"].chu("A15")[:80])
        qd_slide = quyet_dinh_trong(cau_dau)
        if qd7 and qd_slide and qd7 != qd_slide:
            X(f"Slide 1 nói '{qd_slide}' nhưng sheet 7 câu 1 nói '{qd7}'")
    # Slide 2: bảng con số, đối chiếu với file
    s4, s5, s1x = (f["4"], f["5"], f["1"]) if f is not None else (None, None, None)
    doi_chieu = {
        "chi phi moi viec": (lambda: s1x.so("B24")),
        "bien loi nhuan gop": (lambda: s4.so("C7")),
        "ltv": (lambda: s4.so("C11")),
        "hoan von cac": (lambda: s4.so("C12")),
        "npv": (lambda: s5.so("C44")),
        "npv xau": (lambda: s5.so("D44")),
        "thang het tien": (lambda: s5.so("D47")),
    }
    hang = [h for h in (r.strip() for r in s2.splitlines()) if h.startswith("|") and not set(h) <= set("|-: ")]
    hang = [[o.strip() for o in h.strip("|").split("|")] for h in hang[1:]]
    trong2 = [h[0] for h in hang if len(h) > 1 and not bo_comment(h[1])]
    if not hang:
        X("Slide 2: không thấy bảng con số")
    elif trong2:
        X("Slide 2: còn trống giá trị: " + ", ".join(trong2))
    elif f is not None:
        lech = []
        for h in hang:
            if len(h) < 2:
                continue
            ten = khong_dau(h[0])
            if ten.startswith("npv") and "xau" in ten:
                ten = "npv xau"
            for khoa, lay_so in sorted(doi_chieu.items(), key=lambda kv: -len(kv[0])):
                if ten.startswith(khoa):
                    goc = lay_so()
                    so = so_trong(h[1])
                    if goc is not None and so and not any(gan_bang(goc, x) for x in so):
                        lech.append(f"{h[0]} (file: {dinh_dang(goc, 'x')})")
                    break
        if lech:
            W("Slide 2: số không khớp file Excel: " + "; ".join(lech) + ". Kịch bản cơ sở, trừ dòng ghi 'xấu'.")
        else:
            OK("Slide 2: đủ con số, khớp file Excel")


# ---------------------------------------------------------------- AI log
def kiem_ai_log():
    print("\nAI log · ngay-24/AI_SUPPORT_LOG.md")
    p = NGAY / "AI_SUPPORT_LOG.md"
    if not p.exists():
        X("Thiếu ngay-24/AI_SUPPORT_LOG.md")
        return
    text = bo_comment(doc_md(p))
    if re.search(r"^\s*Không dùng AI trong bài này\.?\s*$", text, flags=re.M):
        OK("Khai không dùng AI")
        return
    hang = [h for h in text.splitlines() if h.strip().startswith("|") and not set(h.strip()) <= set("|-: ")][1:]
    du = [h for h in hang if sum(1 for o in h.strip().strip("|").split("|") if o.strip()) >= 4]
    if not du:
        X("AI log chưa có dòng nào đủ 4 cột, và cũng chưa ghi 'Không dùng AI trong bài này.'")
    else:
        OK(f"AI log có {len(du)} dòng đủ 4 cột")


def main():
    print("Kiểm bài Lab 24 · chỉ kiểm hình thức\n")
    nguon = kiem_readme() or ""
    f = kiem_excel(nguon)
    kiem_slide(f)
    kiem_ai_log()
    print()
    if loi:
        print(f"Chưa sẵn sàng nộp: {len(loi)} lỗi ✗, {len(canh_bao)} cảnh báo !")
        print(f"Sửa xong, lưu lại file Excel, rồi chạy lại: {PY} scripts/kiem_nop_bai.py")
        sys.exit(1)
    print(f"Sẵn sàng nộp ({len(canh_bao)} cảnh báo ! cần đọc lại). Commit, push, rồi nộp link repo trên LMS.")


if __name__ == "__main__":
    main()
