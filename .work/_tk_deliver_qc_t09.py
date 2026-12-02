# -*- coding: utf-8 -*-
"""Gom 29 nen doc 9:16 Tap 09 vao thu muc QC de nguoi kiem tra tu tay.

Sinh:
  02_SAN_XUAT/TIKTOK/Tap09/QC_NEN_9x16/tk09_<ten>.png      (29 anh thanh pham)
  02_SAN_XUAT/TIKTOK/Tap09/QC_NEN_9x16/Contact_sheet_29.png     (montage goc)
  02_SAN_XUAT/TIKTOK/Tap09/QC_NEN_9x16/Contact_sheet_29_sang.png (montage tang sang 2x)
  02_SAN_XUAT/TIKTOK/Tap09/QC_NEN_9x16/BANG_KIEM_TRA.md      (chi so + bang do, KHONG ket luan QC)

NOTE: nguoi dung la nguoi QC -> script KHONG ket luan "dat / khong dat" ve noi dung anh.
Chi do co hoc kich thuoc + vung chu de nguoi dung doi chieu nhanh.

usage: py -3 .work/_tk_deliver_qc_t09.py
"""
import collections
import os
import re
import shutil
import sys

import numpy as np
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _tk_src_t09 import NO_REFERENCE, PAIRS  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
DST = os.path.join(ROOT, "assets", "bg")
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
MD = os.path.join(TIK, "Tap09", "KE_HOACH_CLIP_TAP09.md")
OUT = os.path.join(TIK, "Tap09", "QC_NEN_9x16")
MONT = os.path.join(HERE, "qc_montage_t09")

HOOK, SUB = (270, 730), (996, 1254)
SX0, SX1 = 120, 780

BG_RE = re.compile(r"`(t9_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"^\|\s*`(TK\d\.\d+)#(\d+)`")
# Tap 09 dung tieu de dang "### 2.1 CLIP TK1 — ..." (khac Tap 08 la "### TK1")
CLIP_RE = re.compile(r"^#{2,3}.*?\b(TK[1-6])\b", re.M)


def md_map():
    """{clip: [(shot_id, t9_name)]} tu bang dien xuat cua KE_HOACH Tap 09."""
    txt = open(MD, encoding="utf-8").read()
    heads = [(m.start(), m.group(1)) for m in CLIP_RE.finditer(txt)]
    out = collections.OrderedDict()
    for i, (pos, clip) in enumerate(heads):
        if clip in out:
            continue
        end = heads[i + 1][0] if i + 1 < len(heads) else len(txt)
        rows = []
        for line in txt[pos:end].splitlines():
            m = SHOT_RE.match(line.strip())
            if not m:
                continue
            b = BG_RE.findall(line)
            if b:
                rows.append(("%s#%s" % (m.group(1), m.group(2)), b[0]))
        out[clip] = rows
    return out


def measure(p):
    with Image.open(p) as im:
        size = im.size
        g = np.asarray(im.convert("L"), dtype=np.float32)
    hook = float(g[HOOK[0]:HOOK[1], SX0:SX1].mean())
    sub = float(g[SUB[0]:SUB[1], SX0:SX1].mean())
    streak = 0.0
    for y0, y1 in (HOOK, SUB):
        reg = g[y0:y1, SX0:SX1]
        if reg.size:
            streak = max(streak, float((reg > 120).mean(axis=1).max()))
    return size, hook, sub, streak


def main():
    os.makedirs(OUT, exist_ok=True)
    clips = md_map()

    use = collections.defaultdict(list)
    per_clip = collections.defaultdict(collections.Counter)
    for clip, rows in clips.items():
        for sid, b in rows:
            use["tk09_" + b[3:]].append((clip, sid))
            per_clip[clip]["tk09_" + b[3:]] += 1

    n = 0
    for name, _ in PAIRS:
        src = os.path.join(DST, name + ".png")
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(OUT, name + ".png"))
            n += 1
    for src_name, dst_name in (("montage_tk09_all29.png", "Contact_sheet_29.png"),
                               ("montage_tk09_bright.png", "Contact_sheet_29_sang.png")):
        s = os.path.join(MONT, src_name)
        if os.path.exists(s):
            shutil.copy2(s, os.path.join(OUT, dst_name))

    L = []
    L.append("# BẢNG KIỂM TRA ẢNH NỀN DỌC 9:16 · TẬP 09 (TikTok)")
    L.append("")
    L.append("*Sinh ngày 02/12/2026 bằng **MiniMax** (mcode-tools → `connector__matrix__generate_image`), "
             "aspect_ratio 9:16, area 2K · hậu kỳ noir theo `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §4*")
    L.append("")
    L.append("- Thư mục ảnh: `02_SAN_XUAT/TIKTOK/Tap09/QC_NEN_9x16/` — **dùng chung cho cả 3 ngôn ngữ "
             "VI/EN/JA** (mỗi ngôn ngữ dùng đúng 29 nền này, không sinh bản riêng cho EN/JA).")
    L.append("- File gốc dùng lúc dựng: `assets/bg/tk09_<tên>.png` (giống hệt ảnh trong thư mục này).")
    L.append("- `Contact_sheet_29.png` = montage bản gốc · `Contact_sheet_29_sang.png` = montage **tăng sáng 2,0×** "
             "(dùng để soi chữ ẩn trong ảnh noir, A11 #191).")
    L.append("- Nguồn ảnh 16:9 gốc: `assets/bg/_raw/t9_*` (bộ nền chuẩn của Tập 09).")
    L.append("")
    L.append("> ⚠ **Phần QC nội dung do người dùng tự kiểm** (chữ/số/logo/nhãn giả, lộ mặt/lộ mắt, "
             "vùng chữ hook/phụ đề). Bảng dưới chỉ là **chỉ số đo máy** để đối chiếu nhanh, "
             "không phải kết luận đạt/không đạt.")
    L.append("")
    L.append("## Chỉ số đo máy (để đối chiếu)")
    L.append("")
    L.append("| Chỉ số | Ngưỡng tham chiếu |")
    L.append("|---|---|")
    L.append("| Kích thước | đúng 1080×1920 |")
    L.append("| Vùng chữ hook | mean ≤ 58 (x 120–780, y 270–730) |")
    L.append("| Vùng chữ phụ đề | mean ≤ 72 (x 120–780, y 996–1254) |")
    L.append("| Vết ngang | không dòng nào > 70 % pixel sáng > 120 |")
    L.append("")
    L.append("## 29 nền — chi tiết")
    L.append("")
    L.append("| # | Tên nền | Clip dùng | Số shot | Kích thước | hook | sub | streak | Cách sinh |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    order = []
    for clip in clips:
        for sid, b in clips[clip]:
            nm = "tk09_" + b[3:]
            if nm not in order:
                order.append(nm)
    missing = []
    for i, name in enumerate(order, 1):
        p = os.path.join(OUT, name + ".png")
        if not os.path.exists(p):
            L.append("| %d | `%s` | — | — | **THIẾU FILE** | | | | |" % (i, name))
            missing.append(name)
            continue
        size, hook, sub, streak = measure(p)
        cs = sorted({c for c, _ in use[name]})
        nshot = sum(per_clip[c][name] for c in cs)
        mode = "sinh thuần (không ảnh tham chiếu)" if name in NO_REFERENCE else "có ảnh tham chiếu 16:9"
        L.append("| %d | `%s` | %s | %d | %dx%d | %.1f | %.1f | %.2f | %s |"
                 % (i, name, ", ".join(cs), nshot, size[0], size[1], hook, sub, streak, mode))
    L.append("")
    L.append("## Cách dùng")
    L.append("")
    L.append("1. Mở `Contact_sheet_29.png` để xem toàn cảnh · mở `Contact_sheet_29_sang.png` để soi chữ ẩn.")
    L.append("2. Mở thẳng `tk09_<tên>.png` để kiểm 1:1.")
    L.append("3. Nền dùng cho **cả 3 ngôn ngữ** — không sinh bản riêng cho EN/JA.")
    L.append("")
    L.append("## Bối cảnh sinh ảnh")
    L.append("")
    L.append("- **Có ảnh tham chiếu (17 nền):** MiniMax dùng ảnh nền 16:9 chuẩn của Tập 09 làm ảnh tham chiếu "
             "(đã cắt viền trắng/letterbox) → giữ nguyên chủ đề, bảng màu và nét vẽ của tập.")
    L.append("- **Sinh thuần (12 nền):** ảnh nền 16:9 gốc có chữ AI sẵn → MiniMax sẽ copy chữ đó xuống nền 9:16 "
             "(vi phạm H26) nên bỏ ảnh tham chiếu, chỉ mô tả cảnh bằng prompt kèm mệnh đề "
             "`completely blank and unmarked with no writing at all` (theo QUY_TAC §6.1).")
    L.append("")
    L.append("| Nền sinh thuần |")
    L.append("|---|")
    for name in sorted(NO_REFERENCE):
        L.append("| `%s` |" % name)
    L.append("")

    open(os.path.join(OUT, "BANG_KIEM_TRA.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))

    print("da gom %d anh vao: %s" % (n, OUT))
    print("contact sheet + BANG_KIEM_TRA.md: OK")
    if missing:
        print("THIEU (%d): %s" % (len(missing), ", ".join(missing)))
    else:
        print("DU 29/29 nen 9:16 Tap 09")


if __name__ == "__main__":
    main()
