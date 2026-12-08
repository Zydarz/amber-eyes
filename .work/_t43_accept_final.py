#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3g+M3h — CHỐT danh sách nhận take cho Tập 43 (vòng var9/var10).

Tiêu chí nhận (cả 3 điều kiện phải đồng thời):
  1. Nghe lần 1: không bị cắt giữa chừng từ  (take-check, classifier v2)
  2. Nghe lần 2: không bị cắt giữa chừng từ  (take-check, classifier v2)
  3. Probe từ đầu (M3h): từ đầu tiên của kịch bản CÓ mặt ở đầu audio —
     đo bằng ≥ 2 vòng probe, mọi vòng phải trả lời YES.

Điều kiện 3 bắt được lỗi M3e mà điều kiện 1–2 bỏ sót: khi lỗi cắt rơi đúng
ranh giới từ, model nghe vẫn thấy "đầu trọn vẹn của một từ" ⇒ báo OK.

Dùng:  python3 .work/_t43_accept_final.py <vi|en|ja> <vartag>
"""
import json
import pathlib
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
LANG = sys.argv[1] if len(sys.argv) > 1 else "ja"
VARTAG = sys.argv[2] if len(sys.argv) > 2 else "9"

tc_p = HERE / f"_t43_takecheck_{LANG}_var{VARTAG}.jsonl"
tc = {r["id"]: r for r in (json.loads(l) for l in
                           tc_p.read_text(encoding="utf-8").splitlines() if l.strip())}

# gộp mọi vòng probe của lang/vartag
probe = {}
for p in sorted(HERE.glob(f"_t43_wordprobe_{LANG}_var{VARTAG}*.jsonl")):
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        probe.setdefault(r["id"], []).append((p.name, r.get("has_word", "")))

acc, rej = [], []
detail = []
for sid, r in tc.items():
    listen_ok = (r.get("v1") == "OK" and r.get("v2") == "OK")
    rounds = probe.get(sid, [])
    yes_rounds = [n for n, h in rounds if h == "YES"]
    probe_ok = len(rounds) >= 2 and len(yes_rounds) == len(rounds)
    ok = listen_ok and probe_ok
    (acc if ok else rej).append(sid)
    detail.append({"id": sid, "listen": f"{r.get('v1')}/{r.get('v2')}", "listen_ok": listen_ok,
                   "probe": [h for _, h in rounds], "probe_ok": probe_ok, "accept": ok})

out = HERE / f"_t43_accept_final_{LANG}_var{VARTAG}.json"
out.write_text(json.dumps(detail, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE / f"_t43_accept_{LANG}_var{VARTAG}.txt").write_text(
    "\n".join(sorted(acc)) + ("\n" if acc else ""), encoding="utf-8")
(HERE / f"_t43_var10_{LANG}.txt").write_text(
    "\n".join(sorted(rej)) + ("\n" if rej else ""), encoding="utf-8")

print(f"[{LANG}/var{VARTAG}] nghe 2 lần OK: {sum(1 for d in detail if d['listen_ok'])}"
      f" · probe ≥2 vòng đều YES: {sum(1 for d in detail if d['probe_ok'])}")
print(f"[{LANG}/var{VARTAG}] probe rounds: {dict(Counter(tuple(d['probe']) for d in detail))}")
print(f"[{LANG}/var{VARTAG}] NHẬN {len(acc)}/{len(detail)} → _t43_accept_{LANG}_var{VARTAG}.txt")
print(f"[{LANG}/var{VARTAG}] VÒNG 2: {len(rej)} câu → _t43_var10_{LANG}.txt")
