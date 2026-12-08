#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cổng G9 (AGENTS.md G9 + G14) — tách bạch cao độ giữa các VAI NÓI LIỀN NHAU.

Cách đo (đúng ý G14):
  1. F0 trung vị TỪNG VAI — đo TRÊN BẢN ĐỌC (audio Higgs đã sinh), KHÔNG đo trên giọng mẫu.
  2. Dựng CHUỖI VAI theo thứ tự câu trong tập (bỏ lặp vai liền nhau trong cùng element).
  3. Liệt kê MỌI CẶP VAI LIỀN KỀ ⇒ khoảng cách = |12 × log2(F0_2 / F0_1)| (nửa cung).
     Ngưỡng ĐẠT: >= 4.0 nửa cung cho MỌI cặp (kể cả khác giới).
     Cặp CÙNG GIỚI là mối đáng lo nhất (G9 gốc: "hai giọng cùng giới cách nhau >= 4 nửa cung").

  AE_EP=43 AE_LANG=vi python3 .work/qc_g9_t43.py
Exit 1 khi có cặp trượt.
"""
import json
import os
import sys
import pathlib
import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import edition as ED  # noqa: E402

LANG = os.environ.get("AE_LANG", "vi").strip().lower()
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
GENDER = {"H": "M", "D": "M", "C": "F", "N1": "F", "N2": "F"}
THRESH = 4.0

AUDIO_DIR = HERE / f"audio_s_higgs{SUF}_t43"
MAN = AUDIO_DIR / "higgs_manifest.json"

print(f"Tập {ED.EPN} · {LANG}")
if not MAN.exists():
    print(f"✗ chưa có manifest {MAN}")
    sys.exit(1)

man = json.loads(MAN.read_text(encoding="utf-8"))
script = json.loads(ED.SCRIPT_JSON.read_text(encoding="utf-8"))
n_map = ED.N_ELEMENT

# F0 trung vị theo vai (đo trên audio đã sinh)
role_f0 = {}
for sid, v in man.items():
    f = v.get("f0", 0.0)
    if f and f > 0:
        role_f0.setdefault(v["role"], []).append(f)
medians = {r: float(np.median(v)) for r, v in role_f0.items()}

print("\n--- F0 trung vị theo vai (đo trên bản đọc) ---")
for r, m in sorted(medians.items(), key=lambda x: x[1]):
    print(f"  {r:2s} ({GENDER.get(r,'?')}): {m:6.1f} Hz   n={len(role_f0[r])}")

# Chuỗi vai theo thứ tự tập (bỏ lặp vai liền nhau)
seq = []
for e in script:
    if e.get("kind") != "LOI":
        continue
    r = n_map.get(e["id"], e["role"])
    if not seq or seq[-1][0] != r:
        seq.append((r, e["id"]))
print(f"\nChuỗi vai ({len(seq)} lượt): {' -> '.join(r for r, _ in seq)}")

print("\n--- Cặp vai nói liền kề (G9/G14) ---")
rows, fails = [], []
for (r1, e1), (r2, e2) in zip(seq, seq[1:]):
    if r1 not in medians or r2 not in medians:
        continue
    nc = abs(12.0 * np.log2(medians[r2] / medians[r1]))
    same = GENDER.get(r1) == GENDER.get(r2)
    ok = nc >= THRESH
    rows.append({"from": r1, "to": r2, "from_el": e1, "to_el": e2,
                 "semitones": round(float(nc), 2), "same_gender": same, "pass": bool(ok)})
    if not ok:
        fails.append(rows[-1])
    mark = "ĐẠT" if ok else "TRƯỢT"
    print(f"  {r1}->{r2} ({e1}->{e2}) {'CÙNG GIỚI' if same else 'khác giới'}: "
          f"{nc:5.2f} nc  {mark}")

n_same = sum(1 for r in rows if r["same_gender"])
n_same_fail = sum(1 for r in rows if r["same_gender"] and not r["pass"])
print(f"\nG9: {len(rows)-len(fails)}/{len(rows)} cặp đạt (>= {THRESH} nc) · "
      f"cùng giới {n_same-n_same_fail}/{n_same}")

out = HERE / f"_qc_g9_t43_{LANG}.json"
out.write_text(json.dumps({"episode": "43", "lang": LANG, "f0_medians": {k: round(v, 1) for k, v in medians.items()},
                           "role_sequence": [{"role": r, "element": e} for r, e in seq],
                           "pairs": rows, "failures": fails}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Saved: {out}")

if fails:
    print("\n✗ CÓ CẶP TRƯỢT G9:")
    for f in fails:
        print(f"   {f['from']}->{f['to']} ({f['from_el']}->{f['to_el']}): {f['semitones']} nc"
              f"{'  [CÙNG GIỚI]' if f['same_gender'] else ''}")
    sys.exit(1)
print("\nĐẠT")
