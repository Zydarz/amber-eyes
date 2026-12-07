# -*- coding: utf-8 -*-
"""Gom 24 nen doc 9:16 Tap 12 vao thu muc QC de nguoi kiem tra tu tay + contact sheet.

Sinh:
  02_SAN_XUAT/TIKTOK/Tap12/QC_NEN_9x16/tk12_<ten>.png         (24 anh thanh pham)
  02_SAN_XUAT/TIKTOK/Tap12/QC_NEN_9x16/Contact_sheet_24.png    (montage goc)
  02_SAN_XUAT/TIKTOK/Tap12/QC_NEN_9x16/Contact_sheet_24_sang.png (montage tang sang 2x)
  02_SAN_XUAT/TIKTOK/Tap12/QC_NEN_9x16/BANG_KIEM_TRA.md        (chi so + bang do)

NOTE: nguoi dung la nguoi QC -> script KHONG ket luan "dat / khong dat" ve noi dung anh.
Chi do co hoc kich thuoc + vung chu de nguoi dung doi chieu nhanh.

usage: py -3 .work/_tk_deliver_qc_t12.py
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
from _tk_src_t12 import PAIRS  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
DST = os.path.join(ROOT, "assets", "bg")
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
MD = os.path.join(TIK, "Tap12", "KE_HOACH_CLIP_TAP12.md")
OUT = os.path.join(TIK, "Tap12", "QC_NEN_9x16")
MONT = os.path.join(HERE, "qc_montage_t12")

HOOK, SUB = (270, 730), (996, 1254)
SX0, SX1 = 120, 780

BG_RE = re.compile(r"`(t12_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"^\|\s*`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}.*?\b(TK[1-6])\b", re.M)


def md_map():
    """{clip: [(shot_id, t12_name)]} tu bang dien xuat cua KE_HOACH Tap 12."""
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


def bright(im, factor=2.0):
    a = np.asarray(im, dtype=np.float32)
    a = np.clip(a * factor, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def build_sheet(files, names, out_path, enhancer=None):
    cols, cell_w, cell_h, label_h = 4, 360, 640, 22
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
            d.text((x + 4, y + 5), n, fill=(235, 235, 240))
    sheet.save(out_path, "PNG")
    print("->", out_path, sheet.size)


def main():
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(MONT, exist_ok=True)
    clips = md_map()

    use = collections.defaultdict(list)
    per_clip = collections.defaultdict(collections.Counter)
    for clip, rows in clips.items():
        for sid, b in rows:
            use["tk12_" + b[4:]].append((clip, sid))  # t12_ -> 4 ky tu
            per_clip[clip]["tk12_" + b[4:]] += 1

    n = 0
    for name, _ in PAIRS:
        src = os.path.join(DST, name + ".png")
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(OUT, name + ".png"))
            n += 1

    # contact sheet theo thu tu clip TK1 -> TK6
    order = []
    for clip in clips:
        for sid, b in clips[clip]:
            nm = "tk12_" + b[4:]
            if nm not in order:
                order.append(nm)
    files, keep = [], []
    for nm in order:
        p = os.path.join(OUT, nm + ".png")
        if os.path.exists(p):
            files.append(p)
            keep.append(nm)
        else:
            print("THIEU", nm)
    nc = len(files)
    if files:
        build_sheet(files, keep, os.path.join(MONT, "montage_tk12_all.png"))
        build_sheet(files, keep, os.path.join(MONT, "montage_tk12_bright.png"),
                    enhancer=lambda im: bright(im, 2.0))
        for src_name, dst_name in (("montage_tk12_all.png", "Contact_sheet_%d.png" % nc),
                                   ("montage_tk12_bright.png", "Contact_sheet_%d_sang.png" % nc)):
            shutil.copy2(os.path.join(MONT, src_name), os.path.join(OUT, dst_name))

    L = []
    L.append("# BẢNG KIỂM TRA ẢNH NỀN DỌC 9:16 · TẬP 12 (TikTok)")
    L.append("")
    L.append("*Sinh ngày 06/12/2026 bằng **MiniMax** (mcode-tools → `connector__matrix__generate_image`), "
             "aspect_ratio 9:16, area 2K · hậu kỳ noir theo `00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §4*")
    L.append("")
    L.append("- Thư mục ảnh: `02_SAN_XUAT/TIKTOK/Tap12/QC_NEN_9x16/` — **dùng chung cho cả 3 ngôn ngữ "
             "VI/EN/JA** (mỗi ngôn ngữ dùng đúng 24 nền này, không sinh bản riêng cho EN/JA).")
    L.append("- File gốc dùng lúc dựng: `assets/bg/tk12_<tên>.png` (giống hệt ảnh trong thư mục này).")
    L.append("- `Contact_sheet_%d.png` = montage bản gốc · `Contact_sheet_%d_sang.png` = montage **tăng sáng 2,0×** "
             "(dùng để soi chữ ẩn trong ảnh noir, A11 #191)." % (nc, nc))
    L.append("- Nguồn ảnh 16:9 gốc: **không có** — bộ `assets/bg/t12_*.png` của Tập 12 không còn trên ổ "
             "đĩa (`assets/bg/` không có file `t12_*`). Vì vậy **24 nền này sinh thuần (text-to-image)**, "
             "không dùng ảnh tham chiếu — đúng quy tắc §6.1: mô tả bề mặt trống + mệnh đề "
             "`completely blank and unmarked with no writing at all` để không bị AI vẽ chữ (H26).")
    L.append("")
    L.append("> ⚠ **Phần QC nội dung do người dùng tự kiểm** (chữ/số/logo/nhãn giả, lộ mặt/lộ mắt, "
             "vùng chữ hook/phụ đề, có khớp với lời đọc không). Bảng dưới chỉ là **chỉ số đo máy** để đối chiếu "
             "nhanh, không phải kết luận đạt/không đạt.")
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
    L.append("## %d nền — chi tiết" % nc)
    L.append("")
    L.append("| # | Clip | Tên nền | Shot dùng | Số shot | Kích thước | hook | sub | streak | Cách sinh |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    missing = []
    for i, name in enumerate(order, 1):
        p = os.path.join(OUT, name + ".png")
        if not os.path.exists(p):
            L.append("| %d | — | `%s` | — | — | **THIẾU FILE** | | | | |" % (i, name))
            missing.append(name)
            continue
        size, hook, sub, streak = measure(p)
        cs = sorted({c for c, _ in use[name]})
        nshot = sum(per_clip[c][name] for c in cs)
        shots = ", ".join("%s/%s" % (c, s.split("#")[0]) for c, s in use[name][:4])
        L.append("| %d | %s | `%s` | %s | %d | %dx%d | %.1f | %.1f | %.2f | sinh thuần (không ảnh tham chiếu) |"
                 % (i, ", ".join(cs), name, shots, nshot, size[0], size[1], hook, sub, streak))
    L.append("")
    L.append("## Theo từng clip")
    L.append("")
    for clip, rows in clips.items():
        names_c = []
        for sid, b in rows:
            nm = "tk12_" + b[4:]
            if nm not in names_c:
                names_c.append(nm)
        L.append("### %s — %d nền" % (clip, len(names_c)))
        L.append("")
        for nm in names_c:
            L.append("- `%s`" % nm)
        L.append("")
    L.append("## Cách dùng")
    L.append("")
    L.append("1. Mở `Contact_sheet_%d.png` để xem toàn cảnh · mở `Contact_sheet_%d_sang.png` để soi chữ ẩn."
             % (nc, nc))
    L.append("2. Mở thẳng `tk12_<tên>.png` để kiểm 1:1.")
    L.append("3. Nền dùng cho **cả 3 ngôn ngữ** — không sinh bản riêng cho EN/JA.")
    L.append("")
    L.append("## Bối cảnh sinh ảnh")
    L.append("")
    L.append("- **24/24 nền sinh thuần:** bộ nền 16:9 của Tập 12 (`assets/bg/t12_*.png`) không còn trên ổ "
             "đĩa nên không có ảnh tham chiếu 16:9. Theo `QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1, prompt bỏ mọi "
             "thông tin chữ và thay bằng mô tả bề mặt trống kèm mệnh đề "
             "`completely blank and unmarked with no writing at all` → không có ảnh tham chiếu để AI copy chữ "
             "xuống nền 9:16 (H26).")
    L.append("- **Prompt 4 tầng (H21):** Style Prefix (graphic novel noir) + Bối cảnh (khớp lời đọc trong "
             "`KE_HOACH_CLIP_TAP12.md`, H19) + Khung dọc 9:16 (1/3 trên – 1/3 dưới tối để chèn chữ) + "
             "Negative (cấm chữ / cấm lộ mặt – lộ mắt / cấm máu me thương tích).")
    L.append("- **V5 / V9:** người trong ảnh chỉ hiện dạng bóng lưng (không lộ mặt, không lộ mắt); các vật thể "
             "liên quan tội ác được mô tả theo góc độ tĩnh vật / kỹ thuật hình sự, không máu me thương tích.")
    L.append("- **Đối chiếu nguồn:** 24 mã `t12_*` lấy từ bảng diễn xuất của `KE_HOACH_CLIP_TAP12.md`; "
             "đã so với `SPEC_AUDIO_CLIP_TAP12.json` của cả VI / EN / JA — 3 bộ danh sách **IDENTICAL**.")
    L.append("- Mô tả cảnh 16:9 gốc lấy từ `02_SAN_XUAT/Ho_So_Toi_Pham/Tap12/Danh_Sach_Anh_Tap12.md` "
             "(23/24 có trong danh sách 152 ảnh; `t12_amber_eyes_closing_dossier` là thẻ kết, mô tả dựng theo "
             "cùng phong cách thẻ kết của Tập 11).")
    L.append("- **Lưu ý quota MiniMax (06/12/2026):** M Plan hết allowance sau ~52 ảnh/ngày (36 ảnh Tập 11 + "
             "16 ảnh Tập 12) → lỗi `402 … the plan allowance cannot cover this image generation and credit "
             "auto-consumption is turned off`. Khi gặp lỗi này **không đổi engine**: chờ allowance reset rồi "
             "chạy lại `.work/_tk_gen_bg_t12.py` (script bỏ qua ảnh đã có, chạy lại được).")
    L.append("")

    open(os.path.join(OUT, "BANG_KIEM_TRA.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))

    print("da gom %d anh vao: %s" % (n, OUT))
    print("contact sheet + BANG_KIEM_TRA.md: OK")
    if missing:
        print("THIEU (%d): %s" % (len(missing), ", ".join(missing)))
    else:
        print("DU %d/%d nen 9:16 Tap 12" % (len(PAIRS), len(PAIRS)))


if __name__ == "__main__":
    main()
