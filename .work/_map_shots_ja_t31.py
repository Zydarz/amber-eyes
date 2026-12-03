# -*- coding: utf-8 -*-
"""Tập 31 JA: kịch bản JA chia câu khác VN (283 vs 242 câu, mã câu lệch) => map_shot_anh --shots không dùng được.
Neo theo CỤM NỘI DUNG (đối chiếu tay VI element <-> JA element, cùng thứ tự), nội suy tuyến tính theo thời gian
trong cụm, rồi bám vào đầu câu JA gần nhất. Ảnh/thứ tự shot = bảng mapping VN (shots_t31.json). 02/12/2026."""
import json, bisect
from pathlib import Path
W = Path(__file__).parent
vi = json.load(open(W/"timeline_s_t31.json", encoding="utf-8")); ja = json.load(open(W/"timeline_s_JA_t31.json", encoding="utf-8"))
G = [  # (VI elements, JA elements)
 (["1.02"],["1.02"]),(["1.04"],["1.03"]),(["1.06"],["1.05"]),(["1.07","1.08"],["1.06"]),(["1.09"],["1.07"]),(["1.10","1.11"],["1.08"]),
 (["2.02"],["2.02"]),(["2.03","2.05"],["2.03"]),(["2.06","2.07"],["2.04"]),(["2.09"],["2.06"]),(["2.10","2.11"],["2.07"]),(["2.12"],["2.08"]),
 (["3.02","3.03","3.05","3.06"],["3.02"]),(["3.07"],["3.03"]),(["3.08","3.09"],["3.04"]),(["3.10"],["3.05"]),(["3.11"],["3.06"]),
 (["4.02"],["4.02"]),(["4.03"],["4.03"]),(["4.05"],["4.05"]),(["4.06"],["4.06"]),(["4.07","4.08"],["4.07"]),(["4.09"],["4.08"]),(["4.10"],["4.09"]),
 (["5.02"],["5.02"]),(["5.04"],["5.03"]),(["5.05","5.06"],["5.04"]),(["5.07"],["5.05"]),(["5.08"],["5.06"])]
def span(t, els):
    it = [i for i in t["items"] if i["element"] in els]; assert it, els
    return it[0]["start"], it[-1]["end"]
A = [(0.0, 0.0)]
for ve, je in G:
    a, b = span(vi, ve), span(ja, je); A += [(a[0], b[0]), (a[1], b[1])]
A.append((vi["total"], ja["total"]))
# bảo đảm đơn điệu
for k in range(1, len(A)): assert A[k][0] >= A[k-1][0] and A[k][1] >= A[k-1][1], (k, A[k-1], A[k])
X = [a for a, _ in A]; Y = [b for _, b in A]
def f(t):
    k = max(1, min(len(X)-1, bisect.bisect_left(X, t)))
    x0, x1, y0, y1 = X[k-1], X[k], Y[k-1], Y[k]
    return y0 if x1 == x0 else y0 + (t-x0)*(y1-y0)/(x1-x0)
jitems = ja["items"]; jstarts = [i["start"] for i in jitems]
src = json.load(open(W/"shots_t31.json", encoding="utf-8")); S = src["shots"]
# vị trí đầu shot trong JA = câu JA bắt đầu gần nhất (bám câu), tăng nghiêm ngặt
idx = []; prev = -1
for n, s in enumerate(S[:-1]):
    t = f(s["start"] + (0.2 if n == 0 else 0)) if n else jstarts[0]
    j = min(range(len(jstarts)), key=lambda q: abs(jstarts[q]-t)) if n else 0
    j = max(j, prev+1) if n else 0
    idx.append(j); prev = j
left = len(jitems) - 1 - idx[-1]
assert idx[-1] < len(jitems), "hết câu JA"
out = []
for n, s in enumerate(S[:-1]):
    j0 = idx[n]; j1 = idx[n+1] if n+1 < len(idx) else len(jitems)
    ids = [i["id"] for i in jitems[j0:j1]]
    st = jitems[j0]["start"] - (0.2 if n == 0 else 0)
    out.append({**s, "start": round(st, 3), "sentences": ids})
last = {**S[-1]}; last["start"] = round(jitems[-1]["end"], 3); last["sentences"] = []
out.append(last)
for n in range(len(out)):
    out[n]["end"] = out[n+1]["start"] if n+1 < len(out) else ja["total"]
    if out[n]["end"] <= out[n]["start"]: out[n]["end"] = round(out[n]["start"]+0.3, 3)
assert all(o["sentences"] for o in out[:-1]), "shot rỗng câu"
assert sum(len(o["sentences"]) for o in out) == len(jitems), "không phủ đủ câu JA"
json.dump({"total": ja["total"], "shots": out}, open(W/"shots_JA_t31.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
d = [o["end"]-o["start"] for o in out]
print(f"JA: {len(out)} shot · phủ {len(jitems)}/{len(jitems)} câu · min {min(d):.1f}s max {max(d):.1f}s · >15s: {sum(x>15 for x in d)} · >30s: {sum(x>30 for x in d)}")
