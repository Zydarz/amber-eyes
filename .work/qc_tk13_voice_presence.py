#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cổng "không mất giọng" cho TikTok Tập 13 — kiểm trên VOICE STEM (bản không nhạc nền, H31).

Đo trên stem chứ không trên master: nhạc nền/ambience che khoảng câm ⇒ cổng trên master luôn
xanh dù audio thật mất (bài học A14, Tập 10 EN).

Vì builder đặt từng câu vào đúng mốc cộng dồn (đệm 0,20 s đầu + Σ(dur + pause_after)), ta biết
CHÍNH XÁC cửa sổ thời gian của từng câu ⇒ kiểm được từng câu một:

  ① mỗi câu: tỉ lệ khung CÓ giọng trong cửa sổ của nó ≥ 0,45 (M3b đo được ~0,70 mỗi file)
  ② khoảng không có giọng dài nhất trong thân ≤ 0,75 × thời lượng câu NGẮN NHẤT
     (mất trọn 1 câu ⇒ hở ≥ thời lượng câu đó + 2 khoảng nghỉ ⇒ luôn vượt ngưỡng này)

    /Users/duonganhhai/ai/.venv/bin/python .work/qc_tk13_voice_presence.py
"""
import json
import pathlib
import subprocess
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 48000
HEAD, TAIL = 0.20, 0.90
LANG = {
    "vi": ("Tap13", HERE / "audio_s_tk_t13_vi"),
    "en": ("Tap13_EN", HERE / "audio_s_tk_t13_en"),
    "ja": ("Tap13_JA", HERE / "audio_s_tk_t13_ja"),
}


def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ar", str(SR), "-ac", "1",
                        "-f", "s16le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768.0


def main():
    fails = []
    for lang, (folder, audio_dir) in LANG.items():
        man = json.loads((audio_dir / f"manifest_tk_t13_{lang}.json").read_text(encoding="utf-8"))
        print(f"\n=== {lang.upper()} ({folder})")
        for tk in range(1, 7):
            cid = f"TK{tk}"
            stem = ROOT / "02_SAN_XUAT/TIKTOK" / folder / f"{cid}_voice_stem.mp3"
            if not stem.exists():
                print(f"  {cid}: THIẾU stem")
                fails.append((lang, cid, "missing stem"))
                continue
            x = load(stem)
            dur = len(x) / SR
            hop = int(0.02 * SR)
            n = len(x) // hop
            rms = np.sqrt(np.array([np.mean(x[i * hop:(i + 1) * hop] ** 2) for i in range(n)]) + 1e-12)
            voiced = (20 * np.log10(rms)) > -45.0

            lines = [it for it in man if it["clip"] == cid]
            # cửa sổ từng câu theo đúng công thức của builder
            t = HEAD
            windows = []
            for it in lines:
                windows.append((it["id"], t, t + it["dur"]))
                t += it["dur"] + it["pause_after"]

            thin = []
            for sid, a, b in windows:
                i0, i1 = int(a / 0.02), min(int(b / 0.02), n)
                if i1 <= i0:
                    thin.append((sid, 0.0))
                    continue
                frac = float(voiced[i0:i1].mean())
                if frac < 0.45:
                    thin.append((sid, round(frac, 2)))

            i0 = int(HEAD / 0.02)
            i1 = n - int(TAIL / 0.02)
            longest, cur = 0, 0
            for v in voiced[i0:i1]:
                cur = cur + 1 if not v else 0
                longest = max(longest, cur)
            gap = longest * 0.02
            limit = 0.75 * min(it["dur"] for it in lines)
            ok = not thin and gap <= limit
            if not ok:
                fails.append((lang, cid, f"gap={gap:.2f}s/{limit:.2f}s thin={thin}"))
            print(f"  {cid} {'OK  ' if ok else 'FAIL'} dur={dur:6.2f}s · {len(lines)} câu · "
                  f"khoảng lặng dài nhất {gap:.2f}s (ngưỡng {limit:.2f}s)"
                  + ("" if not thin else f" · câu thiếu giọng: {thin}"))

    print("\n" + "=" * 70)
    if fails:
        print(f"CỔNG KHÔNG MẤT GIỌNG: TRƯỢT — {fails}")
        return 1
    print("CỔNG KHÔNG MẤT GIỌNG: ĐẠT (18/18 clip · 50 câu/ngôn ngữ đều có giọng)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
