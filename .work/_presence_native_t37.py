import json, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
import numpy as np
FF = '.work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffmpeg.exe'
SR, HOP = 24000, 1200

def check(master, tlpath, margin=6.0):
    tl = json.load(open(tlpath, encoding='utf-8'))
    raw = subprocess.run([FF, '-v', 'error', '-i', master, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = len(x) // HOP
    db = 20 * np.log10(np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(axis=1)) + 1e-9)
    items = [it for it in tl['items'] if it.get('role')]
    gaps = []
    for p, q in zip(items, items[1:]):
        g0, g1 = p['end'] + 0.1, q['start'] - 0.1
        if g1 - g0 >= 0.2:
            gaps.append(db[int(g0 / 0.05):int(g1 / 0.05)])
    floor = float(np.median(np.concatenate(gaps)))
    thr = floor + margin
    bad1, bad2, fracs = [], [], []
    for it in items:
        s, e = int(it['start'] / 0.05), int(it['end'] / 0.05)
        seg = db[s:e] > thr
        if seg.size == 0:
            continue
        fracs.append(float(seg.mean()))
        if float(seg.mean()) < 0.40:
            bad1.append(it['id'])
        inner = seg[int(0.3 / 0.05):max(int(0.3 / 0.05), seg.size - int(0.3 / 0.05))]
        run = best = 0
        for v in inner:
            run = 0 if v else run + 1
            best = max(best, run)
        if best * 0.05 > 1.0:
            bad2.append((it['id'], round(best * 0.05, 2)))
    print(f"{tlpath}: {len(items)} câu · sàn {floor:.1f} dB · min frac {min(fracs):.2f}")
    print(f"  ① <40%: {len(bad1)} {bad1[:5]}")
    print(f"  ② lặng trong >1.0s: {len(bad2)} {bad2[:8]}")

check('02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA_master.mp3', '.work/timeline_native_JA_t37.json')
check('02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN_master.mp3', '.work/timeline_native_EN_t37.json')
