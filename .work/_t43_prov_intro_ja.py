# -*- coding: utf-8 -*-
"""Cập nhật provenance.json sau khi sinh lại asset intro JA bằng font CJK (L7).

  1) 14 asset assets/brand/intro_kenh_JA_t*.mov: thêm/sửa sha256 + mô tả bản sinh lại
  2) 2 file bản xem trước intro_preview_JA_t37/t43.mp4
  3) Dòng mp4 JA Tập 43: sha256 mới + ghi chú dựng lại đoạn đầu

    py -3 .work/_t43_prov_intro_ja.py
"""
import hashlib
import json
import shutil
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROV = ROOT / "provenance.json"
BRAND = ROOT / "assets" / "brand"

GHI_CHU = ("sinh lại 18/12/2026 bằng .work/make_intro.py (AE_LANG=ja) — nhãn đỏ trên 2 thẻ cảnh báo "
           "dùng Yu Gothic Bold thay Consolas (Consolas không có glyph CJK ⇒ nhãn tiếng Nhật ra ô vuông); "
           "khung 0–121 s giống hệt bản cũ, khác duy nhất vùng nhãn (PSNR thấp nhất 40,24 dB)")
CONG_CU = (".work/make_intro.py (AE_LANG=ja — Pillow + ffmpeg libopenh264 8M, "
           "1920x1080@30, 672 khung = 22,400 s, chỉ hình)")


def sha256_of(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for blk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(blk)
    return h.hexdigest()


raw = PROV.read_bytes()
nl = "\r\n" if b"\r\n" in raw[:2000] else "\n"
tail_ok = raw.endswith(b"]")
d = json.loads(raw.decode("utf-8"))
by_file = {}
for e in d:
    by_file.setdefault(e.get("file", ""), []).append(e)

bak = ROOT / ".work" / "_cu" / f"provenance_pre_t43_intro_ja_{time.strftime('%Y%m%d_%H%M%S')}.json"
shutil.copy(PROV, bak)
print("sao luu ->", bak.name)

added, updated = [], []

# ---------------------------------------------------------------- 1) 14 asset intro JA
for p in sorted(BRAND.glob("intro_kenh_JA_t*.mov")):
    rel = p.relative_to(ROOT).as_posix()
    rows = by_file.get(rel)
    if rows:
        r = rows[0]
        r["loai"] = "intro (chỉ hình) — bản tiếng Nhật"
        r["cong_cu"] = CONG_CU
        r["ngay"] = "2026-12-18"
        r["font"] = "Yu Gothic Bold (nhãn CJK) · Yu Gothic Medium (nội dung) · Consolas (nhãn Latin)"
        r["kiem_tra_thuong_mai"] = ("đạt — 1920x1080@30 · 672 khung · 22,400 s · "
                                    "so khung với bản cũ: 121 khung giống hệt, "
                                    "551 khung khác chỉ ở vùng nhãn 2 thẻ cảnh báo")
        r["ghi_chu"] = GHI_CHU
        r["sha256"] = sha256_of(p)
        updated.append(rel)
    else:
        e = {
            "file": rel,
            "loai": "intro (chỉ hình) — bản tiếng Nhật",
            "cong_cu": CONG_CU,
            "ngay": "2026-12-18",
            "prompt": None,
            "seed": None,
            "font": "Yu Gothic Bold (nhãn CJK) · Yu Gothic Medium (nội dung) · Consolas (nhãn Latin)",
            "dieu_khoan": "Kênh tự tạo",
            "kiem_tra_thuong_mai": ("đạt — 1920x1080@30 · 672 khung · 22,400 s · "
                                    "so khung với bản cũ: 121 khung giống hệt, "
                                    "551 khung khác chỉ ở vùng nhãn 2 thẻ cảnh báo"),
            "ghi_chu": GHI_CHU,
            "sha256": sha256_of(p),
        }
        d.append(e)
        by_file.setdefault(rel, []).append(e)
        added.append(rel)
print(f"[1] intro JA: them {len(added)}, cap nhat {len(updated)}")

# ---------------------------------------------------------------- 2) ban xem truoc
for name, ep in (("intro_preview_JA_t37.mp4", "37"), ("intro_preview_JA_t43.mp4", "43")):
    p = BRAND / name
    if not p.exists():
        continue
    rel = p.relative_to(ROOT).as_posix()
    if rel in by_file:
        continue
    e = {
        "file": rel,
        "loai": f"bản xem trước intro JA (hình + nhạc music box) — Tập {ep}",
        "cong_cu": (".work/make_intro.py sinh kèm khi dựng intro (AAC 192k, faststart, 22,41 s)"),
        "ngay": "2026-12-18",
        "prompt": None,
        "seed": None,
        "font": None,
        "dieu_khoan": "Kênh tự tạo",
        "kiem_tra_thuong_mai": "đạt — file xem trước, không dùng để dựng video",
        "ghi_chu": "sinh cùng lệnh dựng intro JA (bản CJK)",
        "sha256": sha256_of(p),
    }
    d.append(e)
    by_file.setdefault(rel, []).append(e)
    added.append(rel)
print(f"[2] ban xem truoc intro JA: +{len(added) - len([a for a in added if 'intro_kenh_JA' in a])}")

# ---------------------------------------------------------------- 3) mp4 JA
mp4 = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / "Tap43_JA" / "xuat_ban" / "Tap43_JA_master.mp4"
rel = mp4.relative_to(ROOT).as_posix()
rows = by_file.get(rel)
if rows and mp4.exists():
    r = rows[0]
    r["sha256"] = sha256_of(mp4)
    r["ghi_chu"] = (r.get("ghi_chu", "") +
                    " · dựng lại đoạn đầu (0–226,24 s) sau khi sửa asset intro JA (font CJK cho nhãn); "
                    "renderer tất định (H15) nên phần còn lại giữ nguyên, tổng khung hình không đổi").strip(" ·")
    updated.append(rel)
    print("[3] cap nhat dong mp4 JA")

# ---------------------------------------------------------------- ghi
text = json.dumps(d, ensure_ascii=False, indent=1)
if nl == "\r\n":
    text = text.replace("\n", "\r\n")
if not tail_ok:
    text += nl
with open(PROV, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print(f"provenance.json: {len(d)} dong (them {len(added)}, cap nhat {len(updated)}) · EOL={nl!r}")
for f in added:
    print("   +", f)
