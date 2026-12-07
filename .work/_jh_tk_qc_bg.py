# -*- coding: utf-8 -*-
"""QC nen DOC 9:16 cho 8 clip TikTok Jensen Huang.

- Kiem tra ton tai + doc duoc (PIL load)
- Kiem tra ty le dung 9:16 ( dung 1080x1920 o area 2K)
- Sinh montage 1 anh/tap (TK1..TK8) + 1 montage tong + ban tang sang 2.0x de soi chu an
  (memory: detector chu OpenCV khong dang tin => phai soi mat montage)

usage: py -3 .work/_jh_tk_qc_bg.py
"""
import io
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = os.path.join(HERE, "bg_jobs_jh_tk.json")
RAW = os.path.join(HERE, "tk_img_raw_jh_tk")
OUT = os.path.join(HERE, "qc_montage_jh_tk")
REPORT = os.path.join(HERE, "_jh_tk_bg_qc.json")

TARGET_RATIO = 9.0 / 16.0


def find(name):
    for ext in (".jpg", ".png"):
        p = os.path.join(RAW, name + ext)
        if os.path.exists(p):
            return p
    return None


def bright(im, factor=2.0):
    a = np.asarray(im, dtype=np.float32)
    a = np.clip(a * factor, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def build(files, names, out_path, enhancer=None, cols=4, cell=(360, 640)):
    cell_w, cell_h = cell
    label_h = 22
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
    return sheet.size


def main():
    os.makedirs(OUT, exist_ok=True)
    jobs = json.load(io.open(JOBS, encoding="utf-8"))

    rows = []
    by_clip = {}
    for j in jobs:
        clip = j["name"].split("_")[1].upper()  # jhtk_tk1_... -> TK1
        p = find(j["name"])
        rec = {"name": j["name"], "clip": clip, "shots": j["shots"],
               "desc": j["desc"], "path": p.replace("\\", "/") if p else None,
               "ok": False, "w": 0, "h": 0, "ratio": 0, "size_kb": 0,
               "notes": []}
        if not p:
            rec["notes"].append("THIEU FILE")
        else:
            rec["size_kb"] = round(os.path.getsize(p) / 1024)
            try:
                with Image.open(p) as im:
                    im.load()
                    rec["w"], rec["h"] = im.size
                rec["ratio"] = round(im.size[0] / im.size[1], 4)
                rec["ok"] = True
                if abs(rec["ratio"] - TARGET_RATIO) > 0.02:
                    rec["notes"].append("SAI TY LE 9:16 (%.4f)" % rec["ratio"])
            except Exception as e:  # noqa: BLE001
                rec["notes"].append("LOI DOC: %s" % str(e)[:80])
        rows.append(rec)
        by_clip.setdefault(clip, []).append(rec)

    with io.open(REPORT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1)

    # --- bao cao theo clip ---
    print("=" * 72)
    print("QC NEN DUNG 9:16 - TIN NONG JENSEN HUANG")
    print("=" * 72)
    total_ok = 0
    for clip in sorted(by_clip, key=lambda c: int(c[2:])):
        rs = by_clip[clip]
        ok = sum(1 for r in rs if r["ok"])
        total_ok += ok
        bad = [r for r in rs if not r["ok"] or r["notes"]]
        dims = sorted({(r["w"], r["h"]) for r in rs if r["ok"]})
        print("\n%s: %d/%d anh doc duoc  | kich thuoc: %s"
              % (clip, ok, len(rs), ", ".join("%dx%d" % d for d in dims) or "-"))
        for r in bad:
            print("   ! %-38s %s" % (r["name"], "; ".join(r["notes"])))
    print("\nTONG: %d/%d anh OK" % (total_ok, len(rows)))

    # --- montage ---
    all_files, all_names = [], []
    for r in rows:
        if r["path"]:
            all_files.append(r["path"])
            all_names.append(r["name"])
    if all_files:
        print("montage tong ->", build(all_files, all_names,
                                       os.path.join(OUT, "montage_jh_tk_all.png")))
        print("montage sang ->", build(all_files, all_names,
                                       os.path.join(OUT, "montage_jh_tk_all_bright.png"),
                                       enhancer=lambda im: bright(im, 2.0)))
    for clip in sorted(by_clip, key=lambda c: int(c[2:])):
        fs, ns = [], []
        for r in by_clip[clip]:
            if r["path"]:
                fs.append(r["path"])
                ns.append(r["name"])
        if not fs:
            continue
        build(fs, ns, os.path.join(OUT, "montage_%s.png" % clip))
        build(fs, ns, os.path.join(OUT, "montage_%s_bright.png" % clip),
              enhancer=lambda im: bright(im, 2.2))
    print("\nmontage ->", OUT)


if __name__ == "__main__":
    main()
