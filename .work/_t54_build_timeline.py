# -*- coding: utf-8 -*-
"""Dựng timeline_s[_EN|_JA]_t54.json cho Tập 54 VI (29/12/2026).

Audio master VI/EN/JA được dựng ở máy khác (Higgs/Mac), chỉ giao master + SRT + CanNghe_*.md,
KHÔNG giao timeline. Mốc BẮT ĐẦU từng câu = cột «Mốc» của CanNghe (đo trên master thật);
mốc KẾT THÚC = cuối cue SRT cuối cùng bắt đầu trước câu kế tiếp (SRT cùng lượt dựng với master).
total = thời lượng master (T20). Văn bản câu lấy từ script_tap54*.json (kịch bản gốc, G6).
Chạy: py -3 .work/_t54_build_timeline.py
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
W = ROOT / ".work"
FF = W / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffprobe.exe"
R = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham"
LANGS = {
    "vi": dict(d="Tap54", n="Tap54", cn="CanNghe_Tap54_higgs.md", sc="script_tap54.json", tf="timeline_s_t54.json"),
    "en": dict(d="Tap54_EN", n="Tap54_EN", cn="CanNghe_Tap54_EN_higgs.md", sc="script_tap54_EN.json", tf="timeline_s_EN_t54.json"),
    "ja": dict(d="Tap54_JA", n="Tap54_JA", cn="CanNghe_Tap54_JA_higgs.md", sc="script_tap54_JA.json", tf="timeline_s_JA_t54.json"),
}
N_ELEMENT = {"1.09": "N1", "3.07": "N1", "4.05": "N1", "5.08": "N1"}
INTRO = 22.41


def norm(t):
    t = re.sub(r"^\[[^\]]*\]\s*", "", t.strip())
    return re.sub(r"[\s\u3000]+", "", t)


def parse_srt(p):
    txt = Path(p).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    out = []
    for blk in re.split(r"\n\s*\n", txt.strip()):
        ln = blk.split("\n")
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", ln[1]) if len(ln) > 2 else None
        if m:
            g = list(map(int, m.groups()))
            out.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, " ".join(ln[2:])))
    return out


def moc(p):
    res = {}
    for ln in Path(p).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+):(\d+(?:\.\d+)?)\s*\|\s*(\d+\.\d+#\d+)\s*\|", ln)
        if m:
            res[m.group(3)] = int(m.group(1)) * 60 + float(m.group(2))
    return res


def dur(p):
    return float(subprocess.run([str(FF), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True, check=True).stdout.strip())


for lg, c in [(k, v) for k, v in LANGS.items() if k == "vi"]:
    base = R / c["d"] / "xuat_ban"
    els = json.loads((W / c["sc"]).read_text(encoding="utf-8"))
    els = els if isinstance(els, list) else els["elements"]
    mk = {}  # CanNghe EN đo trước khi chèn 0,8 s nghỉ ⇒ lệch −0,8 s so master; SRT đúng
    cues = parse_srt(base / f"{c['n']}.srt")
    master = dur(base / f"{c['n']}_master.mp3")
    items, sents = [], []
    for e in els:
        for s in e.get("sentences", []):
            role = N_ELEMENT.get(e["id"], e["role"]) if e["role"] == "N" else e["role"]
            sents.append((e, s, role))
    # câu CanNghe không liệt kê (chỉ liệt kê câu cần nghe) => lấy mốc từ cue SRT mở đầu câu (khớp tiền tố văn bản)
    filled = []
    prev = 22.0 - 0.5
    for _, s, _r in sents:
        if s["id"] in mk:
            prev = mk[s["id"]]
            continue
        nt = norm(s["text"])
        c0 = next((a for a, b, t in cues if a >= prev + 0.5 and len(norm(t)) >= 4 and nt.startswith(norm(t)[:min(len(norm(t)), 14)])), None)
        if c0 is None:
            sys.exit(f"[{lg}] không tìm được cue mở đầu cho {s['id']}")
        mk[s["id"]] = c0
        prev = c0
        filled.append(s["id"])
    starts = [mk[s["id"]] for _, s, _ in sents]
    for i, (e, s, role) in enumerate(sents):
        nxt = starts[i + 1] if i + 1 < len(sents) else 1e9
        cs = [b for a, b, _t in cues if starts[i] - 0.15 <= a < nxt - 0.15]
        if not cs:
            sys.exit(f"[{lg}] không có cue SRT cho {s['id']}")
        end = min(max(cs), nxt - 0.05)
        if end <= starts[i]:
            sys.exit(f"[{lg}] end<=start {s['id']}")
        items.append({"id": s["id"], "element": e["id"], "act": e["act"], "role": role,
                      "start": round(starts[i], 3), "end": round(end, 3), "text": s["text"]})
    for a, b in zip(items, items[1:]):
        if b["start"] < a["end"] - 0.01:
            sys.exit(f"[{lg}] chồng mốc {a['id']}/{b['id']}")
    total = round(master, 3)
    # acts / markers
    acts_first = {}
    for it in items:
        acts_first.setdefault(it["act"], it)
    markers = [{"type": "INTRO", "start": 0.0, "end": INTRO}]
    acts = {}
    last_of = {a: [x for x in items if x["act"] == a][-1] for a in acts_first}
    for a in sorted(acts_first):
        f = acts_first[a]
        if a < 5:
            ms = round(max(last_of[a]["end"], acts_first[a + 1]["start"] - 2.0), 3)
            me = acts_first[a + 1]["start"]
            markers.append({"type": "ACT", "act": a + 1, "start": ms, "end": me})
            acts[str(a)] = [f["start"], ms]
        else:
            acts["5"] = [f["start"], round(last_of[5]["end"] + 0.6, 3)]
    first_item_of_el = {}
    for it in items:
        first_item_of_el.setdefault(it["element"], it)
    nxt_el = lambda eid: next((first_item_of_el[x["id"]] for x in els if x.get("sentences") and x["id"] > eid
                                and x["id"] in first_item_of_el and tuple(map(int, x["id"].split("."))) > tuple(map(int, eid.split(".")))), None)
    for e in els:
        if e.get("kind") in ("BGM", "SFX"):
            n = nxt_el(e["id"])
            if n:
                markers.append({"type": e["kind"], "id": e["id"], "at": n["start"], "desc": e.get("desc", "")})
    markers.sort(key=lambda m: m.get("at", m.get("start", 0)))
    out = {"total": total, "intro": INTRO, "items": items, "markers": markers, "acts": acts}
    (W / c["tf"]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    last = items[-1]
    print(f"[{lg}] điền từ SRT: {len(filled)} câu")
    print(f"[{lg}] {c['tf']}: {len(items)} câu · total {total} s (master wav) · câu cuối {last['id']} {last['start']}→{last['end']} "
          f"(đuôi {total - last['end']:.2f} s) · acts {acts}")
