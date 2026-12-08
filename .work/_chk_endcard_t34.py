import json, sys, os
sys.stdout.reconfigure(encoding="utf-8")
W = "D:/TEST/Gax/amber-eyes/.work"
sm = json.load(open(os.path.join(W, "shot_map_tap34.json"), encoding="utf-8"))
print("t34 shot_map rows:", len(sm))
for r in sm[-3:]:
    print("  ", r)
names = [r["name"] for r in sm]
from collections import Counter
dup = [k for k, v in Counter(names).items() if v > 1]
print("dup in shot_map:", dup)

d = json.load(open(os.path.join(W, "shots_t34.json"), encoding="utf-8"))
sh = d["shots"]
print("\nt34 shots_t34.json:", len(sh))
for s in sh[-3:]:
    print("  ", {k: s[k] for k in ("id", "act", "bg", "camera", "start", "end", "sentences")})
print("bg dup:", [k for k, v in Counter(s["bg"] for s in sh).items() if v > 1])
print("last-2 bg:", sh[-2]["bg"], "| endcard bg:", sh[-1]["bg"])
