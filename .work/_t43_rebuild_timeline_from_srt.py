# -*- coding: utf-8 -*-
"""Dựng lại timeline_s*_t43.json cho Tập 43 từ SRT MỚI + audio master MỚI (18/12/2026).

Bối cảnh: audio master VI/EN/JA hiện tại (mtime 17-18/12) được dựng lại (sửa intro A17,
đổi độ dài câu) nhưng .work/timeline_s*_t43.json trên đĩa vẫn là bản 08/12 (cũ hơn audio
9,2 s / 0,76 s / 3,4 s). SRT hiện tại (17-18/12) lại khớp audio mới:
    last_cue_end + 9.6 s == thời lượng master (cả 3 ngôn ngữ, sai số 0,00 s).
Vì vậy lấy lại mốc câu từ SRT (cùng phép tách cue của subtitles.py), rồi dựng lại
items/markers/acts theo đúng cấu trúc timeline cũ. 7 câu JA bị SRT cắt hiển thị 6 s
(single-part cue bị cap) được ước lượng mốc kết từ đường bao master (RMS 20 ms).

Chạy: py -3 .work/_t43_rebuild_timeline_from_srt.py [--dry]
"""
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
sys.path.insert(0, str(WORK))
FF = WORK / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffmpeg.exe"

LANGS = {
    "vi": {"srt": ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/Tap43.srt",
           "master": ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43/xuat_ban/Tap43_master.wav",
           "tf": "timeline_s_t43.json"},
    "en": {"srt": ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/xuat_ban/Tap43_EN.srt",
           "master": ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_EN/xuat_ban/Tap43_EN_master.wav",
           "tf": "timeline_s_EN_t43.json"},
    "ja": {"srt": ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/xuat_ban/Tap43_JA.srt",
           "master": ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/xuat_ban/Tap43_JA_master.wav",
           "tf": "timeline_s_JA_t43.json"},
}

# 7 câu JA chỉ có 1 cue bị cap 6,0 s -> mốc kết ước lượng từ đường bao master (RMS 20 ms,
# cuối đoạn có tiếng trước khoảng lặng/BGM). Đo bằng phân tích tail 50 ms ngày 18/12/2026.
JA_CAP_END = {
    "2.06#12": 762.83,
    "3.09#5": 1356.50,
    "3.09#8": 1381.47,
    "4.03#9": 1544.82,
    "4.04#2": 1561.70,
    "4.09#7": 1804.86,
    "5.05#7": 2179.81,   # st + 6,0 (giữ đúng cận dưới của cap)
}


def parse_srt(p):
    txt = Path(p).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    cues = []
    for blk in re.split(r"\n\s*\n", txt.strip()):
        lines = blk.split("\n")
        if len(lines) < 3:
            continue
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", lines[1])
        if not m:
            continue
        g = list(map(int, m.groups()))
        a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        cues.append((a, b, " ".join(x.strip() for x in lines[2:]).strip()))
    return cues


def make_split(JA):
    MAXC = 40 if JA else 84

    def split_text(t, maxc=MAXC):
        t = t.strip()
        if len(t) <= maxc:
            return [t]
        mid = len(t) / 2
        pattern = r"[,;:–—―…、。』」）\)]\s*" if JA else r"[,;:–—]\s*"
        cuts = [m.end() for m in re.finditer(pattern, t) if 0 < m.end() < len(t) and (not JA or 3 <= m.end() <= len(t) - 3)]
        if not cuts:
            cuts = [m.start() for m in re.finditer(r"\s", t) if 0 < m.start() < len(t)]
        if not cuts:
            cuts = [int(mid)]
        c = min(cuts, key=lambda k: abs(k - mid))
        left = t[:c].strip()
        right = t[c:].strip()
        if not left:
            return split_text(right, maxc)
        if not right:
            return split_text(left, maxc)
        return split_text(left, maxc) + split_text(right, maxc)

    return split_text


def master_dur(path):
    r = subprocess.run([str(FF) + "probe" if False else str(FF).replace("ffmpeg.exe", "ffprobe.exe"),
                        "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def map_boundary(old_val, old_prev_end, old_next_start, new_prev_end, new_next_start):
    """Giữ nguyên độ lệch so với mốc gần nhất (end câu trước hoặc start câu sau)."""
    if old_prev_end is None:
        return new_next_start + (old_val - old_next_start)
    if old_next_start is None:
        return new_prev_end + (old_val - old_prev_end)
    d_prev = old_val - old_prev_end
    d_next = old_val - old_next_start
    if abs(d_prev) <= abs(d_next):
        return new_prev_end + d_prev
    return new_next_start + d_next


def rebuild(lang, dry=False):
    cfg = LANGS[lang]
    os.environ["AE_EP"] = "43"
    os.environ["AE_LANG"] = lang
    import edition
    importlib.reload(edition)
    TAG = edition.SUB_TAG

    old = json.loads((WORK / cfg["tf"]).read_text(encoding="utf-8"))
    cues = parse_srt(cfg["srt"])
    split_text = make_split(lang == "ja")
    items = old["items"]
    old_items = [dict(it) for it in items]

    prev_el, pos = None, 0
    new_starts, new_ends, capped_last = {}, {}, []
    for it in items:
        parts = split_text(it["text"])
        if it["element"] != prev_el:
            parts = split_text(parts[0], (40 if lang == "ja" else 84) - len(TAG[it["role"]]) - 3) + parts[1:]
        chunk = cues[pos:pos + len(parts)]
        if len(chunk) != len(parts):
            raise SystemExit(f"[{lang}] thiếu cue tại {it['id']}")
        total = sum(len(p) for p in parts)
        st = chunk[0][0]
        last_a, last_b = chunk[-1][0], chunk[-1][1]
        cap = abs((last_b - last_a) - 6.0) < 0.0005
        if not cap:
            en = last_b
        elif len(parts) >= 2:
            # các mốc start của cue KHÔNG bị cap -> nội suy tổng thời lượng câu
            prefix = sum(len(p) for p in parts[:-1])
            dur = (last_a - st) * total / prefix
            en = st + dur
        else:
            capped_last.append(it["id"])
            en = JA_CAP_END.get(it["id"], st + 6.0)
        new_starts[it["id"]] = round(st, 3)
        new_ends[it["id"]] = round(en, 3)
        pos += len(parts)
        prev_el = it["element"]
    if pos != len(cues):
        raise SystemExit(f"[{lang}] còn {len(cues) - pos} cue chưa dùng")

    # items mới
    for it in items:
        it["start"] = new_starts[it["id"]]
        it["end"] = new_ends[it["id"]]
    # kiểm tra đơn điệu
    for i in range(1, len(items)):
        if items[i]["start"] < items[i - 1]["end"] - 0.01:
            raise SystemExit(f"[{lang}] chồng mốc {items[i-1]['id']} / {items[i]['id']}")

    # bản đồ câu cũ -> câu mới theo id để ánh xạ biên
    old_by_id = {it["id"]: it for it in old_items}
    new_by_id = {it["id"]: it for it in items}

    # mốc biên cũ cho từng marker
    old_sorted = old_items
    def old_neighbors(t, use_end=False):
        prev_it = None
        next_it = None
        for o in old_sorted:
            if o["end"] <= t + 1e-6:
                prev_it = o
            if o["start"] >= t - 1e-6:
                next_it = o
                break
        return (prev_it, next_it)

    last_old = old_sorted[-1]
    last_new = new_by_id[last_old["id"]]
    total = round(last_new["end"] + 9.6, 3)
    mdur = master_dur(cfg["master"])
    diff = abs(mdur - total)

    # acts
    act_ids = {}
    for it in items:
        act_ids.setdefault(it["act"], []).append(it["id"])
    acts = {}
    act_markers = {}
    for a in sorted(act_ids):
        first_id = act_ids[a][0]
        a_start = new_by_id[first_id]["start"]
        if a < 5:
            last_id = act_ids[a][-1]
            prev_end = new_by_id[last_id]["end"]
            # ACT k+1 start: giữ độ lệch cũ so với prev end
            old_am = next(m for m in old["markers"] if m["type"] == "ACT" and m["act"] == a + 1)
            old_prev_end = old_by_id[last_id]["end"]
            old_next_start = old_by_id[act_ids[a + 1][0]]["start"]
            new_am_start = map_boundary(old_am["start"], old_prev_end, old_next_start, prev_end, new_by_id[act_ids[a + 1][0]]["start"])
            new_am_end = new_by_id[act_ids[a + 1][0]]["start"]
            act_markers[a + 1] = (round(new_am_start, 3), round(new_am_end, 3))
            acts[str(a)] = [round(a_start, 3), round(new_am_start, 3)]
        else:
            old_end_val = old["acts"]["5"][1]   # = last old item end + 0.6
            old_last_end = old_by_id[act_ids[5][-1]]["end"]
            acts["5"] = [round(a_start, 3), round(last_new["end"] + (old_end_val - old_last_end), 3)]

    markers = []
    for m in old["markers"]:
        m2 = dict(m)
        if m["type"] == "INTRO":
            pass
        elif m["type"] == "ACT":
            a = m["act"]
            if a in act_markers:
                m2["start"], m2["end"] = act_markers[a]
        elif "at" in m:
            prev_old, next_old = old_neighbors(m["at"])
            if prev_old is not None or next_old is not None:
                old_pe = prev_old["end"] if prev_old else None
                old_ns = next_old["start"] if next_old else None
                new_pe = new_by_id[prev_old["id"]]["end"] if prev_old else None
                new_ns = new_by_id[next_old["id"]]["start"] if next_old else None
                m2["at"] = round(map_boundary(m["at"], old_pe, old_ns, new_pe, new_ns), 3)
        elif "start" in m and "end" in m:
            # NGHI: ánh xạ riêng start/end theo biên gần nhất
            for k in ("start", "end"):
                t = m[k]
                prev_old, next_old = old_neighbors(t)
                old_pe = prev_old["end"] if prev_old else None
                old_ns = next_old["start"] if next_old else None
                new_pe = new_by_id[prev_old["id"]]["end"] if prev_old else None
                new_ns = new_by_id[next_old["id"]]["start"] if next_old else None
                m2[k] = round(map_boundary(t, old_pe, old_ns, new_pe, new_ns), 3)
        markers.append(m2)

    out = {"total": total, "intro": old["intro"], "items": items, "markers": markers, "acts": acts}

    print(f"=== {lang.upper()}  {cfg['tf']} ===")
    print(f"  total mới {total:.3f} s · master {mdur:.3f} s · lệch {diff:.3f} s")
    print(f"  item đầu {items[0]['id']} {items[0]['start']}-{items[0]['end']} · cuối {items[-1]['id']} {items[-1]['start']}-{items[-1]['end']}")
    print(f"  cue cap cuối câu: {len(capped_last)} {capped_last}")
    print(f"  acts: {acts}")
    for m in markers:
        if m["type"] in ("NGHI", "ACT"):
            print("   ", m)
    if diff > 0.02:
        raise SystemExit(f"[{lang}] LỆCH total vs master {diff:.3f}s > 0.02 -> dừng")
    if dry:
        return
    # sao lưu bản cũ (L5)
    bdir = WORK / "_cu" / "t43_timeline_cu_20261218"
    bdir.mkdir(parents=True, exist_ok=True)
    bak = bdir / cfg["tf"]
    if not bak.exists():
        shutil.copy2(WORK / cfg["tf"], bak)
        print("  đã sao lưu bản cũ ->", bak)
    (WORK / cfg["tf"]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("  đã ghi", WORK / cfg["tf"])


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    for lg in ("vi", "en", "ja"):
        rebuild(lg, dry=dry)
    print("XONG", "(dry)" if dry else "")
