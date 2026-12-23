# -*- coding: utf-8 -*-
"""Đo mốc bắt đầu hồi (chapter) + tổng thời lượng cho 3 timeline Tập 43 (18/12/2026).

Dùng đúng phép tính của package.act_start_times() (câu thoại đầu tiên của hồi)
và mmss() (làm tròn giây).

    py -3 .work/_t43_act_starts.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
TL = {
    "vi": WORK / "timeline_s_t43.json",
    "en": WORK / "timeline_s_EN_t43.json",
    "ja": WORK / "timeline_s_JA_t43.json",
}


def mmss(t):
    total = int(t + 0.5)
    return f"{total // 60:02d}:{total % 60:02d}"


def act_starts(tl):
    starts = {}
    for it in tl.get("items", []):
        a = it.get("act")
        if a and a not in starts:
            starts[a] = it["start"]
    if not starts:
        for m in tl.get("markers", []):
            if m["type"] == "ACT":
                starts[m["act"]] = m["start"]
    return starts


out = {}
for lang, p in TL.items():
    tl = json.loads(p.read_text(encoding="utf-8"))
    st = act_starts(tl)
    total = tl.get("total")
    last = max((it["end"] for it in tl.get("items", [])), default=0)
    out[lang] = {
        "file": p.name,
        "total": total,
        "last_item_end": round(last, 3),
        "n_items": len(tl.get("items", [])),
        "acts": {a: {"start_s": round(v, 3), "mmss": mmss(v)} for a, v in sorted(st.items())},
    }
    print(json.dumps(out[lang], ensure_ascii=False))

(WORK / "_t43_act_starts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                           encoding="utf-8")
print("-> .work/_t43_act_starts.json")
