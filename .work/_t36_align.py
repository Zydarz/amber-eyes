#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng lại timeline Tập 32 khớp đúng audio master (VI/EN/JA).

Cơ sở đo (đã kiểm chứng bằng ASR cửa sổ ngắn theo H30):
  · Audio master 12/12 KHÁC timeline cũ 30/11: cùng bộ TTS, nhưng KHOẢNG NGHỈ giữa
    câu đã đổi ⇒ mọi câu dồn lệch dần (VI +29 s · EN +9 s · JA −62 s ở câu cuối).
  · Thời lượng từng câu GIỮ NGUYÊN (Δ trung vị −0,19 s) ⇒ chỉ dời ĐẦU câu.
  · Mốc đầu câu = ASR (đã đối chiếu độc lập: EN +9,2 s · VI +29,1 s · JA −61…−64 s).

Cách dựng:
  1. ASR (4-gram, bỏ phiếu theo đường chéo) ⇒ mốc đầu câu thô.
  2. Làm mượt (trung vị cửa sổ ±5) ⇒ đường trượt.
  3. Neo 2 đầu bằng AUDIO THẬT: câu đầu bắt đầu đúng từ từ đầu tiên ASR nghe được,
     câu cuối kết thúc đúng từ từ cuối ASR nghe được (⇒ tổng = thời lượng file).
  4. Trộn sai lệch còn lại tuyến tính giữa 2 neo ⇒ đường trượt trơn, không lệch cục bộ.
  5. new_start = old_start + trượt · new_end = new_start + thời lượng cũ.

    py -3 .work/_t36_align.py en|ja  (bản sao _t32_align.py cho Tập 36, ASR _t36_asr_win_*)
"""
import json
import re
import subprocess
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}
K, W = 4, 5

# --- đổi chữ số → chữ (bản sao .work/tts_sentences.py) để kịch bản (viết số bằng chữ)
#     và ASR (viết số bằng số) khớp nhau — lệch số làm vỡ đường chéo 4-gram.
_DG = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]


def _lt100(n, full):
    if n < 10:
        return ("lẻ " if full else "") + _DG[n] if (n or not full) else ""
    t, u = divmod(n, 10)
    s = "mười" if t == 1 else _DG[t] + " mươi"
    if u == 0:
        return s
    if u == 5:
        return s + " lăm"
    if u == 1 and t > 1:
        return s + " mốt"
    if u == 4 and t > 1:
        return s + " tư"
    return s + " " + _DG[u]


def _lt1000(n, full):
    h, r = divmod(n, 100)
    if h == 0 and not full:
        return _lt100(r, False)
    s = _DG[h] + " trăm"
    return s + (" " + _lt100(r, True) if r else "")


def vi_number(n):
    if n == 0:
        return "không"
    parts, units, groups = [], ["", " nghìn", " triệu", " tỷ"], []
    while n:
        n, g = divmod(n, 1000)
        groups.append(g)
    for i in range(len(groups) - 1, -1, -1):
        g = groups[i]
        if g:
            parts.append(_lt1000(g, i != len(groups) - 1) + units[i])
    return " ".join(parts)


def num2words(text):
    text = re.sub(r"\d{1,3}(?:\.\d{3})+(?!\d)", lambda m: vi_number(int(m.group(0).replace(".", ""))), text)
    text = re.sub(r"(?<![\d@])(\d+)[.,](\d{1,2})(?!\d)",
                  lambda m: f"{vi_number(int(m.group(1)))} phẩy {vi_number(int(m.group(2)))}", text)
    return re.sub(r"(?<!@)\d+(?!@)", lambda m: vi_number(int(m.group(0))), text)


def toks(t, ja=False, num=False):
    if num:
        t = num2words(t)
    t = unicodedata.normalize("NFKC", t).lower()
    t = re.sub(r"[^\w\s]", " ", t, flags=re.UNICODE)
    t = re.sub(r"\s+", " ", t).strip()
    if ja:
        return [c for c in t.replace(" ", "")]
    return t.split()


def asr_tokens(words, ja, num):
    out = []
    for w in words:
        ts = toks(w["w"], ja, num)
        if not ts:
            continue
        s, e = float(w["s"]), float(w["e"])
        n = len(ts)
        for i, t in enumerate(ts):
            out.append((t, round(s + (e - s) * i / n, 3), round(s + (e - s) * (i + 1) / n, 3)))
    return out


def smooth(vals):
    out = []
    n = len(vals)
    for i in range(n):
        win = [vals[j] for j in range(max(0, i - W), min(n, i + W + 1)) if vals[j] is not None]
        out.append(sorted(win)[len(win) // 2] if win else None)
    return out


def main():
    lang = sys.argv[1]
    ja = lang == "ja"
    num = (lang == "vi")
    suf = SUF[lang]
    tl_path = ROOT / f".work/timeline_s{suf}_t36.json"
    tl = json.loads(tl_path.read_text(encoding="utf-8"))
    words = json.loads((ROOT / f".work/_t36_asr_win_{lang}.json").read_text(encoding="utf-8"))
    atoks = asr_tokens(words, ja, num)
    atime = [t[1] for t in atoks]
    items = tl["items"]
    n = len(items)
    print(f"[{lang}] ASR {len(words)} từ → {len(atoks)} token · timeline cũ {tl['total']}s · {n} câu")

    stoks = [toks(it["text"], ja, num) for it in items]
    idx = defaultdict(list)
    for i in range(len(atoks) - K + 1):
        idx[tuple(t[0] for t in atoks[i:i + K])].append(i)

    # ---- 1. mốc đầu câu thô: bỏ phiếu theo đường chéo 4-gram
    raw = []
    for i, st in enumerate(stoks):
        offs = defaultdict(int)
        if len(st) >= K:
            for g in range(len(st) - K + 1):
                for q in idx.get(tuple(st[g:g + K]), ()):
                    offs[q - g] += 1
        if not offs:
            raw.append(None)
            continue
        b, _ = max(offs.items(), key=lambda kv: kv[1])
        pairs = [(g, q) for g in range(len(st) - K + 1)
                 for q in idx.get(tuple(st[g:g + K]), ()) if abs((q - g) - b) <= 3]
        tokmap, lastv = {}, -1
        for g, q in sorted(pairs):
            for j in range(g, min(g + K, len(st))):
                v = q + (j - g)
                if v > lastv:
                    tokmap[j] = v
                    lastv = v
        if not tokmap:
            raw.append(None)
            continue
        st_ = tokmap.get(0)
        if st_ is None:
            j0 = min(tokmap)
            st_ = tokmap[j0] - min(j0, 5)      # KHÔNG ngoại suy quá xa
        raw.append(atime[max(0, min(st_, len(atime) - 1))])

    shift = [None if raw[i] is None else raw[i] - items[i]["start"] for i in range(n)]
    sm = smooth(shift)

    # ---- 2. neo 2 đầu bằng AUDIO THẬT (bỏ phần intro — ASR hay "nghe" nhạc intro ra chữ)
    floor_t = items[0]["start"] - 0.3
    first_word = min((t[1] for t in atoks if t[1] >= floor_t), default=items[0]["start"])
    last_word = max((t[2] for t in atoks), default=items[-1]["end"])
    d0 = first_word - items[0]["start"]
    dur_last = items[-1]["end"] - items[-1]["start"]
    dN = (last_word - dur_last) - items[-1]["start"]
    print(f"  neo: đầu {first_word:.2f}s (lệch {d0:+.2f}) · cuối {last_word:.2f}s (lệch {dN:+.2f}) · "
          f"trượt làm mượt: đầu {sm[0]:+.2f} · cuối {sm[-1]:+.2f}")

    drift = []
    for i in range(n):
        base = sm[i]
        if base is None:
            base = d0 + (dN - d0) * i / max(1, n - 1)
        w = i / max(1, n - 1)
        drift.append(base + (d0 - (sm[0] if sm[0] is not None else d0)) * (1 - w)
                   + (dN - (sm[-1] if sm[-1] is not None else dN)) * w)

    # ---- 3. dựng timeline mới
    rows = []
    new = []
    for i, it in enumerate(items):
        s = round(it["start"] + drift[i], 3)
        e = round(s + (it["end"] - it["start"]), 3)
        rows.append({"id": it["id"], "ok": raw[i] is not None, "start": s, "end": e,
                     "shift": round(drift[i], 2),
                     "asr_start": None if raw[i] is None else round(raw[i], 3),
                     "dur_old": round(it["end"] - it["start"], 2)})
        new.append({**it, "start": s, "end": e})
    # kẹp: không câu nào chồng câu sau
    for i in range(n - 1):
        if new[i]["end"] > new[i + 1]["start"] - 0.10:
            new[i]["end"] = round(new[i + 1]["start"] - 0.10, 3)
            rows[i]["end"] = new[i]["end"]

    import statistics as st_
    gaps = [round(new[i + 1]["start"] - new[i]["end"], 3) for i in range(n - 1)]
    gbad = [(items[i]["id"], items[i + 1]["id"], g) for i, g in enumerate(gaps) if g < 0.05 or g > 3.2]
    sh = [r["shift"] for r in rows]
    print(f"  ĐỘ LỆCH đầu-câu: đầu {sh[0]:+.2f} · 1/4 {sh[n//4]:+.2f} · giữa {sh[n//2]:+.2f} · "
          f"3/4 {sh[3*n//4]:+.2f} · cuối {sh[-1]:+.2f}")
    print(f"  KHOẢNG nghỉ: trung vị {st_.median(gaps):+.2f}s · min {min(gaps):+.2f} · max {max(gaps):+.2f} "
          f"· ngoài [0,05;3,2]: {len(gbad)}")
    for x in gbad[:8]:
        print("     ", x)
    print(f"  lời cuối {new[-1]['end']:.2f}s · tổng {new[-1]['end'] + 9.1:.2f}s")
    (ROOT / f".work/_t36_align_{lang}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

    if len(gbad) > n * 0.04:
        print(f"  !! CHƯA ĐẠT ({len(gbad)} khoảng nghỉ ngoài giới hạn) — không ghi timeline")
        return

    acts = {}
    for a in sorted({str(i["act"]) for i in new}):
        g = [i for i in new if str(i["act"]) == a]
        acts[a] = [g[0]["start"], round(g[-1]["end"] + 0.8, 2)]
    markers = []
    for m in tl.get("markers", []):
        nm = dict(m)
        if m["type"] == "INTRO":
            markers.append(nm)
            continue
        old_t = m.get("at", m.get("start"))
        prev = [i for i in tl["items"] if i["end"] <= old_t + 0.01]
        base = prev[-1] if prev else tl["items"][0]
        newprev = [i for i in new if i["id"] == base["id"]][0]
        if m["type"] == "ACT":
            nm["start"] = round(newprev["end"], 3)
            nm["end"] = round(newprev["end"] + 2.0, 3)
        elif m["type"] in ("BGM", "SFX"):
            nm["at"] = round(newprev["end"], 3)
        elif m["type"] == "NGHI":
            sec = m["end"] - m["start"]
            nm["start"] = round(newprev["end"], 3)
            nm["end"] = round(newprev["end"] + sec, 3)
        markers.append(nm)
    FP = ROOT / ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe"
    mp3 = ROOT / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap36{suf}/xuat_ban/Tap36{suf}_master.mp3"
    total = float(subprocess.run([str(FP), "-v", "error", "-show_entries", "format=duration",
                                  "-of", "default=nw=1:nk=1", str(mp3)],
                                 capture_output=True, text=True).stdout.strip())
    newtl = {"total": round(total, 3), "intro": tl.get("intro", 22.41), "items": new,
             "markers": markers, "acts": acts}
    bak = ROOT / f".work/_cu/t36_timeline_20261212/timeline_s{suf}_t36.json"
    bak.parent.mkdir(parents=True, exist_ok=True)
    if not bak.exists():
        bak.write_text(tl_path.read_text(encoding="utf-8"), encoding="utf-8")
    tl_path.write_text(json.dumps(newtl, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  ĐÃ GHI {tl_path.name} · total {newtl['total']}s (cũ {tl['total']}s)")


if __name__ == "__main__":
    main()
