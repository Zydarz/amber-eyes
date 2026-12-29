#!/usr/bin/env python3
"""Cổng tiếng xè trong nhạc nền theo hồi (Tập 54, 26/12/2026): đo từng 0,5 s của mỗi file `bed`,
TRƯỢT nếu năng lượng 3–12 kHz vượt −15 dB so với mức nhạc. Dùng: AE_EP=XX python3 .work/qc_bed_hiss.py [file.mp3 ...]"""
import subprocess, sys
import numpy as np
import edition as ED
SR, LIM = 24000, -15.0
names = sys.argv[1:] or sorted({f for b in ED.EP["bed"].values() for f in (b if isinstance(b, tuple) else (b,))})
bad = 0
for n in names:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(ED.ROOT / "assets/bgm" / n), "-ac", "1", "-ar", str(SR),
                                      "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    ref = 20 * np.log10(np.sqrt(np.mean(x[np.abs(x) > 1e-4] ** 2))); w = SR // 2
    h = np.array([10 * np.log10((np.abs(np.fft.rfft(x[i:i + w] * np.hanning(w))) ** 2)[1500:6000].sum() / w ** 2 * 8 / 1.5 + 1e-13) - ref
                  for i in range(0, len(x) - w, w)])
    hot = [float(i / 2) for i in np.where(h > LIM)[0]]; bad += bool(hot)
    print(f"  {n:32s} {len(x)/SR:6.1f} s · xè cao nhất {h.max():5.1f} dB · {'TRƯỢT tại giây ' + str(hot[:10]) if hot else 'ĐẠT'}")
print("KẾT QUẢ:", "TRƯỢT" if bad else "ĐẠT"); sys.exit(bool(bad))
