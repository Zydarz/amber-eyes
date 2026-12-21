# -*- coding: utf-8 -*-
"""Tin nóng Jacky Liang (AE_EP=JL): sinh shots[_EN|_JA]_tJL.json từ jl_shots.shots (101 shot) + bg_jobs_jl.json (ảnh của từng shot) + timeline ĐO THẬT.
Mỗi shot = đúng ảnh ghi ở bg_jobs (H22/H28); thời lượng theo câu thật; thêm 1 shot thẻ kết (H12).
  py -3 .work/jl_build_shots.py vi|en|ja"""
import json, sys, collections
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; W = ROOT / ".work"
sys.path.insert(0, str(W)); import jl_shots as J
lang = sys.argv[1]; SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
TL = json.load(open(W / f"timeline_s{SUF}_tJL.json", encoding="utf-8")); st = {i["id"]: i for i in TL["items"]}
ss = J.sentences()
# 19/12/2026: dùng bảng tách shot theo timeline thật (jl_shot_split.json: 121 shot, mỗi phần có nền riêng)
SP = json.load(open(W / "jl_shot_split.json", encoding="utf-8"))
shots = [{"shot": f'{p["shot"]}.{p["part"]}', "sentences": p["sentences"]} for p in SP]
jobs = json.load(open(W / "bg_jobs_jl.json", encoding="utf-8"))
bg_of = {f'{p["shot"]}.{p["part"]}': p["bg"] for p in SP}
miss = [s["shot"] for s in shots if s["shot"] not in bg_of]
assert not miss, f"shot chưa có ảnh: {miss}"
act_of = {s["id"]: s["act"] for s in ss}
cams = ("push", "pull", "pan"); out = []
for i, sh in enumerate(shots):
    ids = sh["sentences"]; assert all(x in st for x in ids)
    out.append({"id": f"{act_of[ids[0]]}-{i+1:03d}", "act": act_of[ids[0]], "start": round(st[ids[0]]["start"] - (0.2 if i == 0 else 0), 3), "end": 0,
                "role": None, "sentences": ids, "template": None, "variant": "", "bg": bg_of[sh["shot"]], "bg2": None, "inset": None,
                "camera": cams[i % 3], "segments": [], "beats": [], "beat_text": "",
                "flags": {"bust": False, "nobust": False, "intro": False, "handoff": [], "dual": False, "guests": False, "p2": False},
                "hold": False, "transition": "dissolve"})
TXT = {"": ("HỒ SƠ TIN NÓNG · ĐÃ ĐÓNG", "AMBER EYES · Phân tích tâm lý tội phạm qua những hồ sơ có thật"),
       "_EN": ("NEWS FILE · CLOSED", "AMBER EYES · True Crime Criminal Psychology Analysis"),
       "_JA": ("ニュース記録 · 終結", "AMBER EYES · 実録の事件記録から読み解く犯罪心理学")}[SUF]
last = out[-1]
out.append({**last, "id": f"{last['act']}-{len(out)+1:03d}", "start": round(st[ss[-1]["id"]]["end"], 3), "sentences": [], "bg": "jl_endcard_lantern_bridge",
            "camera": "still", "template": "T2", "beat_text": "—",
            "segments": [{"at_sentence": None, "elems": [["bold", TXT[0]], ["ital", TXT[1]]]}]})
for i, s in enumerate(out): s["end"] = out[i + 1]["start"] if i + 1 < len(out) else TL["total"]
dst = W / f"shots{SUF}_tJL.json"
json.dump({"total": TL["total"], "shots": out}, open(dst, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
d = [s["end"] - s["start"] for s in out[:-1]]
cnt = collections.defaultdict(lambda: [0, 0.0])
for s in out:
    cnt[s["bg"]][0] += 1; cnt[s["bg"]][1] += s["end"] - s["start"]
viol = [(k, v[0], round(v[1], 1)) for k, v in cnt.items() if v[0] > 3 or v[1] > 30]
unused = sorted({j["name"] for j in jobs} - set(cnt)); nofile = [k for k in cnt if not (ROOT / "assets/bg" / f"{k}.png").exists()]
run = max(len(list(g)) for _, g in __import__("itertools").groupby(s["bg"] for s in out))
print(f"{lang}: {len(out)} shot (gồm thẻ kết) -> {dst.name} | thời lượng shot min {min(d):.1f} max {max(d):.1f} | >15s {sum(x>15 for x in d)} | <3s {sum(x<3 for x in d)} | "
      f"nền dùng {len(cnt)}/{len(jobs)} chưa dùng {unused} | thiếu file {nofile} | vi phạm H22 (>3 shot hoặc >30 s) {viol} | chuỗi nền liền nhau dài nhất {run} | end cuối {out[-1]['end']} total {TL['total']}")
