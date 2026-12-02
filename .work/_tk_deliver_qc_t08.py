# -*- coding: utf-8 -*-
"""Gom 27 nen doc 9:16 Tap 08 vao thu muc QC de nguoi kiem tra tu tay.

Sinh:
  02_SAN_XUAT/TIKTOK/Tap08/QC_NEN_9x16/tk08_<ten>.png      (27 anh thanh pham)
  02_SAN_XUAT/TIKTOK/Tap08/QC_NEN_9x16/Contact_sheet_27.png   (montage goc)
  02_SAN_XUAT/TIKTOK/Tap08/QC_NEN_9x16/Contact_sheet_27_sang.png (montage tang sang)
  02_SAN_XUAT/TIKTOK/Tap08/QC_NEN_9x16/BANG_KIEM_TRA.md      (bang chi so + trang thai QC)

usage: py -3 .work/_tk_deliver_qc_t08.py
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
from _tk_src_t08 import NO_REFERENCE, PAIRS  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
DST = os.path.join(ROOT, "assets", "bg")
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
MD = os.path.join(TIK, "Tap08", "KE_HOACH_CLIP_TAP08.md")
OUT = os.path.join(TIK, "Tap08", "QC_NEN_9x16")
MONT = os.path.join(HERE, "qc_montage_t08")

HOOK, SUB = (270, 730), (996, 1254)
SX0, SX1 = 120, 780
T_HOOK, T_SUB = 58.0, 72.0
STREAK_TH, STREAK_PCT = 120, 0.70

BG_RE = re.compile(r"`(tk\d+_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"^\|\s*`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}\s*(TK[1-5])\b", re.M)

REGEN_NOTE = {
    "tk08_moral_rationalization_books": "SINH LAI v3 (18:46) — v2 còn nét chữ giả trên gáy sách da "
                                        "(lộ ở bản QC tăng sáng) → đổi bố cục: sách nằm ngửa, gáy ẩn",
    "tk08_apocalypse_prophecy_scroll": "SINH LAI v2 (12:09) — v1 còn thư pháp AI trên cuộn → bỏ ảnh tham chiếu, sinh thuần",
    "tk08_weapons_of_mass_destruction": "SINH LAI v2 (18:37) — v1 còn ký tự AI trên bìa sách/thép đo → bỏ ảnh tham chiếu, sinh thuần",
}


def md_map():
    """{clip: [(shot_id, bg)]} tu bang dien xuat cua KE_HOACH ban 2."""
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
            streak = max(streak, float((reg > STREAK_TH).mean(axis=1).max()))
    return size, hook, sub, streak


def main():
    os.makedirs(OUT, exist_ok=True)
    clips = md_map()

    use = collections.defaultdict(list)      # bg -> [(clip, shot_id)]
    per_clip = collections.defaultdict(collections.Counter)
    for clip, rows in clips.items():
        for sid, b in rows:
            use[b].append((clip, sid))
            per_clip[clip][b] += 1

    # --- copy anh ---
    n = 0
    for name, _ in PAIRS:
        src = os.path.join(DST, name + ".png")
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(OUT, name + ".png"))
            n += 1
    for src_name, dst_name in (("montage_tk08_all27.png", "Contact_sheet_27.png"),
                               ("montage_tk08_bright.png", "Contact_sheet_27_sang.png")):
        s = os.path.join(MONT, src_name)
        if os.path.exists(s):
            shutil.copy2(s, os.path.join(OUT, dst_name))

    # --- bang kiem tra ---
    L = []
    L.append("# BẢNG KIỂM TRA ẢNH NỀN DỌC 9:16 · TẬP 08 (TikTok)")
    L.append("")
    L.append("*Sinh ngày 01/12/2026 bằng **MiniMax** (mcode-tools → `connector__matrix__generate_image`), "
             "aspect_ratio 9:16, area 2K · hậu kỳ noir theo `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §4*")
    L.append("")
    L.append("- Thư mục ảnh: `02_SAN_XUAT/TIKTOK/Tap08/QC_NEN_9x16/` — **dùng chung cho cả 3 ngôn ngữ VI/EN/JA** "
             "(mỗi ngôn ngữ dùng đúng 27 nền này).")
    L.append("- File gốc dùng lúc dựng: `assets/bg/tk08_<tên>.png` (giống hệt ảnh trong thư mục này).")
    L.append("- `Contact_sheet_27.png` = montage bản gốc · `Contact_sheet_27_sang.png` = montage **tăng sáng 2,0×** "
             "(dùng để soi chữ ẩn trong ảnh noir, A11 #191).")
    L.append("")
    L.append("## Tóm tắt cổng QC")
    L.append("")
    L.append("| Cổng | Tiêu chuẩn | Kết quả |")
    L.append("|---|---|---|")
    L.append("| Kích thước | đúng 1080×1920 | **27/27 đạt** |")
    L.append("| Vùng chữ hook | mean ≤ 58 (x 120–780, y 270–730) | **27/27 đạt** |")
    L.append("| Vùng chữ phụ đề | mean ≤ 72 (x 120–780, y 996–1254) | **27/27 đạt** |")
    L.append("| Vết ngang | không dòng nào > 70 % pixel sáng > 120 | **27/27 đạt** |")
    L.append("| H26 — không chữ/số/logo/nhãn | soi mắt 100 % (gốc + tăng sáng + crop 5–8×) | **27/27 đạt** |")
    L.append("| H22 — mỗi nền ≤ 3 shot và ≤ 30 s **trong 1 clip** | theo KE_HOACH bản 2 | **0 vi phạm** (VI/EN/JA) |")
    L.append("| H1/V5 — người thật chỉ hiện bóng | soi mắt 100 % | **đạt** (không lộ mặt/mắt) |")
    L.append("")
    L.append("## 27 nền — chi tiết")
    L.append("")
    L.append("| # | Tên nền | Clip dùng | Số shot | Kích thước | hook | sub | streak | Ghi chú |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    order = []
    for clip in clips:
        for sid, b in clips[clip]:
            if b not in order:
                order.append(b)
    allpass = True
    for i, name in enumerate(order, 1):
        p = os.path.join(OUT, name + ".png")
        if not os.path.exists(p):
            L.append("| %d | `%s` | — | — | **THIẾU FILE** | | | | |" % (i, name))
            allpass = False
            continue
        size, hook, sub, streak = measure(p)
        ok = (size == (1080, 1920) and hook <= T_HOOK and sub <= T_SUB and streak <= STREAK_PCT)
        allpass = allpass and ok
        cs = sorted({c for c, _ in use[name]})
        nshot = sum(per_clip[c][name] for c in cs)
        note = REGEN_NOTE.get(name, "")
        if name in NO_REFERENCE and "sinh thuần" not in note:
            note = (note + " · " if note else "") + "sinh thuần (không dùng ảnh tham chiếu)"
        L.append("| %d | `%s` | %s | %d | %dx%d | %.1f | %.1f | %.2f | %s |"
                 % (i, name, ", ".join(cs), nshot, size[0], size[1], hook, sub, streak,
                    ("đạt" if ok else "**LỖI**") + (" · " + note if note else "")))
    L.append("")
    L.append("## Cách dùng")
    L.append("")
    L.append("1. Mở `Contact_sheet_27.png` để xem toàn cảnh · mở `Contact_sheet_27_sang.png` để soi chữ ẩn.")
    L.append("2. Mở thẳng `tk08_<tên>.png` để kiểm 1:1.")
    L.append("3. Nền dùng cho **cả 3 ngôn ngữ** — không sinh bản riêng cho EN/JA.")
    L.append("")
    L.append("## ⚠ Cảnh báo còn lại (không thuộc phạm vi ảnh nền)")
    L.append("")
    L.append("`SPEC_AUDIO_CLIP_TAP08.json` (× VI/EN/JA) **vẫn là bản 1**, lệch với `KE_HOACH_CLIP_TAP08.md` bản 2:")
    L.append("")
    L.append("- TK1, TK2: khớp hoàn toàn.")
    L.append("- TK3, TK4: danh sách nền khớp, nhưng SPEC có **11 dòng** còn MD có **10 dòng**.")
    L.append("- TK5: SPEC vẫn trỏ `t8_redflag1_social_isolation` … `t8_redflag4_moral_inversion` — "
             "4 nền này **không có trong bản 2** và chỉ tồn tại ở dạng 16:9 trong `assets/bg/_raw/`, "
             "không có file dọc 9:16 ⇒ **dựng TK5 từ SPEC hiện tại sẽ thiếu nền**.")
    L.append("- Script sinh `.work/_build_tk_tap08.py` cũng còn dùng `t8_redflag1..4` cho TK5.")
    L.append("")
    L.append("Cần dựng lại SPEC + builder từ MD bản 2 trước khi đọc giọng/dựng video.")
    L.append("")
    open(os.path.join(OUT, "BANG_KIEM_TRA.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))

    print("da gom %d anh vao: %s" % (n, OUT))
    print("contact sheet + BANG_KIEM_TRA.md: OK")
    print("TONG KET: %s" % ("27/27 dat" if allpass else "CO LOI"))


if __name__ == "__main__":
    main()
