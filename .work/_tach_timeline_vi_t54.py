# -*- coding: utf-8 -*-
"""Tập 54 VI: tách timeline_s_t54.json 234 lượt đọc -> 347 câu theo bảng mapping (30/12/2026).
Mốc từng câu = Tap54_LIEN_MACH.srt (đúng 1 cue/câu, cùng lượt master). Mã câu = script EN (mã khớp 100 % giữa 3 bản).
Giữ nguyên total/intro/markers/acts. Tự DỪNG nếu lời, thứ tự, vai hoặc ranh giới lượt đọc lệch. Sao lưu trước (L5)."""
import json, re, shutil, sys, time, unicodedata
from pathlib import Path
W = Path(__file__).resolve().parent; R = W.parent
P = W / "timeline_s_t54.json"
T = json.loads(P.read_text(encoding="utf-8"))
if len(T["items"]) != 234: sys.exit(f"timeline đang có {len(T['items'])} mục, không phải bản 234")
ids = [x["id"] for x in json.loads((W / "timeline_s_EN_t54.json").read_text(encoding="utf-8"))["items"]]
sec = lambda s: sum(float(x) * y for x, y in zip(s.strip().replace(",", ".").split(":"), (3600, 60, 1)))
cues = []
for b in (R / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap54/nghe_duyet/ban_lien_mach/Tap54_LIEN_MACH.srt").read_text(encoding="utf-8-sig").replace("\r", "").strip().split("\n\n"):
    _, m, x = b.split("\n", 2); a, e = map(sec, m.split(" --> ")); cues.append((a, e, re.sub(r"^\[[^\]]*\]\s*", "", " ".join(x.split()))))
assert len(cues) == len(ids) == 347, (len(cues), len(ids))
norm = lambda t: re.sub(r"[\W_]+", "", unicodedata.normalize("NFC", re.sub(r"^\[[^\]]*\]\s*", "", t)).lower())
out, k, worst = [], 0, 0.0
for g in T["items"]:
    want, got, first = norm(g["text"]), "", k
    while len(got) < len(want) and k < len(cues):
        got += norm(cues[k][2]); k += 1
    if got != want: sys.exit(f"LỜI LỆCH ở {g['id']}:\n  tl : {g['text']}\n  srt: {' | '.join(c[2] for c in cues[first:k])}")
    if ids[first] != g["id"]: sys.exit(f"MÃ LỆCH: lượt {g['id']} bắt đầu ở câu {ids[first]}")
    worst = max(worst, abs(cues[first][0] - g["start"]), abs(cues[k-1][1] - g["end"]))
    for i in range(first, k):
        if ids[i].split("#")[0] != g["element"]: sys.exit(f"ELEMENT LỆCH {ids[i]} / {g['id']}")
        out.append({**g, "id": ids[i], "start": round(g["start"] if i == first else cues[i][0], 3), "end": round(g["end"] if i == k-1 else cues[i][1], 3), "text": cues[i][2]})
assert k == 347 and worst <= 0.15, (k, worst)
assert all(x["start"] < x["end"] for x in out) and all(b["start"] >= a["end"] - .011 for a, b in zip(out, out[1:]))
B = W / "_cu" / f"t54_timeline_vi_234_{time.strftime('%Y%m%d_%H%M%S')}"; B.mkdir(parents=True); shutil.copy2(P, B / P.name)
T["items"] = out; P.write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(f"234 -> {len(out)} câu · total {T['total']} · câu cuối hết {out[-1]['end']} · lệch ranh giới lớn nhất {worst:.3f} s · sao lưu {B}")
