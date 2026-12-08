import sys, os
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "D:/TEST/Gax/amber-eyes"
for ep in ("35", "34", "33"):
    for suf in ("", "_EN", "_JA"):
        d = os.path.join(ROOT, "02_SAN_XUAT/Ho_So_Toi_Pham", f"Tap{ep}{suf}")
        files = sorted(os.listdir(d)) if os.path.isdir(d) else ["<THƯ MỤC KHÔNG TỒN TẠI>"]
        xb = os.path.join(d, "xuat_ban")
        xbf = sorted(os.listdir(xb)) if os.path.isdir(xb) else []
        print(f"Tap{ep}{suf}: {files}")
        print(f"    xuat_ban: {xbf}")
    print()
