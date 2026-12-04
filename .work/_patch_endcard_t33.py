# Tap33: map_shot_anh.py --shots sinh thẻ kết KHÔNG có chữ (template None) ⇒ vi phạm H12.
# Chép khối chữ thẻ kết (template T2 + segments) từ shot cuối của Tập 32 cùng ngôn ngữ, đổi số tập.
import json, copy
from pathlib import Path
W = Path(__file__).parent
for suf in ("", "_EN", "_JA"):
    ref = json.loads((W / f"shots{suf}_t32.json").read_text(encoding="utf-8"))["shots"][-1]
    p = W / f"shots{suf}_t33.json"; d = json.loads(p.read_text(encoding="utf-8")); last = d["shots"][-1]
    last["template"] = ref["template"]; last["beat_text"] = ref.get("beat_text", "—")
    seg = copy.deepcopy(ref["segments"])
    for s in seg:
        for e in s["elems"]:
            e[1] = e[1].replace("32", "33")
    last["segments"] = seg
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(suf or "VI", last["id"], seg[0]["elems"])
