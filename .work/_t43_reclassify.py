#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3g — phân loại LẠI take-check bằng bộ nhận diện v2 (KHÔNG nghe lại).

Bối cảnh 08/12/2026: bộ nhận diện v1 quá hẹp ⇒ 42/89 take JA bị gán UNKNOWN
dù cả 2 lần nghe đều nói rõ "語の先頭できちんと始まっています" ⇒ tốn 75 câu
sinh lại vô ích. v2 dùng bằng chứng ngữ nghĩa + phủ định + căn chỉnh chép
nguyên văn với kịch bản.

Dữ liệu đầu vào (2 lần nghe độc lập đã thu) giữ nguyên ⇒ đây là SỬA CÁCH
ĐỌC KẾT LUẬN, không phải đổi tiêu chí: vẫn giữ luật "2 lần đều OK mới nhận".

Dùng:  python3 .work/_t43_reclassify.py <vi|en|ja> <vartag>
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _t43_headcheck import classify_crop  # noqa: E402

LANG = sys.argv[1] if len(sys.argv) > 1 else "ja"
VARTAG = sys.argv[2] if len(sys.argv) > 2 else "9"
TAG = {"vi": "t43", "en": "EN_t43", "ja": "JA_t43"}[LANG]

src = HERE / f"_t43_takecheck_{LANG}_var{VARTAG}.jsonl"
cer_p = HERE / f"higgs_cer_rows_{TAG}.json"
cer = {r["id"]: r for r in json.loads(cer_p.read_text(encoding="utf-8"))}

rows = [json.loads(l) for l in src.read_text(encoding="utf-8").splitlines() if l.strip()]
out = []
acc = []
for r in rows:
    ref = cer.get(r["id"], {}).get("text", "")
    v1 = classify_crop(r.get("desc", ""), ref, LANG)
    v2 = classify_crop(r.get("desc2", ""), ref, LANG)
    ok = (v1 == "OK" and v2 == "OK")
    out.append({"id": r["id"], "v1": v1, "v2": v2, "accept": ok,
                "v1_old": r.get("v1"), "v2_old": r.get("v2"),
                "desc": r.get("desc", ""), "desc2": r.get("desc2", "")})
    if ok:
        acc.append(r["id"])

src.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n",
               encoding="utf-8")
acc_p = HERE / f"_t43_accept_{LANG}_var{VARTAG}.txt"
acc_p.write_text("\n".join(sorted(acc)) + ("\n" if acc else ""), encoding="utf-8")

from collections import Counter  # noqa: E402
print(f"[{LANG}/var{VARTAG}] v1 cũ: {dict(Counter((r['v1_old'], r['v2_old']) for r in out))}")
print(f"[{LANG}/var{VARTAG}] v2 mới: {dict(Counter((r['v1'], r['v2']) for r in out))}")
print(f"[{LANG}/var{VARTAG}] nhận (2 lần đều OK): {len(acc)}/{len(out)} → {acc_p.name}")
