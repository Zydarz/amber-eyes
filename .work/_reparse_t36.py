# -*- coding: utf-8 -*-
"""Tập 36 — thay nội dung .work bằng kịch bản CHUẨN (Quái Vật Florence).

Bối cảnh: sau đổi số tập 23/11/2026, .work/script_tap36*.json vẫn chứa kịch bản
KIPLAND KINKEL (nay là Tập 44). Script này:
  1. SAO LƯU 3 file JSON cũ (Kinkel) vào .work/_cu/ (L5)
  2. Parse lại 3 kịch bản .md chuẩn của Tap36 (VI/EN/JA) -> .work/script_tap36*.json
  3. Parse kịch bản .md chuẩn của Tap44 (Kinkel) -> .work/script_tap44*.json
     (để nội dung Kinkel không bị mất, sẵn sàng cho Tập 44)

Cổng kiểm: sau khi chạy, đối chiếu số câu + mã câu.
"""
import json
import pathlib
import shutil
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
KB = ROOT / "01_KICH_BAN" / "Ho_So_Toi_Pham"

JOBS = [
    # (ep, lang, md path, out json)
    ("36", "vi", KB / "Tap36" / "kichban_tap36_19112026.md", "script_tap36.json"),
    ("36", "en", KB / "Tap36_EN" / "kichban_tap36_EN.md", "script_tap36_EN.json"),
    ("36", "ja", KB / "Tap36_JA" / "kichban_tap36_JA.md", "script_tap36_JA.json"),
    ("44", "vi", KB / "Tap44" / "kichban_tap44_19112026.md", "script_tap44.json"),
    ("44", "en", KB / "Tap44_EN" / "kichban_tap44_EN.md", "script_tap44_EN.json"),
    ("44", "ja", KB / "Tap44_JA" / "kichban_tap44_JA.md", "script_tap44_JA.json"),
]

OLD = ["script_tap36.json", "script_tap36_EN.json", "script_tap36_JA.json"]
BACKUP = HERE / "_cu" / ("t36_scripts_kinkel_{}".format(time.strftime("%Y%m%d_%H%M%S")))
BACKUP.mkdir(parents=True, exist_ok=True)

for name in OLD:
    p = HERE / name
    if p.exists():
        shutil.copy(p, BACKUP / name)
        print("sao luu:", name)
    else:
        print("khong co (bo qua):", name)

NOTE = BACKUP / "README.txt"
NOTE.write_text(
    "Sao luu cac file .work/script_tap36*.json CUA TAP 44 (Kip Kinkel / Springfield),\n"
    "do sanh doi so tap 23/11/2026 chua doi ten file .work theo.\n"
    "Noi dung goc cua Tap 44 van con trong 01_KICH_BAN/Ho_So_Toi_Pham/Tap44{,_EN,_JA}/\n"
    "va da parse lai thanh script_tap44*.json.\n",
    encoding="utf-8")

for ep, lang, md, out in JOBS:
    if not md.exists():
        print("THIEU KICH BAN:", md)
        continue
    tmp = HERE / ("_parse_tmp_{}_{}.json".format(ep, lang))
    r = subprocess.run([sys.executable, str(HERE / "parse_kichban.py"), str(md), str(tmp)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if not tmp.exists():
        print("PARSE FAIL", md.name, r.stdout[-400:], r.stderr[-400:])
        continue
    doc = json.loads(tmp.read_text(encoding="utf-8"))
    sents = [s for e in doc for s in e.get("sentences") or []]
    roles = sorted({e.get("role") for e in doc if e.get("role")})
    acts = sorted({e.get("act") for e in doc if e.get("act")})
    print("Tap{} [{}]: elements={} sentences={} first={} last={} roles={} acts={}".format(
        ep, lang, len(doc), len(sents), sents[0]["id"], sents[-1]["id"], roles, acts))
    shutil.move(str(tmp), str(HERE / out))
    print("   -> {}".format(out))

print("\nbackup:", BACKUP)
