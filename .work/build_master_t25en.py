#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os
import sys
import json
import time
import subprocess
import wave
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
sys.path.insert(0, str(WORK))

os.environ["AE_EP"] = "25"
os.environ["AE_LANG"] = "en"
os.environ["AE_AUDIO_DIR"] = "audio_s_higgs_EN_t25"

import edition as ED

AUDIO_OUT = WORK / "audio_s_higgs_EN_t25"
OUT_DIR = ROOT / "02_SAN_XUAT" / "Tap25_EN" / "xuat_ban"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Also ensure Ho_So_Toi_Pham/Tap25_EN/xuat_ban gets copies if needed
HSTP_OUT = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / "Tap25_EN" / "xuat_ban"
HSTP_OUT.mkdir(parents=True, exist_ok=True)

print("=== BUILDING MASTER AUDIO FOR TAP 25 EN ===")
print(f"Audio source: {AUDIO_OUT}")
print(f"Output dir:   {OUT_DIR}")

# 1. Load manifest and script
man_p = AUDIO_OUT / "higgs_manifest.json"
man = json.loads(man_p.read_text(encoding="utf-8"))
script = json.loads((WORK / "script_tap25_EN.json").read_text(encoding="utf-8"))

def fname(sid):
    p = sid.split(".")
    q = p[1].split("#")
    return f"s{p[0]}_{q[0]}_{int(q[1]):02d}.wav"

def get_dur(p):
    with wave.open(str(p), "rb") as w:
        return w.getnframes() / w.getframerate()

durs = {sid: get_dur(AUDIO_OUT / fname(sid)) for sid in man}

FIRST_VOICE = 23.0
GAP_SENT, GAP_Q, GAP_SPEAKER, GAP_ACT, MAX_PAUSE = 0.35, 0.60, 0.70, 2.0, 2.5

PAUSE_AFTER = (json.loads(ED.ACTING.read_text(encoding="utf-8")).get("_pause_after", {})
               if ED.ACTING and ED.ACTING.exists() else {})

t = FIRST_VOICE
items_tl, markers = [], [{"type": "INTRO", "start": 0.0, "end": 22.41}]
acts = {}
cur_act = None
pending = None

for e in script:
    act = e["act"]
    if cur_act is not None and act != cur_act:
        markers.append({"type": "ACT", "act": act, "start": round(t, 3), "end": round(t + GAP_ACT, 3)})
        t += GAP_ACT
        pending = None
    if act not in acts:
        acts[act] = [t, t]
    cur_act = act
    if e["kind"] == "NGHI":
        sec = min(e["sec"], MAX_PAUSE)
        markers.append({"type": "NGHI", "id": e["id"], "start": round(t, 3), "end": round(t + sec, 3), "desc": e.get("desc", "")})
        t += sec
        pending = None
    elif e["kind"] in ("SFX", "BGM"):
        markers.append({"type": e["kind"], "id": e["id"], "at": round(t, 3), "desc": e.get("desc", "")})
    else:
        role = man[e["sentences"][0]["id"]]["role"]
        if pending:
            g = GAP_SPEAKER if pending[0] != role else GAP_SENT
            if pending[1].rstrip("”\" ").endswith("?"):
                g = max(g, GAP_Q)
            t += g
        for k, s in enumerate(e["sentences"]):
            d = durs[s["id"]]
            disp = s["text"]
            items_tl.append({"id": s["id"], "element": e["id"], "act": act, "role": role,
                             "start": round(t, 3), "end": round(t + d, 3), "text": disp})
            t += d
            t += PAUSE_AFTER.get(s["id"], 0.0)
            if k < len(e["sentences"]) - 1:
                t += GAP_Q if s["text"].rstrip("”\" ").endswith("?") else GAP_SENT
        pending = (role, e["sentences"][-1]["text"])
    acts[act][1] = t

end_voice = t
total = end_voice + 1.0 + 5.0 + 3.0

timeline_out = {
    "total": round(total, 3),
    "intro": 22.41,
    "items": items_tl,
    "markers": markers,
    "acts": {str(k): [round(a, 3), round(b, 3)] for k, (a, b) in acts.items()}
}

tl_path = ED.w("timeline_s.json")
tl_path.write_text(json.dumps(timeline_out, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Saved timeline to {tl_path} (total={total:.1f}s)", flush=True)

# Also save to timeline_s_EN_t25.json for backup/direct access
(WORK / "timeline_s_EN_t25.json").write_text(json.dumps(timeline_out, ensure_ascii=False, indent=1), encoding="utf-8")

# 2. Build Master Audio using build_audio3.py
env = os.environ.copy()
env["AE_EP"] = "25"
env["AE_LANG"] = "en"
env["AE_AUDIO_DIR"] = "audio_s_higgs_EN_t25"

print("\nRunning build_audio3.py...", flush=True)
res = subprocess.run([sys.executable, str(WORK / "build_audio3.py")], env=env)
if res.returncode != 0:
    print("!! build_audio3.py failed with return code:", res.returncode)
    sys.exit(1)

# Run pause gate check post-mix (Rule A13)
print("\nRunning qc_pause_gate.py post-mix...", flush=True)
subprocess.run([sys.executable, str(WORK / "qc_pause_gate.py")], env=env, check=True)

# Generate and sync subtitles
print("\nGenerating subtitles with subtitles.py...", flush=True)
subprocess.run([sys.executable, str(WORK / "subtitles.py")], env=env, check=True)
print("Subtitles generated successfully.", flush=True)

# Verify deliverables and copy master WAV
# Notice ED.OUT_DIR is 02_SAN_XUAT/Ho_So_Toi_Pham/Tap25_EN/xuat_ban or 02_SAN_XUAT/Tap25_EN/xuat_ban
master_mp3_built = ED.OUT_DIR / "Tap25_EN_master.mp3"
master_wav_built = WORK / "audio_master_EN_t25.wav"
if not master_wav_built.exists():
    master_wav_built = WORK / "audio_master.wav"

# Copy files to both OUT_DIR locations for maximum reliability
for target_dir in [OUT_DIR, HSTP_OUT]:
    target_dir.mkdir(parents=True, exist_ok=True)
    if master_mp3_built.exists() and (target_dir / "Tap25_EN_master.mp3") != master_mp3_built:
        shutil.copy2(str(master_mp3_built), str(target_dir / "Tap25_EN_master.mp3"))
    if master_wav_built.exists():
        shutil.copy2(str(master_wav_built), str(target_dir / "Tap25_EN_master.wav"))
    srt_built = ED.OUT_DIR / "Tap25_EN.srt"
    if srt_built.exists() and (target_dir / "Tap25_EN.srt") != srt_built:
        shutil.copy2(str(srt_built), str(target_dir / "Tap25_EN.srt"))

print(f"\nFinal Master Audio files:")
print(f"  Master MP3: {OUT_DIR / 'Tap25_EN_master.mp3'} ({os.path.getsize(OUT_DIR / 'Tap25_EN_master.mp3') / 1e6:.2f} MB)")
if (OUT_DIR / "Tap25_EN_master.wav").exists():
    print(f"  Master WAV: {OUT_DIR / 'Tap25_EN_master.wav'} ({os.path.getsize(OUT_DIR / 'Tap25_EN_master.wav') / 1e6:.2f} MB)")

print("\n=== TAP 25 EN REBUILD COMPLETED SUCCESSFULLY ===")
