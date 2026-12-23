# -*- coding: utf-8 -*-
import json
from pathlib import Path

ROOT = Path(r"D:/TEST/Gax/amber-eyes")
TIK = ROOT / "02_SAN_XUAT/TIKTOK"
LANGS = {
    "VI": TIK / "Tap13",
    "EN": TIK / "Tap13_EN",
    "JA": TIK / "Tap13_JA",
}
QC = TIK / "Tap13/QC_NEN_9x16"
BG_ASSETS = ROOT / "assets/bg"

all_bgs = set()
for lang, d in LANGS.items():
    spec = json.loads((d / "SPEC_AUDIO_CLIP_TAP13.json").read_text(encoding="utf-8-sig"))
    clips = spec["clips"]
    print(f"== {lang}: {len(clips)} clips")
    for cid in ["TK1", "TK2", "TK3", "TK4", "TK5", "TK6"]:
        c = clips[cid]
        lines = c["lines"]
        for l in lines:
            all_bgs.add(l["bg"])
        audio = d / f"master_audio_{cid}.mp3"
        body = d / f"TK{cid[2:]}_video.mp4"
        print(f"  {cid}: lines={len(lines)} est={c.get('total_est_duration_s')} bgm={c['bgm']} audio={audio.exists()} video={body.exists()}")

print("unique t13 bgs:", len(all_bgs))
print("qc tk13 files:", len(list(QC.glob('tk13_*.png'))))
missing_assets = sorted("tk13_" + b[4:] for b in all_bgs if not (BG_ASSETS / ("tk13_" + b[4:] + ".png")).exists())
print("missing assets/bg:", len(missing_assets), missing_assets[:5])
missing_qc = sorted("tk13_" + b[4:] for b in all_bgs if not (QC / ("tk13_" + b[4:] + ".png")).exists())
print("missing QC:", missing_qc)
for name in ["assets/bgm/bgm_cello_sad.mp3", "assets/bgm/bgm_ambient_deep.mp3", "assets/bgm/bgm_piano_minimal.mp3", "assets/bgm/bgm_violin_heart.mp3", "assets/bgm/bgm_piano_warm.mp3", "assets/brand/watermark.png"]:
    p = ROOT / name
    print(name, p.exists(), p.stat().st_size if p.exists() else 0)
