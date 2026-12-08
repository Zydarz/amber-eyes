import json, sys, os
sys.stdout.reconfigure(encoding="utf-8")
W = "D:/TEST/Gax/amber-eyes/.work"
for f in ("shots_t34.json", "shots_EN_t34.json", "shots_JA_t34.json"):
    d = json.load(open(os.path.join(W, f), encoding="utf-8"))
    s = d["shots"][-1]
    print(f"--- {f} last shot ---")
    print("  keys:", sorted(s.keys()))
    print("  template:", s.get("template"), "| camera:", s.get("camera"), "| bg:", s.get("bg"))
    print("  segments:", json.dumps(s.get("segments"), ensure_ascii=False))
    print("  beat_text:", repr(s.get("beat_text")))
