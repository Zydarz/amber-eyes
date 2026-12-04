#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QC mo ta TikTok TAP 07 (VI/EN/JA) — chay sau khi sinh file.

Kiem tra:
  1. Hook trong MoTa == cau dau tien cua timeline thanh pham (moi clip)
  2. Thoi luong ghi trong mo ta == thoi luong DO tren file thanh pham
  3. JA khong con chu Han chi co trong tieng Trung (dung bo CN2JP cua _ja_scan_cn_only.py)
  4. Line ending LF, khong BOM, co newline cuoi
  5. Do dai so sanh voi Tap06 (chu tham chieu)
  6. Khong con so '30 phut' (so cu bi sai)

Chay:  py -3 .work/_qc_t07_mota.py
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
TK = ROOT / "02_SAN_XUAT" / "TIKTOK"

sys.path.insert(0, str(ROOT / ".work"))
from _ja_scan_cn_only import CN2JP  # noqa: E402

LANGS = {"vi": "Tap07", "en": "Tap07_EN", "ja": "Tap07_JA"}
# thoi luong tap YouTube DO tu BaoCao_DungVideo_Tap07_20261109.md
DUR = {"vi": ("31 phút", "31"), "en": ("29-minute", "29"), "ja": ("34分", "34")}

ok = True
rows = []

for lang, dirname in LANGS.items():
    for k in range(1, 6):
        tl = json.loads((TK / dirname / f"timeline_tk{k}.json").read_text(encoding="utf-8"))
        hook = tl[0]["text"]
        n_line = len(tl)
        for kind in ("MoTa_Dai", "MoTa_Ngan"):
            p = TK / dirname / f"{kind}_TK{k}.txt"
            raw = p.read_bytes()
            txt = raw.decode("utf-8")
            issues = []
            # 1. hook khop file thanh pham
            if not txt.startswith(hook + " 👁️"):
                issues.append("HOOK khong khop timeline")
            # 2. thoi luong
            if DUR[lang][0] not in txt:
                issues.append(f"thieu thoi luong '{DUR[lang][0]}'")
            if "30 phút" in txt or "30-minute" in txt or "30分" in txt:
                issues.append("con so 30 (sai)")
            # 3. chu Han chi Trung (JA)
            if lang == "ja":
                bad = sorted({c for c in txt if c in CN2JP})
                if bad:
                    issues.append("chu Han chi Trung: " + "".join(bad))
            # 4. encoding / line ending
            if raw[:3] == b"\xef\xbb\xbf":
                issues.append("co BOM")
            if b"\r\n" in raw:
                issues.append("co CRLF (phai LF)")
            if not raw.endswith(b"\n"):
                issues.append("thieu newline cuoi")
            # hashtag + CTA
            if "#" not in txt.splitlines()[-1]:
                issues.append("dong cuoi khong phai hashtag")
            rows.append((f"{dirname}/{kind}_TK{k}", len(txt), n_line, issues))
            if issues:
                ok = False

print("=== 30 file MoTa TAP07 ===")
for name, n, nline, issues in rows:
    flag = "OK " if not issues else "FAIL"
    print(f"{flag} {name:<34} {n:>5} ky tu | {nline} cau clip" + ("" if not issues else "  -> " + "; ".join(issues)))

print("\n=== Do doi voi TAP 06 (chu tham chieu) ===")
for lang, dirname in LANGS.items():
    ref = TK / ("Tap06" + ("_EN" if lang == "en" else "_JA" if lang == "ja" else "")) / "MoTa_Dai_TK1.txt"
    r = len(ref.read_text(encoding="utf-8"))
    mine = [n for nm, n, _, i in rows if nm.startswith(dirname + "/MoTa_Dai")]
    print(f"{dirname:<10} Tap06 Dai = {r:>5} ky tu | Tap07 Dai = {min(mine)}–{max(mine)} ky tu")
    refs = TK / ("Tap06" + ("_EN" if lang == "en" else "_JA" if lang == "ja" else "")) / "MoTa_Ngan_TK1.txt"
    rn = len(refs.read_text(encoding="utf-8"))
    mn = [n for nm, n, _, i in rows if nm.startswith(dirname + "/MoTa_Ngan")]
    print(f"{dirname:<10} Tap06 Ngan= {rn:>5} ky tu | Tap07 Ngan= {min(mn)}–{max(mn)} ky tu")

print("\nKET QUA:", "DAT" if ok else "CO LOI")
