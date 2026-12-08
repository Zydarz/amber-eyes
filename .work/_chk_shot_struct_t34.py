import json, sys, os
sys.stdout.reconfigure(encoding="utf-8")
W = "D:/TEST/Gax/amber-eyes/.work"
d = json.load(open(os.path.join(W, "shots_t34.json"), encoding="utf-8"))
sh = d["shots"]
print("t34 shots:", len(sh))
for i in (0, 1, 5, 60):
    s = sh[i]
    print(f"\n--- shot[{i}] ---")
    for k in ("id", "act", "bg", "camera", "start", "end", "sentences", "template", "variant", "role", "beat_text", "hold", "transition", "inset", "bg2"):
        print(f"   {k:11} = {json.dumps(s.get(k), ensure_ascii=False)[:150]}")
    print("   segments   =", json.dumps(s.get("segments"), ensure_ascii=False)[:200])
    print("   beats      =", json.dumps(s.get("beats"), ensure_ascii=False)[:200])
    print("   flags      =", json.dumps(s.get("flags"), ensure_ascii=False)[:200])
