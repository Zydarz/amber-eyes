import json, sys, os
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "D:/TEST/Gax/amber-eyes"
W = os.path.join(ROOT, ".work")

for tag, f in [("VI", "script_tap35.json"), ("EN", "script_tap35_EN.json"), ("JA", "script_tap35_JA.json")]:
    d = json.load(open(os.path.join(W, f), encoding="utf-8"))
    print("=" * 70)
    print(tag, f, "elements:", len(d))
    for el in d:
        ss = el.get("sentences") or []
        if not ss:
            continue
        s = ss[0]
        keys = list(s.keys())
        print("  keys:", keys)
        for s2 in ss[:2]:
            print("   ", s2.get("id"), "|", (s2.get("text") or "")[:110])
        break
    # show a mid element
    mid = d[10]
    for s2 in (mid.get("sentences") or [])[:2]:
        print("   mid:", s2.get("id"), "|", (s2.get("text") or "")[:110])
