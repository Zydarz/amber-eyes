import re, os
p = r"02_SAN_XUAT/TIKTOK/Tap14/QC_NEN_9x16/DANH_SACH_NEN_TAP14.md"
s = open(p, encoding="utf-8").read()
names = re.findall(r"`(tk14_[a-z0-9_]+)`", s)
uniq = sorted(set(names))
print("mentions", len(names), "uniq", len(uniq))
have = {f[:-4] for f in os.listdir("assets/bg") if f.startswith("tk14_") and f.endswith(".png")}
print("have", len(have))
print("listed-but-missing-file:", [n for n in uniq if n not in have])
print("file-but-not-listed:", sorted(have - set(uniq)))
print("----- tail -----")
print(s[-1200:])
