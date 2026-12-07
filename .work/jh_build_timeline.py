# -*- coding: utf-8 -*-
"""Tin nóng Jensen Huang (AE_EP=JH): dựng timeline_s[_EN|_JA]_tJH.json từ SRT của người dùng + thời lượng master mp3 đo thật (T20).
Cùng cách mã câu với jh_shots.long_sentences() (256 câu VN; EN cũng 256 nhóm cue, JA 257 -> gộp nhóm 7 vào nhóm 6 của lượt 1).
  py -3 .work/jh_build_timeline.py vi|en|ja [--write]   -> ứng viên .work/_tJH/timeline_*.cand ; --write ghi file thật (sao lưu .work/_cu)
In số đo: số nhóm, câu khớp chữ (VN), cue >= 5.999 s, đuôi sau câu cuối, đơn điệu, total == mp3."""
import json, re, subprocess, sys, shutil, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; W = ROOT / ".work"
sys.path.insert(0, str(W)); sys.path.insert(0, str(W / "_tJH"))
import jh_shots as J, srt_groups as G
FF = W / "ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe"
lang = sys.argv[1]; write = "--write" in sys.argv
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
MP3 = {"vi": "TinNong_JensenHuang/xuat_ban/JensenHuang_master.mp3", "en": "TinNong_JensenHuang_EN/xuat_ban/JensenHuang_EN_master.mp3",
       "ja": "TinNong_JensenHuang_JA/xuat_ban/JensenHuang_JA_master.mp3"}[lang]
mp3 = ROOT / "02_SAN_XUAT/BayTamLyVaHanhVi/TinNong_JensenHuang" / MP3
total = round(float(subprocess.run([str(FF), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)], capture_output=True, text=True).stdout), 2)
ss = J.long_sentences()
T = G.groups(lang)
if lang == "ja":                       # JA tách 1 câu VN thành 2 nhóm (lượt 1, nhóm 7) -> gộp
    g = T[0]["groups"]; g[6]["end"] = g[7]["end"]; g[6]["text"] += " " + g[7]["text"]; del g[7]
groups = [x for t in T for x in t["groups"]]
assert len(groups) == len(ss) == 256, (len(groups), len(ss))
n = lambda s: re.sub(r"\W+", "", unicodedata.normalize("NFKC", s).lower())
items = []; badtxt = []
for s, gp in zip(ss, groups):
    txt = s["text"] if lang == "vi" else re.sub(r"\s+", " ", gp["text"]).strip()
    if lang == "vi" and n(s["text"])[:25] != n(gp["text"])[:25]: badtxt.append(s["id"])
    items.append({"id": s["id"], "element": f"{s['act']}.{s['turn']:02d}", "act": s["act"], "role": s["role"],
                  "start": round(gp["start"], 3), "end": round(gp["end"], 3), "text": txt})
mono = all(b["start"] >= a["end"] for a, b in zip(items, items[1:]))
acts = {}
for it in items: acts.setdefault(str(it["act"]), [it["start"], it["end"]])[1] = it["end"]
ks = sorted(acts); newacts = {}
for j, a in enumerate(ks):
    e = (acts[ks[j + 1]][0] - 2.0) if j + 1 < len(ks) else round(items[-1]["end"] + 1.0, 2)
    newacts[a] = [acts[a][0], round(e, 2)]
markers = [{"type": "INTRO", "start": 0.0, "end": 22.41}]
for a in ks[1:]:
    e = newacts[str(int(a) - 1)][1]; markers.append({"type": "ACT", "act": int(a), "start": round(e - 0.0, 2), "end": round(e + 2.0, 2)})
tl = {"total": total, "intro": 22.41, "items": items, "markers": markers, "acts": newacts}
long_cues = [c for c in G.cues(lang) if c[1] - c[0] >= 5.999]
gaps = sorted(b["start"] - a["end"] for a, b in zip(items, items[1:]))
print(lang, "mp3", total, "| nhóm", len(groups), "| chữ VN lệch", len(badtxt), badtxt[:5], "| cue>=5.999s", len(long_cues),
      "| câu đầu", items[0]["start"], "| câu cuối end", items[-1]["end"], "| đuôi", round(total - items[-1]["end"], 2),
      "| đơn điệu", mono, "| gap min/med/max", round(gaps[0], 2), round(gaps[len(gaps) // 2], 2), round(gaps[-1], 2))
(W / "_tJH").mkdir(exist_ok=True)
cand = W / "_tJH" / f"timeline_s{SUF}_tJH.json.cand"
json.dump(tl, open(cand, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("ứng viên:", cand)
if write:
    dst = W / f"timeline_s{SUF}_tJH.json"
    if dst.exists():
        (W / "_cu").mkdir(exist_ok=True); shutil.copy(dst, W / "_cu" / f"timeline_s{SUF}_tJH_truoc_20261205.json")
    shutil.copy(cand, dst); print("ghi", dst)
