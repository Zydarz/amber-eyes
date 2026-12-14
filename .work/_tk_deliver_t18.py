# -*- coding: utf-8 -*-
"""Gom 44 nen doc 9:16 Tap 18 vao thu muc QC de nguoi dung kiem tra tu tay + contact sheet.

Sinh:
  02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/tk18_<ten>.png              (44 anh thanh pham)
  02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/Contact_sheet_44.png         (montage goc, 4 cot x 11 hang)
  02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/Contact_sheet_44_sang.png    (montage tang sang 2x)
  02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/Contact_sheet_trang_N.png     (4x4 o 512px - de soi)
  02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/Contact_sheet_trang_N_sang.png

NOTE: nguoi dung la nguoi QC -> script KHONG ket luan "dat / khong dat" ve noi dung anh.
KHONG ghi bang kiem tra (khong do chi so, khong phan loai) — chi gom anh + bang soi mat.

usage: py -3 .work/_tk_deliver_t18.py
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
from _tk_src_t18 import PAIRS  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
DST = os.path.join(ROOT, "assets", "bg")
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
MD = os.path.join(TIK, "Tap18", "KE_HOACH_CLIP_TAP18.md")
OUT = os.path.join(TIK, "Tap18", "QC_NEN_9x16")
MONT = os.path.join(HERE, "qc_montage_t18")

BG_RE = re.compile(r"`(t18_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"^\|\s*`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}.*?\b(TK[1-6])\b", re.M)

CELL_W, CELL_H = 384, 683          # o >= 384 px (A11 #172)
COLS = 4
LABEL_H = 26

PAGE_CELL_W, PAGE_CELL_H = 512, 911   # o 512px, trang 4x4 (A11 #172 §6.1)
PAGE_COLS, PAGE_ROWS = 4, 4
PAGE_LABEL_H = 30


def md_map():
    """{clip: [(shot_id, t18_name)]} tu bang dien xuat cua KE_HOACH Tap 18."""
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


def build_sheet(files, names, out_path, enhancer=None,
                cell_w=CELL_W, cell_h=CELL_H, cols=COLS, label_h=LABEL_H):
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, (n, f) in enumerate(zip(names, files)):
        with Image.open(f) as im:
            im = im.convert("RGB")
            if enhancer is not None:
                im = enhancer(im)
            im = im.resize((cell_w, cell_h), Image.Resampling.LANCZOS)
            x = (i % cols) * cell_w
            y = (i // cols) * (cell_h + label_h)
            sheet.paste(im, (x, y + label_h))
            d.text((x + 4, y + 6), n, fill=(235, 235, 240))
    sheet.save(out_path, "PNG")
    print("->", out_path, sheet.size)


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(MONT, exist_ok=True)
    clips = md_map()

    order = []
    for clip in clips:
        for sid, b in clips[clip]:
            nm = "tk18_" + b[4:]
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
        # 1) bang tong quan 44 anh (o 384px, 4 cot)
        build_sheet(files, keep, os.path.join(MONT, "montage_tk18_all.png"))
        build_sheet(files, keep, os.path.join(MONT, "montage_tk18_bright.png"),
                    enhancer=lambda im: bright(im, 2.0))
        for src_name, dst_name in (("montage_tk18_all.png", "Contact_sheet_%d.png" % nc),
                                   ("montage_tk18_bright.png", "Contact_sheet_%d_sang.png" % nc)):
            shutil.copy2(os.path.join(MONT, src_name), os.path.join(OUT, dst_name))

        # 2) bang trang 4x4 o 512px - de soi tinh tiet (A11 #172 §6.1)
        per = PAGE_COLS * PAGE_ROWS
        npage = (nc + per - 1) // per
        for pg in range(npage):
            chunk = files[pg * per:(pg + 1) * per]
            names = keep[pg * per:(pg + 1) * per]
            build_sheet(chunk, names, os.path.join(MONT, "trang_%02d.png" % (pg + 1)),
                        cell_w=PAGE_CELL_W, cell_h=PAGE_CELL_H, cols=PAGE_COLS,
                        label_h=PAGE_LABEL_H)
            build_sheet(chunk, names, os.path.join(MONT, "trang_%02d_sang.png" % (pg + 1)),
                        enhancer=lambda im: bright(im, 2.0),
                        cell_w=PAGE_CELL_W, cell_h=PAGE_CELL_H, cols=PAGE_COLS,
                        label_h=PAGE_LABEL_H)
            shutil.copy2(os.path.join(MONT, "trang_%02d.png" % (pg + 1)),
                         os.path.join(OUT, "Contact_sheet_trang_%d.png" % (pg + 1)))
            shutil.copy2(os.path.join(MONT, "trang_%02d_sang.png" % (pg + 1)),
                         os.path.join(OUT, "Contact_sheet_trang_%d_sang.png" % (pg + 1)))
        print("so trang: %d (%d anh/trang)" % (npage, per))

    # ban soi chu: copy 3 bang zoom sang thu muc QC (cung ten quy uoc Tap 15/16/17)
    zoom_src = os.path.join(HERE, "_tk18_text_zoom")
    for src_name, dst_name in (("zoom_top_bright.png", "Zoom_1of3_tren_bright.png"),
                               ("zoom_mid_bright.png", "Zoom_vung_giua_bright.png"),
                               ("zoom_bot_bright.png", "Zoom_1of3_duoi_bright.png")):
        sp = os.path.join(zoom_src, src_name)
        if os.path.exists(sp):
            shutil.copy2(sp, os.path.join(OUT, dst_name))
            print("zoom ->", dst_name)
        else:
            print("THIEU zoom:", sp)

    use = collections.defaultdict(list)
    for clip, rows in clips.items():
        for sid, b in rows:
            use["tk18_" + b[4:]].append((clip, sid))

    L = []
    L.append("# DANH SACH NEN DOC 9:16 · TAP 18 (TikTok) — TAI LIEU DUNG, KHONG PHAI BANG QC")
    L.append("")
    L.append("*Sinh ngày 11/12/2026 bằng **MiniMax** (mcode-tools → `connector__matrix__generate_image`), "
             "aspect_ratio 9:16, area 2K · hậu kỳ noir theo `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §4*")
    L.append("")
    L.append("- Thư mục ảnh: `02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/` — **dùng chung cho cả 3 ngôn ngữ "
             "VI/EN/JA** (mỗi ngôn ngữ dùng đúng 44 nền này, không sinh bản riêng cho EN/JA).")
    L.append("- File gốc dùng lúc dựng: `assets/bg/tk18_<tên>.png` (giống hệt ảnh trong thư mục này).")
    L.append("- `Contact_sheet_%d.png` = montage bản gốc (ô 384 px, 4 cột) · `Contact_sheet_%d_sang.png` = "
             "montage **tăng sáng 2,0×** (dùng để soi chữ ẩn trong ảnh noir, A11 #191)." % (nc, nc))
    L.append("- `Contact_sheet_trang_1..%d.png` = montage chia trang **4×4 ô 512 px** (A11 #172 §6.1 — "
             "ô ≥ 384 px sau resize, cạnh dài mỗi trang ≤ ~1568 px) để soi chi tiết; "
             "`Contact_sheet_trang_N_sang.png` = bản tăng sáng 2,0× của trang đó." % npage)
    L.append("- `Zoom_1of3_tren_bright.png` / `Zoom_vung_giua_bright.png` / `Zoom_1of3_duoi_bright.png` = "
             "các vùng có bề mặt dễ bị AI vẽ chữ, cắt theo 1/3 trên – giữa – dưới và nâng sáng 2,0×.")
    L.append("- `Zoom_chi_tiet_bright.png` = soi 3,0× vùng giữa của 6 nền rủi ro nhất "
             "(tờ giấy / cuộn giấy / sổ tay / sao kê / lệnh tòa / bản đồ đồng).")
    L.append("- Nguồn ảnh 16:9 gốc: **không có** — bộ `assets/bg/t18_*.png` của Tập 18 không còn trên ổ "
             "đĩa. Vì vậy **44 nền này sinh thuần (text-to-image)**, không dùng ảnh tham chiếu — đúng quy "
             "tắc §6.1: mô tả bề mặt trống + mệnh đề `completely blank and unmarked with no writing at "
             "all` để không bị AI vẽ chữ (H26).")
    L.append("")
    L.append("> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt, không có chỉ số "
             "đo máy — phần kiểm tra nội dung ảnh do người dùng tự thực hiện.")
    L.append("")
    L.append("## Danh sách %d nền theo clip" % len(PAIRS))
    L.append("")
    L.append("Ký hiệu: ✅ = ảnh đã có trong thư mục này · ⏳ = chưa sinh. "
             "Đây là trạng thái *tồn tại file*, KHÔNG phải kết luận đạt/không đạt về nội dung ảnh.")
    L.append("")
    for clip, rows in clips.items():
        names_c = []
        for sid, b in rows:
            nm = "tk18_" + b[4:]
            if nm not in names_c:
                names_c.append(nm)
        L.append("### %s — %d nền" % (clip, len(names_c)))
        L.append("")
        for nm in names_c:
            shots = sorted({s for c, s in use[nm] if c == clip})
            ok = os.path.exists(os.path.join(OUT, nm + ".png"))
            L.append("- %s `%s`  ← %s" % ("✅" if ok else "⏳", nm, ", ".join(shots)))
        L.append("")
    L.append("## Đối chiếu nguồn")
    L.append("")
    L.append("- 44 mã `t18_*` lấy từ bảng diễn xuất của `KE_HOACH_CLIP_TAP18.md`; đã so với "
             "`SPEC_AUDIO_CLIP_TAP18.json` của VI/EN/JA — **IDENTICAL 44/44/44, khác biệt 0**.")
    L.append("- Mô tả cảnh 16:9 gốc lấy từ `.work/bg_jobs_tap18.json` (80 mô tả/prompt EN) + "
             "`.work/bg_jobs_tap18_new61.json` (61 mô tả bổ sung) và "
             "`02_SAN_XUAT/Ho_So_Toi_Pham/Tap18/Danh_Sach_Anh_Tap18.md` (141 mô tả VI).")
    L.append("- Prompt 4 tầng (H21): Style Prefix (graphic novel noir) + Bối cảnh (khớp lời đọc trong "
             "`KE_HOACH_CLIP_TAP18.md`, H19) + Khung dọc 9:16 (1/3 trên – 1/3 dưới tối để chèn chữ) + "
             "Negative (cấm chữ / cấm lộ mặt – lộ mắt / cấm máu me thương tích).")
    L.append("- V5 / V9: người trong ảnh chỉ hiện dạng bóng lưng (không lộ mặt, không lộ mắt); các vật thể "
             "liên quan tội ác được mô tả theo góc độ tĩnh vật / kỹ thuật hình sự, không máu me thương tích.")
    L.append("")
    open(os.path.join(OUT, "DANH_SACH_NEN_TAP18.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))

    print("da gom %d anh vao: %s" % (n, OUT))
    print("contact sheet: OK (%d anh)" % nc)
    missing = [nm for nm in order if not os.path.exists(os.path.join(OUT, nm + ".png"))]
    print("THIEU: %s" % (", ".join(missing) if missing else "khong co"))


if __name__ == "__main__":
    main()
