# -*- coding: utf-8 -*-
"""Sinh manifest TTS + payload Higgs cho Tap 36 (VI/EN/JA) — KHÔNG gọi TTS.

- manifest: tts_manifest_t36.json / tts_manifest_EN_t36.json / tts_manifest_JA_t36.json
  (dùng tts_sentences.plan_items() — cùng logic bộ đọc MiniMax, chỉ KHÔNG gọi API)
- payload : .work/kaggle_higgs/higgs_payload_t36.json / _EN_ / _JA_  (đầu vào Higgs)
"""
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = 'D:/TEST/Gax/amber-eyes'
WORK = f'{ROOT}/.work'
PY = sys.executable

SNIP = r'''
import json, sys, pathlib
sys.path.insert(0, r"{work}")
sys.stdout.reconfigure(encoding="utf-8")
import edition as ED
import tts_sentences as TS
items = TS.plan_items()
out = ED.w("tts_manifest.json")
out.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
print("  manifest ->", out.name, len(items), "cau")
import higgs_paths as P
import export_higgs_payload as EH
new = EH.build()
P.PAYLOAD_SRC.parent.mkdir(parents=True, exist_ok=True)
P.PAYLOAD_SRC.write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding="utf-8")
print("  payload  ->", P.PAYLOAD_SRC.name, len(new["items"]), "cau")
'''


def run(lang):
    env = dict(os.environ)
    env['AE_EP'] = '36'
    env['AE_LANG'] = lang
    env['PYTHONPATH'] = WORK
    code = SNIP.format(work=WORK)
    print(f'--- {lang} ---')
    r = subprocess.run([PY, '-c', code], env=env, capture_output=True, text=True,
                       encoding='utf-8', errors='replace', cwd=ROOT)
    print(r.stdout.strip())
    if r.returncode != 0:
        print('!! stderr:', r.stderr[-2000:])
        raise SystemExit(1)


for l in ('vi', 'en', 'ja'):
    run(l)

# --- doi chieu: 3 manifest phai cung 237 id ---
ids = {}
for l, suf in (('vi', ''), ('en', '_EN'), ('ja', '_JA')):
    d = json.load(open(f'{WORK}/tts_manifest{suf}_t36.json', encoding='utf-8'))
    ids[l] = [x['id'] for x in d]
    print(f'{l}: {len(d)} items · id trung lap: {len(ids[l]) - len(set(ids[l]))}')
print('VI==EN ids:', ids['vi'] == ids['en'], '| VI==JA ids:', ids['vi'] == ids['ja'])
