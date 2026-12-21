# -*- coding: utf-8 -*-
"""Du bao rui ro G14 cho Tap17/Tap18 tu F0 do duoc o TK15/TK16 (cung bo giong mau).

Cung giong mau => F0 do tren ban doc phu thuoc nhe vao cau, nhung trung vi theo vai
la uoc luong tot cho cap do G14. Tinh gap (nua cung) cho MOI cap vai lien nhau
trong tung clip theo spec Tap17/Tap18.
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parents[1]
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"

# F0 trung vi theo vai do duoc (TK16 la moi nhat, co du ca N1 va N2)
F0 = {
    "vi": {"H": 120.8, "D": 89.1, "C": 214.7, "N1": 188.9, "N2": 287.7},
    "en": {"H": 114.6, "D": 84.8, "C": 197.5, "N1": 182.3, "N2": 235.0},
    "ja": {"H": 130.1, "D": 88.1, "C": 238.0, "N1": 198.1, "N2": 274.2},
}
F0["vi"]["N"] = F0["vi"]["N1"]
F0["en"]["N"] = F0["en"]["N1"]
F0["ja"]["N"] = F0["ja"]["N1"]


def nc(a, b):
    return abs(12 * __import__("math").log2(a / b))


for ep in ["17", "18"]:
    print("=" * 74)
    print("TAP", ep)
    for lg, folder in [("vi", "Tap" + ep), ("en", "Tap" + ep + "_EN"), ("ja", "Tap" + ep + "_JA")]:
        d = json.loads((TIK / folder / ("SPEC_AUDIO_CLIP_TAP" + ep + ".json")).read_text(encoding="utf-8"))
        med = F0[lg]
        bad = []
        for cid in sorted(d["clips"], key=lambda x: int(x[2:])):
            seq = [l["role"] for l in d["clips"][cid]["lines"]]
            for i in range(len(seq) - 1):
                a, b = seq[i], seq[i + 1]
                if a == b or a not in med or b not in med:
                    continue
                g = nc(med[a], med[b])
                if g < 4.0:
                    bad.append((cid, f"{a}->{b}", round(g, 2)))
        status = "DU BAO TRUOT G14: " + ", ".join(f"{c} {p}={g}" for c, p, g in bad) if bad else "du bao G14 XANH"
        print(f"  {lg.upper():3s} {status}")
        # them: F0 moi do duoc se lech ~ +-5 % => +-0.85 nc
        if bad:
            print(f"       (canh bao: do that tuyet +-1 nc nen can vong 2 chon take F0 cao)")
