import pathlib
D = pathlib.Path(r"D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK/TinNong_JensenHuang")
for k in (2,3,6,7,8):
    for lang in ("vi","en","ja"):
        t = (D/lang/f"MoTa_Dai_TK{k}.txt").read_text(encoding="utf-8")
        lines = t.split("\n")
        print(f"--- {lang}/TK{k} ---")
        print(lines[8])
        print()
