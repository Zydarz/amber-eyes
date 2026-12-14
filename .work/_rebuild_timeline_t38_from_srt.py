# -*- coding: utf-8 -*-
"""Dựng lại timeline_s*_t38.json (240 câu) từ SRT mới 13/12/2026 + script_tap38*.json.

Lý do: timeline trên đĩa là bản 30/11 (VI 1923,65 s) trong khi master mp3 mới
13/12 dài VI 2120,02 s / EN 1987,18 s / JA 2376,29 s -> lệch 161-287 s (T20/H14).
File câu gốc + stems lượt 13/12 không có trên đĩa này; SRT lượt đó còn nguyên
và mỗi câu trong SRT ghép liên tục, ranh giới câu = khoảng nghỉ > 0,25 s.
Căn hàng cue <-> câu kịch bản bằng so khớp chữ đã chuẩn hoá (phải khớp 240/240).
Chạy: py -3 .work/_rebuild_timeline_t38_from_srt.py
"""
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
FF = WORK / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffmpeg.exe"
BACKUP = WORK / "_cu" / "t38_timeline_old_20261214"

LANGS = [
    ("vi", "", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap38/xuat_ban"),
    ("en", "_EN", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap38_EN/xuat_ban"),
    ("ja", "_JA", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap38_JA/xuat_ban"),
]


def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = re.sub(r"^\[[^\]]+\]\s*", "", s.strip())
    return re.sub(r"[^0-9a-z\u00c0-\u1ef9\u3040-\u30ff\u4e00-\u9fff]+", "", s)


def parse_srt(path):
    cues = []
    for block in path.read_text(encoding="utf-8").strip().split("\n\n"):
        lines = block.split("\n")
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", lines[1])
        start = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000
        end = int(m.group(5)) * 3600 + int(m.group(6)) * 60 + int(m.group(7)) + int(m.group(8)) / 1000
        cues.append((start, end, " ".join(lines[2:])))
    return cues


def mp3_duration(path):
    r = subprocess.run([str(FF), "-i", str(path)], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr)
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def rebuild(lang, suf, ep_dir_rel):
    ep_dir = ROOT / ep_dir_rel
    script = json.loads((WORK / f"script_tap38{suf}.json").read_text(encoding="utf-8"))
    mp3 = next(ep_dir.glob(f"*_master.mp3"))
    srt = ROOT / ep_dir_rel / f"Tap38{suf}.srt"
    cues = parse_srt(srt)

    flat = []  # (sentence dict, element dict)
    for e in script:
        for s in e.get("sentences") or []:
            flat.append((s, e))

    items, ci, bad = [], 0, []
    for s, e in flat:
        acc, start = "", None
        while ci < len(cues) and norm(acc) != norm(s["text"]):
            c0, c1, txt = cues[ci]
            if start is None:
                start = c0
            acc += " " + txt
            end = c1
            ci += 1
            if len(norm(acc)) > len(norm(s["text"])) + 2:
                break
        if norm(acc) != norm(s["text"]):
            bad.append(s["id"])
        items.append({
            "id": s["id"], "element": s["id"].split("#")[0], "act": e["act"],
            "role": e.get("role"), "start": round(start, 3), "end": round(end, 3),
            "text": s["text"],
        })
    if ci != len(cues):
        bad.append(f"cue thừa {len(cues) - ci}")
    if bad:
        sys.exit(f"{lang or 'vi'}: căn hàng SRT<->script TRƯỢT ở {bad[:5]} (cues dùng {ci}/{len(cues)})")

    start_of = {it["id"]: it["start"] for it in items}
    markers = [{"type": "INTRO", "start": 0.0, "end": 22.41}]
    pending = []
    for e in script:
        if e["kind"] == "LOI":
            for mk in pending:
                markers.append(mk)
            pending = []
        else:
            nxt = next(
                (st for st, ee in flat if script.index(ee) > script.index(e)),
                None,
            )
            at = start_of[nxt["id"]] if nxt else items[-1]["end"]
            pending.append({"type": e["kind"], "id": e["id"], "at": at, "desc": e.get("desc", "")})
    for mk in pending:
        markers.append(mk)

    acts = {}
    for a in sorted({str(it["act"]) for it in items}):
        sel = [it for it in items if str(it["act"]) == a]
        acts[a] = [sel[0]["start"], sel[-1]["end"]]
    for a in sorted({int(it["act"]) for it in items}):
        if a == min(int(x) for x in acts):
            continue
        first = next(it for it in items if int(it["act"]) == a)["start"]
        markers.append({"type": "ACT", "act": a, "start": round(first - 2.0, 3), "end": first})

    total = round(mp3_duration(mp3), 2)
    out = {"total": total, "intro": 22.41, "items": items, "markers": markers, "acts": acts}
    dest = WORK / f"timeline_s{suf}_t38.json"
    BACKUP.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        shutil.copy2(dest, BACKUP / dest.name)
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    gaps = [round(items[i + 1]["start"] - items[i]["end"], 3) for i in range(len(items) - 1)]
    print(f"{lang.upper()}: {len(items)}/{len(items)} câu khớp chữ 100% · total={total} s "
          f"(= mp3 {mp3.name}) · câu cuối kết thúc {items[-1]['end']} s · "
          f"nghỉ giữa câu min {min(gaps):.2f} max {max(gaps):.2f} · sao lưu cũ -> {BACKUP / dest.name}")


if __name__ == "__main__":
    for lang, suf, epdir in LANGS:
        rebuild(lang, suf, epdir)
