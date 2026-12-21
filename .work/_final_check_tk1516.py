# -*- coding: utf-8 -*-
"""Kiem tra cuoi: 36 master TikTok (TK15/TK16 x 3 ngon ngu) + file bao cao."""
import pathlib
import sys
import wave

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"

print(f"{'Tap':10s} {'Clip':6s} {'wav':>7s} {'mp3':>7s} {'dur_s':>8s} {'khoa':>6s} {'sr':>6s}")
ok = True
for ep in ("15", "16"):
    for suf in ("", "_EN", "_JA"):
        folder = TIK / ("Tap" + ep + suf)
        for cid in ("TK1", "TK2", "TK3", "TK4", "TK5", "TK6"):
            w = folder / f"master_audio_{cid}.wav"
            m = folder / f"master_audio_{cid}.mp3"
            if not w.exists() or not m.exists():
                print(f"Tap{ep}{suf:4s} {cid:6s}  THIEU  {w.exists()} {m.exists()}")
                ok = False
                continue
            with wave.open(str(w), "rb") as f:
                dur = f.getnframes() / f.getframerate()
                sr = f.getframerate()
                ch = f.getnchannels()
            flag = "" if 45 <= dur <= 95 else "  <-- ngoài 45-95s"
            print(f"Tap{ep}{suf:4s} {cid:6s} {w.stat().st_size/1e6:7.2f} {m.stat().st_size/1e6:7.2f} "
                  f"{dur:8.2f} {ch:6d} {sr:6d}{flag}")

print("\n--- file bao cao ---")
for p in [TIK / "BAO_CAO_AUDIO_TK15_3NN.md", TIK / "BAO_CAO_AUDIO_TK16_3NN.md",
          TIK / "BaoCao_QC_TK15_3NN.json", TIK / "BaoCao_QC_TK16_3NN.json"]:
    print(f"  {'OK ' if p.exists() else 'THIEU'} {p.name}")
for ep in ("15", "16"):
    for suf, lg in (("", "VI"), ("_EN", "EN"), ("_JA", "JA")):
        p = TIK / ("Tap" + ep + suf) / f"CanNghe_TK{ep}_{lg}.md"
        print(f"  {'OK ' if p.exists() else 'THIEU'} {p.relative_to(TIK)}")
print("\nKET QUA:", "DU" if ok else "THIEU FILE")
