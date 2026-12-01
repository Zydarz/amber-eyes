# -*- coding: utf-8 -*-
"""ASR theo cửa sổ ngắn (H30) cho master Tập 27. py -3 _asr_win_t27.py vi|en|ja"""
import sys, json, subprocess, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]; W = ROOT/".work"
lang = sys.argv[1]
mp = {"vi":"Tap27/xuat_ban/Tap27_master.mp3","en":"Tap27_EN/xuat_ban/Tap27_EN_master.mp3","ja":"Tap27_JA/xuat_ban/Tap27_JA_master.mp3"}[lang]
FF = W/"ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe"
raw = subprocess.run([str(FF),"-v","error","-i",str(ROOT/"02_SAN_XUAT/Ho_So_Toi_Pham"/mp),"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout
a = np.frombuffer(raw,dtype=np.float32); SR=16000; dur=len(a)/SR
print(lang,"dur",dur,flush=True)
from faster_whisper import WhisperModel
m = WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=8)
WIN,OV=20.5,4.0
starts=[]; t=20.0
while t+WIN<dur: starts.append(t); t+=WIN-OV
starts.append(max(0.0,dur-WIN))
out=[]; t0=time.time()
for i,s in enumerate(starts):
    seg=a[int(s*SR):int((s+WIN)*SR)]
    it,_=m.transcribe(seg,language=lang,word_timestamps=True,vad_filter=False,condition_on_previous_text=False,beam_size=3)
    for sg in it:
        for w in (sg.words or []):
            out.append({"w":w.word,"s":round(s+w.start,3),"e":round(s+w.end,3),"win":i})
    if i%5==0: print(f"[{i+1}/{len(starts)}] {time.time()-t0:.0f}s words={len(out)}",flush=True)
json.dump({"dur":dur,"words":out},open(W/f"_t27/asr_words_{lang}.json","w",encoding="utf-8"),ensure_ascii=False)
print("DONE",len(out),flush=True)
