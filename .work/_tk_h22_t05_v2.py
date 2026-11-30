# -*- coding: utf-8 -*-
"""Do H22 + do phu nen cho Tap 05 TikTok (VI/EN/JA) — dung spec hien tai.

H22(c): mot nen toi da 3 shot VA 30 s trong clip (moi clip la 1 video).
Thoi luong uoc tinh: neu dong co est_duration_s thi dung; neu khong =>
uoc tinh bang do dai cau (so tu / toc do do theo vai) + pause_after.
"""
import collections
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
BASE = pathlib.Path("D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK")
DST = pathlib.Path("D:/TEST/Gax/amber-eyes/assets/bg")

viol = []
for d in ("Tap05", "Tap05_EN", "Tap05_JA"):
    p = BASE / d / "SPEC_AUDIO_CLIP_TAP05.json"
    spec = json.loads(p.read_text(encoding="utf-8"))
    rates = spec.get("_measured_rates") or {}
    print("=" * 14, d, "| lines/clip:", {k: len(v["lines"]) for k, v in spec["clips"].items()})
    ep_per = collections.defaultdict(list)
    for ck, c in spec["clips"].items():
        per = collections.defaultdict(list)
        for ln in c["lines"]:
            lid = ln.get("id") or ln.get("clip_line_id")
            secs = ln.get("est_duration_s")
            if secs is None:
                w = len((ln.get("text") or "").split())
                r = rates.get(ln.get("role"), 0.27) or 0.27
                secs = w / r + float(ln.get("pause_after") or 0)
            per[ln["bg"]].append((lid, float(secs)))
            ep_per[ln["bg"]].append((ck, lid, float(secs)))
        for bg, rows in per.items():
            n = len(rows)
            secs = sum(s for _, s in rows)
            flag = ""
            if n > 3 or secs > 30:
                flag = "  <-- VI PHAM H22"
                viol.append((d, ck, bg, n, secs, rows))
            print("   %-34s %2d shot %6.1f s%s" % (bg, n, secs, flag))
    over = [(bg, len(v), round(sum(s for _, _, s in v), 1)) for bg, v in ep_per.items() if len(v) > 3]
    print("   -- nen >=4 shot ca tap:", over if over else "khong co")

    miss = []
    for ck, c in spec["clips"].items():
        for ln in c["lines"]:
            if not (DST / (ln["bg"] + ".png")).exists():
                miss.append((ck, ln.get("id") or ln.get("clip_line_id"), ln["bg"]))
    print("   -- shot thieu file nen:", len(miss), miss if miss else "")

print("\nTONG VI PHAM H22 (theo clip):", len(viol))
for v in viol:
    print("  ", v)
