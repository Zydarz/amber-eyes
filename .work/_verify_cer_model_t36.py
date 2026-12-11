#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A15 — kiểm chứng câu nghi ngờ lỗi bằng Whisper MẠNH HƠN (medium/large-v3).

Mục đích: phân biệt "audio hỏng" với "Whisper base trượt".
  - audio HỎNG  ⇒ base VÀ medium đều nghe thiếu ⇒ phải sinh lại (REGEN)
  - audio TỐT  ⇒ base trượt, medium nghe đủ ⇒ KHÔNG sinh lại (A15: CER VI là cận trên)

    /Users/duonganhhai/ai/.venv/bin/python .work/_verify_cer_model_t36.py vi <ids.txt>
"""
import json
import os
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

LANG = sys.argv[1] if len(sys.argv) > 1 else "vi"
ids_file = sys.argv[2] if len(sys.argv) > 2 else None
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
ASR_LANG = {"vi": "vi", "en": "en", "ja": "ja"}[LANG]
if LANG == "vi":
    import vi_cer as CER_MOD
elif LANG == "en":
    import en_cer as CER_MOD
else:
    import ja_cer as CER_MOD

DIR = HERE / f"audio_s_higgs{SUF}_t36"
man = json.loads((DIR / "higgs_manifest.json").read_text(encoding="utf-8"))
ids = ([l.strip() for l in pathlib.Path(ids_file).read_text(encoding="utf-8").splitlines() if l.strip()]
       if ids_file else list(man.keys()))

import whisper_fast as whisper
base = whisper.load_model("base", device="cpu")
med = whisper.load_model("medium", device="cpu")

out = []
for sid in ids:
    v = man.get(sid)
    if not v:
        continue
    p = DIR / v["file"]
    if not p.exists():
        continue
    a = base.transcribe(str(p), language=ASR_LANG)["text"].strip()
    m = med.transcribe(str(p), language=ASR_LANG)["text"].strip()
    row = {"id": sid, "role": v["role"], "text": v["text"],
           "cer_base": CER_MOD.cer_pair(v["text"], a),
           "cer_medium": CER_MOD.cer_pair(v["text"], m),
           "asr_base": a, "asr_medium": m}
    out.append(row)
    print(f"{sid:9s} {v['role']:2s} base {row['cer_base']*100:6.2f}%  medium {row['cer_medium']*100:6.2f}%", flush=True)
    print(f"    goc    : {v['text'][:100]}")
    print(f"    medium : {m[:100]}")

p = HERE / f"_verify_cer_{LANG}_t36.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"\nSaved: {p}")
bad = [r for r in out if r["cer_medium"] > 0.15]
print(f"Còn vượt ngưỡng 15% với medium: {len(bad)} câu -> {[r['id'] for r in bad]}")
