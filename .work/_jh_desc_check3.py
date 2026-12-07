import sys, glob, os
sys.path.insert(0, r"D:/TEST/Gax/amber-eyes/.work")
from _ja_scan_cn_only import CN2JP
out = r"D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK/TinNong_JensenHuang"
bad = 0
for lang in ("vi","en","ja"):
    for f in sorted(glob.glob(os.path.join(out, lang, "MoTa_Dai_TK*.txt"))):
        t = open(f, encoding="utf-8").read()
        cn = sorted({c for c in t if c in CN2JP})
        if cn:
            bad += 1
            print("LOI", lang, os.path.basename(f), "->", "".join(cn), "->", "".join(CN2JP[c] for c in cn))
print("RA so voi chu Trung-chi (key CN2JP):", bad, "/ 24")
# kiem tra chu Han ton tai trong JA co that la bien the goc hay khong
