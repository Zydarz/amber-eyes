import sys, re, glob, os
sys.path.insert(0, r"D:/TEST/Gax/amber-eyes/.work")
from _ja_scan_cn_only import CN2JP
out = r"D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK/TinNong_JensenHuang"
bad = 0
for lang in ("vi","en","ja"):
    for f in sorted(glob.glob(os.path.join(out, lang, "MoTa_Dai_TK*.txt"))):
        t = open(f, encoding="utf-8").read()
        cn = [c for c in t if "\u4e00" <= c <= "\u9fff" or "\u3400" <= c <= "\u4dbf"]
        if lang == "ja":
            cn = [c for c in cn if c not in CN2JP]
        other = [c for c in t if 0x0400 <= ord(c) <= 0x04FF or 0x0370 <= ord(c) <= 0x03FF or 0xAC00 <= ord(c) <= 0xD7AF or 0x0600 <= ord(c) <= 0x06FF]
        if cn or other:
            bad += 1
            print("LOI", lang, os.path.basename(f), "CN:", "".join(sorted(set(cn))), "OTHER:", "".join(sorted(set(other))))
print("RA so voi mau chu Trung/Co han:", bad, "/ 24")
