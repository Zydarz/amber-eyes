#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra bàn giao Tập 36: master VI/EN/JA + T20 (timeline.total = mp3 ± 0,05 s).

    /Users/duonganhhai/ai/.venv/bin/python .work/_final_check_t36.py
"""
import json
import pathlib
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".work"))

ok_all = True
for lg, suf in (("vi", ""), ("en", "_EN"), ("ja", "_JA")):
    # Đường dẫn tính trực tiếp theo hậu tố (KHÔNG dùng edition.w() — module đó cache SUF
    # theo AE_LANG lúc import nên sẽ luôn trỏ về timeline của ngôn ngữ đầu tiên).
    tl = ROOT / ".work" / f"timeline_s{suf}_t36.json"
    out = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / f"Tap36{suf}" / "xuat_ban"
    mp3 = out / f"Tap36{suf}_master.mp3"
    wav = out / f"Tap36{suf}_master.wav"
    srt = out / f"Tap36{suf}.srt"
    can = out / f"CanNghe_Tap36{suf}_higgs.md"
    print(f"=== {lg.upper()} ===")
    if not tl.exists():
        print("  THIẾU timeline:", tl.name); ok_all = False; continue
    total = json.loads(tl.read_text(encoding="utf-8"))["total"]
    for f in (mp3, wav, srt, can):
        print(f"  {'OK ' if f.exists() else 'THIẾU'} {f.name}"
              + (f" · {f.stat().st_size/1e6:.1f} MB" if f.exists() and f.suffix != '.md' else ""))
        ok_all &= f.exists()
    if mp3.exists():
        dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                              "-of", "csv=p=0", str(mp3)], capture_output=True, text=True).stdout.strip()
        d = float(dur)
        delta = abs(d - total)
        good = delta <= 0.05
        ok_all &= good
        print(f"  T20: timeline {total:.3f}s vs mp3 {d:.3f}s · lệch {delta:.3f}s "
              f"{'ĐẠT' if good else 'TRƯỢT (>0,05s)'}")
    n_sent = len(json.loads((ROOT / '.work' / f"tts_manifest{suf}_t36.json").read_text(encoding="utf-8"))) \
        if (ROOT / '.work' / f"tts_manifest{suf}_t36.json").exists() else 0
    print(f"  manifest: {n_sent} câu")
    ok_all &= (n_sent == 237)
print()
print("KẾT QUẢ:", "ĐẠT — đủ 3 ngôn ngữ" if ok_all else "TRƯỢT — xem dòng THIẾU/TRƯỢT ở trên")
