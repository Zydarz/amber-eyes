# -*- coding: utf-8 -*-
"""Doc artifact usage_get -> tom tat so anh theo ngay (de hieu han muc allowance MiniMax)."""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

P = (r"C:\Users\ADMIN\.minimax\v2\sessions\2026\12\11\05-23-39-556-session_bXZzXzNkOGQzNDg2"
     r"ZjhkNzQxYzc5ZGRmZTEyYjI5MjhlNDZh\reports\tool-outputs\7959987792e9933d2be1c0e3-"
     r"00ab10e4482e553e983258bb4b5f5f52c6ec068816717d965f54c800a880eac2.readable.v1.jsonl")

buf = []
with open(P, encoding="utf-8") as f:
    for line in f:
        try:
            row = json.loads(line)
        except Exception:
            continue
        if row.get("type") == "chunk":
            buf.append((row["index"], row["text"]))
buf.sort()
txt = "".join(t for _, t in buf)
data = json.loads(txt)

u = data["usage"]
print("total_days:", u.get("total_days"), " token:", u.get("total_token_consumed"))
print("most_active_day:", json.dumps(u.get("most_active_day"), ensure_ascii=False))

daily = u.get("daily") or u.get("days") or u.get("daily_usage") or []
print("\ndaily entries:", len(daily))
if daily:
    print("keys:", list(daily[0].keys()))
    for d in daily[-14:]:
        print(" ", json.dumps({k: d.get(k) for k in
                               ("date", "image_count", "video_count", "token_count")}, ensure_ascii=False))
else:
    print("top-level usage keys:", list(u.keys()))
