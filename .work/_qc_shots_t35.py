import json, sys, os
sys.stdout.reconfigure(encoding="utf-8")
W = "D:/TEST/Gax/amber-eyes/.work"
from collections import Counter

def rep(f, label):
    d = json.load(open(os.path.join(W, f), encoding="utf-8"))
    sh = d["shots"]
    dur = [s["end"] - s["start"] for s in sh]
    bgs = [s["bg"] for s in sh]
    # consecutive same bg
    run = 1
    maxrun = 1
    for i in range(1, len(bgs)):
        run = run + 1 if bgs[i] == bgs[i - 1] else 1
        maxrun = max(maxrun, run)
    print(f"--- {label} ({f}) ---")
    print(f"  shots={len(sh)} total={d['total']:.2f} end={sh[-1]['end']:.2f}")
    print(f"  dur min={min(dur):.1f} max={max(dur):.1f} | >15s={sum(x>15 for x in dur)} >30s={sum(x>30 for x in dur)}")
    print(f"  bg unique={len(set(bgs))} | bg dup={[k for k,v in Counter(bgs).items() if v>1]}")
    print(f"  max chuỗi nền liền nhau = {maxrun}")
    # coverage: sentences covered
    cov = [c for s in sh for c in s["sentences"]]
    print(f"  câu phủ = {len(cov)} | trùng = {len(cov)-len(set(cov))}")
    print(f"  camera counts = {dict(Counter(s['camera'] for s in sh))}")
    print(f"  shot cuối: id={sh[-1]['id']} bg={sh[-1]['bg']} camera={sh[-1]['camera']} template={sh[-1]['template']} sentences={sh[-1]['sentences']}")
    print(f"  shot đầu: start={sh[0]['start']:.2f} (intro = 22.41)")

rep("shots_t34.json", "TẬP 34 VI (đã xuất bản)")
rep("shots_t35.json", "TẬP 35 VI")
rep("shots_EN_t35.json", "TẬP 35 EN")
rep("shots_JA_t35.json", "TẬP 35 JA")
