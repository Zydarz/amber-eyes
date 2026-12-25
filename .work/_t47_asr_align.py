# -*- coding: utf-8 -*-
"""Căn lại mốc câu Tập 46 EN/JA theo ASR cục bộ (faster-whisper, cửa sổ 20,5 s, overlap 4 s — H30).
ASR -> luồng ký tự có thời gian -> SequenceMatcher với luồng ký tự kịch bản -> mốc đầu/cuối từng câu.
Ghi .work/_t47_asr_<lang>.json (từ có mốc) và .work/_t47_align_<lang>.json (mốc câu mới)."""
import json, re, subprocess, sys, unicodedata, difflib
import numpy as np
from pathlib import Path
from faster_whisper import WhisperModel
lg, model_name = sys.argv[1], sys.argv[2]
ROOT = Path(__file__).resolve().parents[1]; W = ROOT/'.work'
FF = str(W/'ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe')
M = {'en': ('Tap47_EN/xuat_ban/Tap47_EN_master.wav', 'timeline_s_EN_t47.json'), 'ja': ('Tap47_JA/xuat_ban/Tap47_JA_master.wav', 'timeline_s_JA_t47.json')}[lg]
raw = subprocess.run([FF,'-v','error','-i',str(ROOT/'02_SAN_XUAT/Ho_So_Toi_Pham'/M[0]),'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout
x = np.frombuffer(raw, dtype='<f4'); sr = 16000; T = len(x)/sr
cache = W/f'_t47_asr_{lg}.json'
if cache.exists():
    words = json.load(open(cache, encoding='utf-8'))
else:
    model = WhisperModel(model_name, device='cpu', compute_type='int8')
    WIN, OV = 20.5, 4.0
    starts = list(np.arange(0, max(T-WIN, 0), WIN-OV)) + [max(T-WIN, 0)]
    words = []
    for k, s0 in enumerate(starts):
        seg = x[int(s0*sr):int((s0+WIN)*sr)]
        lo = s0 + (OV/2 if k > 0 else 0); hi = s0 + WIN - (OV/2 if k < len(starts)-1 else 0)
        if k == len(starts)-1: hi = T+1
        if k > 0 and k == len(starts)-1: lo = max(lo, words[-1]['e'] if words else lo)
        segs, _ = model.transcribe(seg, language=lg, word_timestamps=True, condition_on_previous_text=False, beam_size=1, vad_filter=False)
        for sg in segs:
            for w in sg.words or []:
                a = s0 + w.start
                if lo <= a < hi and not (words and a < words[-1]['s'] - 0.01 and False):
                    words.append({'w': w.word, 's': round(a, 3), 'e': round(s0 + w.end, 3)})
        print(f'[{lg}] win {k+1}/{len(starts)} words {len(words)}', flush=True)
    json.dump(words, open(cache, 'w', encoding='utf-8'), ensure_ascii=False)

def norm(t):
    t = unicodedata.normalize('NFKC', t).lower()
    return ''.join(c for c in t if c.isalnum())
tl = json.load(open(W/M[1], encoding='utf-8'))['items']
sc, sidx = [], []
for i, it in enumerate(tl):
    for c in norm(it['text']): sc.append(c); sidx.append(i)
ac, at = [], []
for w in words:
    n = norm(w['w'])
    for k, c in enumerate(n):
        ac.append(c); at.append(w['s'] + (w['e']-w['s'])*k/max(len(n), 1))
sm = difflib.SequenceMatcher(None, sc, ac, autojunk=False)
first, last = {}, {}
for a, b, n in sm.get_matching_blocks():
    if n < 3: continue
    for k in range(n):
        i = sidx[a+k]; t = at[b+k]
        first.setdefault(i, t); last[i] = t
res = {}
for i, it in enumerate(tl):
    if i in first:
        res[it['id']] = {'start': round(first[i], 3), 'end': round(last[i], 3), 'old': [it['start'], it['end']]}
json.dump(res, open(W/f'_t47_align_{lg}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
d = [abs(v['start']-v['old'][0]) for v in res.values()]
print(f'[{lg}] căn được {len(res)}/{len(tl)} câu · |Δstart| median {np.median(d):.2f} s · >0.6 s: {sum(1 for v in d if v>0.6)}')
