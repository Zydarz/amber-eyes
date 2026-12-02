# -*- coding: utf-8 -*-
"""Dựng lại timeline_s[_EN|_JA]_t29.json cho master MỚI (T20). Ứng viên ghi ở .work/_t29/*.cand, --write để ghi (sao lưu .work/_cu/).
  ja : suy từ file SRT cùng lượt trộn (cue của 1 câu liền mạch; subtitles.py chia theo split_text) — chính xác.
  en : suy từ ASR cửa sổ (.work/_t29/asr_words_en.json) + kịch bản, như _timeline_from_asr_t27.py.
Marker SFX/BGM/ACT giữ offset so với câu kế tiếp của timeline cũ."""
import sys, os, json, re, unicodedata, difflib, bisect, shutil, argparse, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; W = ROOT / ".work"
ap = argparse.ArgumentParser(); ap.add_argument("--lang", required=True); ap.add_argument("--write", action="store_true"); A = ap.parse_args()
lang = A.lang; JA = lang == "ja"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
TLP = W / f"timeline_s{SUF}_t29.json"
old = json.load(open(TLP, encoding="utf-8"))
DIR = {"vi": "Tap29", "en": "Tap29_EN", "ja": "Tap29_JA"}[lang]
XB = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham" / DIR / "xuat_ban"
MP3 = XB / {"vi": "Tap29_master.mp3", "en": "Tap29_EN_master.mp3", "ja": "Tap29_JA_master.mp3"}[lang]
WAV = MP3.with_suffix(".wav")

import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
def dur(p):
    r = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r); return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
total = round(dur(WAV), 2)  # wav = bản gốc loudnorm; timeline.total trước nay = dur wav (VI: 2174.22)
print(lang, "master wav", total, "mp3", round(dur(MP3), 2))
olds = old["items"]

if lang == "ja":
    sys.path.insert(0, str(W)); os.environ["AE_EP"] = "29"; os.environ["AE_LANG"] = "ja"
    import subtitles as SB
    cues = []
    for b in re.split(r"\n\s*\n", (XB / "Tap29_JA.srt").read_text(encoding="utf-8").strip()):
        l = b.split("\n")
        if len(l) < 3: continue
        g = list(map(int, re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", l[1]).groups()))
        cues.append((g[0]*3600+g[1]*60+g[2]+g[3]/1000, g[4]*3600+g[5]*60+g[6]+g[7]/1000, "".join(l[2:]).replace(" ", "")))
    ci = 0; prev_el = None; items = []; bad = []
    for it in olds:
        parts = SB.split_text(it["text"])
        if it["element"] != prev_el: parts = SB.split_text(parts[0], SB.MAXC - len(SB.TAG[it["role"]]) - 3) + parts[1:]
        prev_el = it["element"]
        chunk = cues[ci:ci+len(parts)]; ci += len(parts)
        got = "".join(c[2] for c in chunk); want = "".join(parts).replace(" ", "")
        got = re.sub(r"^\[[^\]]*\]", "", got)
        if got != want: bad.append((it["id"], got[:20], want[:20]))
        s, e = chunk[0][0], chunk[-1][1]
        trunc = (chunk[-1][1] - chunk[-1][0]) >= 5.999
        items.append({**{k: it[k] for k in ("id", "element", "act", "role")}, "start": round(s, 3), "end": round(e, 3), "text": it["text"], "_trunc": trunc})
    ng = sorted(b["start"] - a["end"] for a, b in zip(items, items[1:]) if not a["_trunc"]); med = ng[len(ng)//2]
    for a, b in zip(items, items[1:]):
        if a["_trunc"] and b["start"] - med > a["end"]: a["end"] = round(b["start"] - med, 3)
    print("gap trung vị (câu không bị cắt)", round(med, 2))
    print("cue dùng", ci, "/", len(cues), "· câu lệch chữ:", len(bad), bad[:5], "· câu cuối bị cắt 6 s:", sum(i["_trunc"] for i in items))
else:
    sys.path.insert(0, str(W))
    asr = json.load(open(W / "_t29" / f"asr_words_{lang}.json", encoding="utf-8")); atotal = asr["dur"]
    def norm(s): return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", s).lower())
    ws = asr["words"]; OV = 4.0; WIN = 20.5; starts = []; t = 20.0
    while t + WIN < atotal: starts.append(t); t += WIN - OV
    starts.append(max(0.0, atotal - WIN)); words = []
    for w in ws:
        i = w["win"]; lo = 0 if i == 0 else starts[i] + OV/2; hi = 1e9 if i == len(starts)-1 else starts[i+1] + OV/2
        if lo <= (w["s"] + w["e"]) / 2 < hi: words.append(w)
    words.sort(key=lambda x: x["s"]); btok = []; btime = []
    for w in words:
        n = norm(w["w"])
        if n: btok.append(n); btime.append((w["s"], w["e"]))
    atok = []; owner = []
    for k, it in enumerate(olds):
        for x in [norm(x) for x in re.split(r"\s+", unicodedata.normalize("NFKC", it["text"])) if norm(x)]: atok.append(x); owner.append(k)
    sm = difflib.SequenceMatcher(None, atok, btok, autojunk=False); tm = [None] * len(atok)
    for a, b, n in sm.get_matching_blocks():
        for j in range(n): tm[a+j] = btime[b+j]
    idx = [i for i, x in enumerate(tm) if x]; print("token khớp", len(idx), f"{100*len(idx)/len(atok):.1f}%")
    def tt(i, w):
        if tm[i]: return tm[i][w]
        p = bisect.bisect_left(idx, i); lo = idx[p-1] if p > 0 else None; hi = idx[p] if p < len(idx) else None
        if lo is None: return tm[hi][0] - (hi-i)*0.3
        if hi is None: return tm[lo][1] + (i-lo)*0.3
        f = (i-lo)/(hi-lo); return tm[lo][1] + f*(tm[hi][0]-tm[lo][1])
    cnt = {}
    for k, o in enumerate(owner): cnt.setdefault(o, []).append(k)
    items = []; lowcov = []
    for k, it in enumerate(olds):
        r = cnt[k]; cov = sum(1 for i in r if tm[i]) / len(r)
        if cov < 0.6: lowcov.append((it["id"], round(cov, 2)))
        items.append({**{kk: it[kk] for kk in ("id", "element", "act", "role")}, "start": round(tt(r[0], 0), 3), "end": round(tt(r[-1], 1), 3), "text": it["text"]})
    items[0]["start"] = 23.0 if items[0]["start"] < 22.8 else items[0]["start"]
    for i, it in enumerate(items):
        lo = items[i-1]["end"] + 0.05 if i else 22.41
        if it["start"] < lo: it["start"] = round(lo, 3)
        if it["end"] < it["start"] + 0.5: it["end"] = round(it["start"] + 0.5, 3)
    print("câu cov<0.6:", len(lowcov), lowcov[:20])

# ---- marker/act: giữ offset cũ
oidx = {it["id"]: it for it in olds}; nidx = {it["id"]: it for it in items}
def next_old(a):
    return next((i for i in olds if i["start"] >= a - 1e-6), None)
markers = []
for m in old["markers"]:
    m = dict(m)
    if m["type"] == "INTRO": markers.append(m); continue
    if m["type"] == "ACT":
        nx = next_old(m["end"]); ns = nidx[nx["id"]]["start"]; m["end"] = round(ns, 3); m["start"] = round(ns - 2.0, 3)
    else:
        nx = next_old(m["at"]); m["at"] = round(nidx[nx["id"]]["start"] - (nx["start"] - m["at"]), 3)
    markers.append(m)
acts = {}
for it in items: acts.setdefault(str(it["act"]), [it["start"], it["end"]])[1] = it["end"]
tail = old["acts"]["5"][1] - olds[-1]["end"]
newacts = {}
ks = sorted(acts)
for j, a in enumerate(ks):
    s = acts[a][0]; e = (acts[ks[j+1]][0] - 2.0) if j+1 < len(ks) else round(items[-1]["end"] + tail, 2)
    newacts[a] = [s, round(e, 2)]
for it in items: it.pop("_trunc", None)
tl = {"total": total, "intro": old["intro"], "items": items, "markers": markers, "acts": newacts}
gaps = [b["start"] - a["end"] for a, b in zip(items, items[1:])]
print("câu đầu", items[0]["start"], "câu cuối end", items[-1]["end"], "total", total, "→ đuôi", round(total - items[-1]["end"], 2), "(VI = 9.80)",
      "· gap min/med/max", round(min(gaps), 2), round(sorted(gaps)[len(gaps)//2], 2), round(max(gaps), 2),
      "· đơn điệu:", all(b["start"] >= a["end"] for a, b in zip(items, items[1:])))
(W / "_t29").mkdir(exist_ok=True)
cand = W / "_t29" / f"timeline_s{SUF}_t29.json.cand"
json.dump(tl, open(cand, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print("ứng viên:", cand)
if A.write:
    (W / "_cu").mkdir(exist_ok=True)
    bak = W / "_cu" / f"timeline_s{SUF}_t29_truoc_20261202.json"
    if not bak.exists(): shutil.copy(TLP, bak)
    shutil.copy(cand, TLP); print("ghi", TLP, "· sao lưu", bak)
