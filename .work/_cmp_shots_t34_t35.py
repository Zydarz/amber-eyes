import json, sys, os, re
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "D:/TEST/Gax/amber-eyes"
W = os.path.join(ROOT, ".work")

# 1) Tap34: shots file endcard + camera pattern
d = json.load(open(os.path.join(W, "shots_t34.json"), encoding="utf-8"))
sh = d["shots"]
print("t34 shots:", len(sh), "total:", d["total"])
print("  last shot:", {k: sh[-1][k] for k in ("id", "act", "bg", "camera", "start", "end", "sentences")})
print("  prev shot bg:", sh[-2]["bg"], "| camera:", sh[-2]["camera"])
from collections import Counter
print("  camera counts:", Counter(s["camera"] for s in sh))
print("  bg duplicates:", [k for k, v in Counter(s["bg"] for s in sh).items() if v > 1])

# 2) Tap35 mapping table tail
md = open(os.path.join(ROOT, "02_SAN_XUAT/Ho_So_Toi_Pham/Tap35/Bang_Shot_Anh_Tap35.md"), encoding="utf-8").read()
lines = [l for l in md.splitlines() if l.startswith("| 5-")]
print("\nt35 mapping act5 rows:", len(lines))
for l in lines[-4:]:
    print("  ", l[:150])

# 3) shot_map_tap35.json tail
sm = json.load(open(os.path.join(W, "shot_map_tap35.json"), encoding="utf-8"))
print("\nt35 shot_map rows:", len(sm))
print("  last:", sm[-1])
print("  2nd last:", sm[-2])
names = [r["name"] for r in sm]
print("  bg duplicates:", [k for k, v in Counter(names).items() if v > 1])
print("  'end_card' in names:", [n for n in names if "end_card" in n])
