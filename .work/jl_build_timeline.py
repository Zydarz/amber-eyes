# -*- coding: utf-8 -*-
"""Tin nóng Jacky Liang (AE_EP=JL): dựng timeline_s[_EN|_JA]_tJL.json từ SRT của người dùng
+ thời lượng master mp3 đo thật (T20). Theo mẫu jh_build_timeline.py (JH).
  py -3 .work/jl_build_timeline.py vi|en|ja [--write]
Khớp 190 câu của script_tJL*.json với chuỗi ký tự của SRT (bỏ thẻ [VAI], bỏ dấu/khoảng trắng):
câu bắt đầu ở cue nào thì start = mốc cue đó (hoặc nội suy nếu bắt đầu giữa cue), end tương tự.
In số đo: câu khớp chính xác, câu khớp mờ, đơn điệu, đuôi sau câu cuối, total == mp3."""
import json, re, subprocess, sys, shutil, unicodedata, difflib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; W = ROOT / ".work"
FF = W / "ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe"
lang = sys.argv[1]; write = "--write" in sys.argv
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
D = ROOT / f"02_SAN_XUAT/BayTamLyVaHanhVi/TinNong_JieCaiLiang{SUF}/xuat_ban"
mp3, srt = D / f"JackyLiang{SUF}_master.mp3", D / f"JackyLiang{SUF}.srt"
total = round(float(subprocess.run([str(FF), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)],
                                   capture_output=True, text=True).stdout), 2)
ss = json.loads((W / f"script_tJL{SUF}.json").read_text(encoding="utf-8"))
norm = lambda s: re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", s).lower())
ts = lambda a: int(a[0]) * 3600 + int(a[1]) * 60 + int(a[2]) + int(a[3]) / 1000

cues = []
for b in re.split(r"\n\s*\n", srt.read_text(encoding="utf-8-sig").strip()):
    x = b.strip().split("\n")
    m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", x[1])
    g = m.groups(); txt = re.sub(r"^\[[^\]]+\]\s*", "", " ".join(x[2:]))
    cues.append((ts(g[:4]), ts(g[4:]), norm(txt)))
# luồng ký tự: (ký tự, thời điểm nội suy, là ký tự đầu cue, là ký tự cuối cue, start cue, end cue)
chars = []
for a, b, t in cues:
    n = len(t)
    for i, ch in enumerate(t):
        chars.append((ch, a + (b - a) * i / n, a + (b - a) * (i + 1) / n, i == 0, i == n - 1))
stream = "".join(c[0] for c in chars)

items, fuzzy, pos = [], [], 0
for s in ss:
    t = norm(s.get("read", s["text"]) if False else s["text"])
    k = stream.find(t, pos)
    if k == pos or (k > pos and k - pos <= 3):
        a, e = k, k + len(t)
    else:  # khớp mờ trong cửa sổ
        win = stream[pos: pos + len(t) * 2 + 40]
        sm = difflib.SequenceMatcher(None, t, win, autojunk=False)
        blocks = [bl for bl in sm.get_matching_blocks() if bl.size]
        a = pos + blocks[0].b; e = pos + blocks[-1].b + blocks[-1].size
        fuzzy.append((s["id"], round(sm.ratio(), 3)))
    st = chars[a][1]; en = chars[e - 1][2]
    items.append({"id": s["id"], "element": s["id"].split("#")[0], "act": s["act"], "role": s["role"],
                  "start": round(st, 2), "end": round(en, 2), "text": s["text"]})
    pos = e
left = len(stream) - pos

acts = {}
for it in items: acts.setdefault(str(it["act"]), [it["start"], it["end"]])[1:] = [it["end"]]
markers = [{"type": "INTRO", "start": 0.0, "end": 22.41}]
for k in sorted(acts, key=int)[1:]:
    markers.append({"type": "ACT", "act": int(k), "start": round(acts[k][0] - 2.0, 2), "end": acts[k][0]})
tl = {"total": total, "intro": 22.41, "items": items, "markers": markers, "acts": acts}

mono = all(items[i]["start"] >= items[i - 1]["end"] - 0.01 and items[i]["end"] > items[i]["start"] for i in range(1, len(items)))
long_ = [(i["id"], round(i["end"] - i["start"], 1)) for i in items if i["end"] - i["start"] > 25]
gaps = [(items[i]["id"], round(items[i]["start"] - items[i - 1]["end"], 2)) for i in range(1, len(items))
        if items[i]["start"] - items[i - 1]["end"] > 3.5 and items[i]["act"] == items[i - 1]["act"]]
nonmono = [(items[i - 1]["id"], items[i - 1]["end"], items[i]["id"], items[i]["start"]) for i in range(1, len(items))
           if not (items[i]["start"] >= items[i - 1]["end"] - 0.01 and items[i]["end"] > items[i]["start"])]
rep = {"lang": lang, "nonmono": nonmono[:8], "n": len(items), "cues": len(cues), "fuzzy": fuzzy, "chars_left": left, "monotonic": mono,
       "first": items[0]["start"], "last_end": items[-1]["end"], "total_mp3": total,
       "tail_after_last": round(total - items[-1]["end"], 2), "long_gt25s": long_, "gaps_gt3_5s": gaps}
print(json.dumps(rep, ensure_ascii=False))
out = W / f"timeline_s{SUF}_tJL.json"
if write:
    ok = len(items) == len(ss) and mono and left <= 3 and items[-1]["end"] <= total
    if not ok:
        print("KHONG GHI: chua dat"); sys.exit(1)
    if out.exists():
        (W / "_cu").mkdir(exist_ok=True); shutil.copy2(out, W / "_cu" / (out.name + ".bak"))
    out.write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8")
    print("GHI", out.name)
