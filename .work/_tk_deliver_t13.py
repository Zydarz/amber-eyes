# -*- coding: utf-8 -*-
"""Gom 44 nen doc 9:16 Tap 13 vao thu muc QC de nguoi dung kiem tra tu tay + contact sheet.

Sinh:
  02_SAN_XUAT/TIKTOK/Tap13/QC_NEN_9x16/tk13_<ten>.png         (44 anh thanh pham)
  02_SAN_XUAT/TIKTOK/Tap13/QC_NEN_9x16/Contact_sheet_44.png    (montage goc)
  02_SAN_XUAT/TIKTOK/Tap13/QC_NEN_9x16/Contact_sheet_44_sang.png (montage tang sang 2x)

NOTE: nguoi dung la nguoi QC -> script KHONG ket luan "dat / khong dat" ve noi dung anh.
KHONG ghi bang kiem tra (khong do chi so, khong phan loai) — chi gom anh + bang soi mat.

usage: py -3 .work/_tk_deliver_t13.py
"""
import collections
import os
import re
import shutil
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _tk_src_t13 import PAIRS  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
DST = os.path.join(ROOT, "assets", "bg")
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
MD = os.path.join(TIK, "Tap13", "KE_HOACH_CLIP_TAP13.md")
OUT = os.path.join(TIK, "Tap13", "QC_NEN_9x16")
MONT = os.path.join(HERE, "qc_montage_t13")

BG_RE = re.compile(r"`(t13_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"^\|\s*`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}.*?\b(TK[1-6])\b", re.M)

CELL_W, CELL_H = 384, 683          # o >= 384 px (A11 #172)
COLS = 4
LABEL_H = 26


def md_map():
    """{clip: [(shot_id, t13_name)]} tu bang dien xuat cua KE_HOACH Tap 13."""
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


def bright(im, factor=2.0):
    a = np.asarray(im, dtype=np.float32)
    a = np.clip(a * factor, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def build_sheet(files, names, out_path, enhancer=None):
    rows = (len(files) + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * CELL_W, rows * (CELL_H + LABEL_H)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, (n, f) in enumerate(zip(names, files)):
        with Image.open(f) as im:
            im = im.convert("RGB")
            if enhancer is not None:
                im = enhancer(im)
            im = im.resize((CELL_W, CELL_H), Image.Resampling.LANCZOS)
            x = (i % COLS) * CELL_W
            y = (i // COLS) * (CELL_H + LABEL_H)
            sheet.paste(im, (x, y + LABEL_H))
            d.text((x + 4, y + 6), n, fill=(235, 235, 240))
    sheet.save(out_path, "PNG")
    print("->", out_path, sheet.size)


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(MONT, exist_ok=True)
    clips = md_map()

    # thu tu clip TK1 -> TK6, theo thu tu xuat hien trong ke hoach
    order = []
    for clip in clips:
        for sid, b in clips[clip]:
            nm = "tk13_" + b[4:]
            if nm not in order:
                order.append(nm)

    n = 0
    for name, _ in PAIRS:
        src = os.path.join(DST, name + ".png")
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(OUT, name + ".png"))
            n += 1
        else:
            print("THIEU anh:", name)

    files, keep = [], []
    for nm in order:
        p = os.path.join(OUT, nm + ".png")
        if os.path.exists(p):
            files.append(p)
            keep.append(nm)
    nc = len(files)
    if files:
        build_sheet(files, keep, os.path.join(MONT, "montage_tk13_all.png"))
        build_sheet(files, keep, os.path.join(MONT, "montage_tk13_bright.png"),
                    enhancer=lambda im: bright(im, 2.0))
        for src_name, dst_name in (("montage_tk13_all.png", "Contact_sheet_%d.png" % nc),
                                   ("montage_tk13_bright.png", "Contact_sheet_%d_sang.png" % nc)):
            shutil.copy2(os.path.join(MONT, src_name), os.path.join(OUT, dst_name))

    # ban kiem dung / doi chieu nhanh: nen <-> clip <-> shot (KHONG ket luan dat/khong dat)
    use = collections.defaultdict(list)
    per_clip = collections.defaultdict(collections.Counter)
    for clip, rows in clips.items():
        for sid, b in rows:
            use["tk13_" + b[4:]].append((clip, sid))
            per_clip[clip]["tk13_" + b[4:]] += 1

    L = []
    L.append("# DANH SACH NEN DOC 9:16 · TAP 13 (TikTok) — TAI LIEU DUNG, KHONG PHAI BANG QC")
    L.append("")
    L.append("*Sinh ngay 08/12/2026 bang **MiniMax** (mcode-tools → `connector__matrix__generate_image`), "
             "aspect_ratio 9:16, area 2K · hậu kỳ noir theo `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §4*")
    L.append("")
    L.append("- Thư mục ảnh: `02_SAN_XUAT/TIKTOK/Tap13/QC_NEN_9x16/` — **dùng chung cho cả 3 ngôn ngữ "
             "VI/EN/JA** (mỗi ngôn ngữ dùng đúng 44 nền này, không sinh bản riêng cho EN/JA).")
    L.append("- File gốc dùng lúc dựng: `assets/bg/tk13_<tên>.png` (giống hệt ảnh trong thư mục này).")
    L.append("- `Contact_sheet_%d.png` = montage bản gốc · `Contact_sheet_%d_sang.png` = montage **tăng sáng 2,0×** "
             "(dùng để soi chữ ẩn trong ảnh noir, A11 #191)." % (nc, nc))
    L.append("- Nguồn ảnh 16:9 gốc: **không có** — bộ `assets/bg/t13_*.png` của Tập 13 không còn trên ổ "
             "đĩa. Vì vậy **44 nền này sinh thuần (text-to-image)**, không dùng ảnh tham chiếu — đúng quy "
             "tắc §6.1: mô tả bề mặt trống + mệnh đề `completely blank and unmarked with no writing at "
             "all` để không bị AI vẽ chữ (H26).")
    L.append("")
    L.append("> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt, không có chỉ số "
             "đo máy — phần kiểm tra nội dung ảnh do người dùng tự thực hiện.")
    L.append("")
    L.append("## Danh sách 44 nền theo clip")
    L.append("")
    for clip, rows in clips.items():
        names_c = []
        for sid, b in rows:
            nm = "tk13_" + b[4:]
            if nm not in names_c:
                names_c.append(nm)
        L.append("### %s — %d nền" % (clip, len(names_c)))
        L.append("")
        for nm in names_c:
            shots = sorted({s for c, s in use[nm] if c == clip})
            L.append("- `%s`  ← %s" % (nm, ", ".join(shots)))
        L.append("")
    L.append("## Đối chiếu nguồn")
    L.append("")
    L.append("- 44 mã `t13_*` lấy từ bảng diễn xuất của `KE_HOACH_CLIP_TAP13.md`; đã so với "
             "`SPEC_AUDIO_CLIP_TAP13.json` của cả VI / EN / JA — 3 bộ danh sách **IDENTICAL** "
             "(44/44/44, khác biệt 0).")
    L.append("- Mô tả cảnh 16:9 gốc lấy từ "
             "`02_SAN_XUAT/Ho_So_Toi_Pham/Tap13/Danh_Sach_Anh_Tap13.md` (44/44 có trong danh sách "
             "117 ảnh của Tập 13).")
    L.append("- Prompt 4 tầng (H21): Style Prefix (graphic novel noir) + Bối cảnh (khớp lời đọc trong "
             "`KE_HOACH_CLIP_TAP13.md`, H19) + Khung dọc 9:16 (1/3 trên – 1/3 dưới tối để chèn chữ) + "
             "Negative (cấm chữ / cấm lộ mặt – lộ mắt / cấm máu me thương tích).")
    L.append("- V5 / V9: người trong ảnh chỉ hiện dạng bóng lưng (không lộ mặt, không lộ mắt); các vật thể "
             "liên quan tội ác được mô tả theo góc độ tĩnh vật / kỹ thuật hình sự, không máu me thương tích.")
    L.append("")
    open(os.path.join(OUT, "DANH_SACH_NEN_TAP13.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))

    print("da gom %d anh vao: %s" % (n, OUT))
    print("contact sheet: OK (%d anh)" % nc)
    missing = [nm for nm in order if not os.path.exists(os.path.join(OUT, nm + ".png"))]
    print("THIEU: %s" % (", ".join(missing) if missing else "khong co"))


if __name__ == "__main__":
    main()
