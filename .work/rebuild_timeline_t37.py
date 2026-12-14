#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng lại timeline Tập 37 từ .srt gốc (12/12/2026).

Vì sao: master 3 ngôn ngữ đã trộn xong (Higgs, máy Mac) nhưng timeline_s_*_t37.json
trên máy này là bản cũ lệch master hàng trăm giây (VI/EN) hoặc thiếu (JA).
File .srt trong xuat_ban sinh từ timeline cuối: cue đầu của mỗi câu có start
TRÙNG KHỚP mốc CanNghe (đã kiểm 190/190 VI, 65/65 EN, 118/118 JA).
Script gom cue -> câu gốc (theo tts_manifest display), kiểm chứng với mốc,
căn nối EN/JA về 221 mã VN, ghi timeline_s_t37.json / _EN_ / _JA_,
và sinh lại .srt với thẻ vai đúng (bản cũ VI mang thẻ LUẬT SƯ/NHÀ TANG LỄ của
cấu hình cũ trước khi sửa nhầm số tập 11/12).

Dùng:  py -3 .work/rebuild_timeline_t37.py          (chạy thử, không ghi)
       py -3 .work/rebuild_timeline_t37.py --write  (ghi timeline + srt)
"""
import json, re, statistics, subprocess, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"
FFPROBE = WORK / "ffmpeg" / "ffmpeg-n9.0-latest-win64-lgpl-shared-9.0" / "bin" / "ffprobe.exe"
N_ELEMENT = {"1.05": "N2", "2.03": "N1", "3.05": "N2"}  # edition EPISODES["37"]

# --- căn nối native -> VN (phân tích 12/12/2026 từ văn bản kịch bản) ---
# EN tách ở "Mr./Mrs." -> gộp mảnh; JA tách 1 câu thành 2 hoặc gộp 2 câu thành 1.
EN_GROUPS = {
    "1.05": [[1], [2, 3], [4], [5], [6], [7, 8], [9], [10]],
    "3.02": [[1], [2], [3], [4, 5], [6], [7], [8], [9], [10], [11], [12], [13], [14, 15], [16]],
    "3.04": [[1], [2, 3], [4, 5], [6, 7], [8], [9], [10], [11], [12], [13, 14], [15], [16], [17]],
    "3.05": [[1], [2, 3], [4, 5], [6], [7], [8], [9], [10], [11]],
    "4.03": [[1], [2], [3], [4, 5], [6], [7], [8], [9], [10], [11], [12]],
    "4.04": [[1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13, 14], [15], [16], [17]],
    "5.05": [[1], [2], [3], [4, 5], [6], [7]],
}
JA_GROUPS = {
    "2.03": [[1], [2], [3], [4], [5], [6], [7], [8], [9], [10], [11, 12], [13], [14]],
    "4.02": [[1], [2], [3], [4], [5], [6, 7], [8]],
    "4.04": [[1], [2], [3], [4, 5], [6], [7], [8], [9], [10], [11], [12], [13], [14], [15], [16], [17]],
    # 3.04: JA#7 gộp VI#7+VI#8 -> tách theo tỉ lệ ký tự tại "クエンさんは通りへ" (cùng shot 3-095)
    "3.04": [[1], [2], [3], [4], [5], [6], ["7a"], ["7b"], [8], [9], [10], [11], [12]],
}
TAG = {
    "vi": {"H": "HOST", "D": "ĐIỀU TRA VIÊN", "C": "CHUYÊN GIA TÂM LÝ", "N1": "BẠN THÂN", "N2": "NGƯỜI DÂN"},
    "en": {"H": "HOST", "D": "INVESTIGATOR", "C": "PSYCHOLOGIST", "N1": "CLOSE FRIEND", "N2": "BUI CHU RESIDENT"},
    "ja": {"H": "ホスト", "D": "捜査官", "C": "心理学者", "N1": "親友", "N2": "ブイチュー住民"},
}
LANGS = {
    "vi": dict(script="script_tap37.json", manifest="tts_manifest_t37.json",
               srt="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/Tap37.srt",
               wav="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/Tap37_master.wav",
               cannghe="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37/xuat_ban/CanNghe_Tap37_higgs.md",
               out="timeline_s_t37.json", joiner=" ", groups={}),
    "en": dict(script="script_tap37_EN.json", manifest="tts_manifest_EN_t37.json",
               srt="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN.srt",
               wav="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/Tap37_EN_master.wav",
               cannghe="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_EN/xuat_ban/CanNghe_Tap37_EN_higgs.md",
               out="timeline_s_EN_t37.json", joiner=" ", groups=EN_GROUPS),
    "ja": dict(script="script_tap37_JA.json", manifest="tts_manifest_JA_t37.json",
               srt="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA.srt",
               wav="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/Tap37_JA_master.wav",
               cannghe="02_SAN_XUAT/Ho_So_Toi_Pham/Tap37_JA/xuat_ban/CanNghe_Tap37_JA_higgs.md",
               out="timeline_s_JA_t37.json", joiner="", groups=JA_GROUPS),
}


def ts_parse(x):
    m = re.match(r"(\d+):(\d+):(\d+)[.,](\d+)", x.strip())
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4).ljust(3, "0")[:3]) / 1000


def parse_srt(path):
    txt = Path(path).read_text(encoding="utf-8", errors="replace")
    cues = []
    for block in re.split(r"\n\s*\n", txt.strip()):
        lines = block.strip().splitlines()
        ti = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if ti is None:
            continue
        a, b = lines[ti].split("-->")
        text = " ".join(" ".join(lines[ti + 1:]).split())
        text = re.sub(r"^\[[^\]]+\]\s*", "", text)
        cues.append({"start": ts_parse(a), "end": ts_parse(b), "text": text})
    return cues


def cannghe_mok(path):
    out = {}
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        m = re.match(r"^(\d+):([0-5]\d(?:\.\d+)?)$", cells[0])
        if m and re.match(r"^\d+\.\d\d#\d+$", cells[1]):
            out[cells[1]] = int(m.group(1)) * 60 + float(m.group(2))
    return out


def norm(s):
    return "".join(s.split())


def norm2(s):
    """norm + bỏ chú thích trong ngoặc (SRT JA gốc lược phần (Displaced Aggression) v.v.)."""
    s = re.sub(r"\([^)]*\)", "", s)
    s = re.sub(r"（[^）]*）", "", s)
    return norm(s)


def group_cues(cues, sentences):
    """sentences: [(id, display)] theo thứ tự. Trả [(start,end)] mỗi câu."""
    groups, ci = [], 0
    for sid, disp in sentences:
        target = norm2(disp)
        acc, first = "", None
        while ci < len(cues):
            if first is None:
                first = cues[ci]
            acc += norm2(cues[ci]["text"])
            last = cues[ci]
            ci += 1
            if acc == target:
                break
            if not target.startswith(acc):
                raise SystemExit(f"GOM CUE LỆCH tại {sid}: tích lũy {acc[:80]!r} không phải đầu của {target[:80]!r}")
        else:
            raise SystemExit(f"HẾT CUE giữa câu {sid}")
        if acc != target:
            raise SystemExit(f"CÂU {sid}: gom không khớp (acc {len(acc)} vs target {len(target)} ký tự)")
        groups.append((first["start"], last["end"]))
    if ci != len(cues):
        raise SystemExit(f"Thừa {len(cues) - ci} cue sau câu cuối")
    return groups


def pause_stats(items):
    gaps = [items[i + 1]["start"] - items[i]["end"] for i in range(len(items) - 1)]
    return statistics.median(gaps), sum(1 for g in gaps if g < 0.4), len(gaps), min(gaps), max(gaps)


def build_native(lang, cfg):
    script = json.loads((WORK / cfg["script"]).read_text(encoding="utf-8"))
    man = {m["id"]: m for m in json.loads((WORK / cfg["manifest"]).read_text(encoding="utf-8"))}
    sentences, meta = [], {}
    for e in script:
        if e["kind"] != "LOI":
            continue
        role = N_ELEMENT.get(e["id"], e["role"])
        for s in e["sentences"]:
            sentences.append((s["id"], man[s["id"]]["display"]))
            meta[s["id"]] = dict(element=e["id"], act=e["act"], role=man[s["id"]].get("role", role),
                                 text=man[s["id"]]["display"])
            assert meta[s["id"]]["role"] == role, (s["id"], meta[s["id"]]["role"], role)
    cues = parse_srt(ROOT / cfg["srt"])
    groups = group_cues(cues, sentences)
    items = []
    for (sid, _disp), (a, b) in zip(sentences, groups):
        m = meta[sid]
        items.append({"id": sid, "element": m["element"], "act": m["act"], "role": m["role"],
                      "start": round(a, 3), "end": round(b, 3), "text": m["text"]})
    return script, items, cues


def merge_to_vn(lang, cfg, native_items):
    by_el = {}
    for it in native_items:
        by_el.setdefault(it["element"], []).append(it)
    vn_script = json.loads((WORK / "script_tap37.json").read_text(encoding="utf-8"))
    vn_ids = {}
    for e in vn_script:
        if e["kind"] == "LOI":
            vn_ids[e["id"]] = [s["id"] for s in e["sentences"]]
    out = []
    for e in vn_script:
        if e["kind"] != "LOI":
            continue
        el = e["id"]
        nat = by_el[el]
        groups = cfg["groups"].get(el)
        if groups is None:
            groups = [[i + 1] for i in range(len(nat))]
        assert len(groups) == len(vn_ids[el]), (lang, el, len(groups), len(vn_ids[el]))
        for vi, g in enumerate(groups, 1):
            vid = vn_ids[el][vi - 1]
            if g == ["7a"] or g == ["7b"]:
                src = nat[6]  # JA 3.04#7 gộp VI#7+VI#8
                k = src["text"].find("クエンさんは通りへ")
                assert k > 0, src["id"]
                ratio = k / len(src["text"])
                boundary = src["start"] + (src["end"] - src["start"]) * ratio
                if g == ["7a"]:
                    out.append({"id": vid, "element": el, "act": e["act"], "role": src["role"],
                                "start": src["start"], "end": round(boundary, 3), "text": src["text"][:k].strip()})
                else:
                    out.append({"id": vid, "element": el, "act": e["act"], "role": src["role"],
                                "start": round(boundary, 3), "end": src["end"], "text": src["text"][k:].strip()})
                continue
            parts = [nat[i - 1] for i in g]
            assert all(p["element"] == el for p in parts)
            text = cfg["joiner"].join(p["text"] for p in parts)
            out.append({"id": vid, "element": el, "act": e["act"], "role": parts[0]["role"],
                        "start": parts[0]["start"], "end": parts[-1]["end"], "text": text})
    out.sort(key=lambda x: x["start"])
    assert len(out) == 221, len(out)
    assert [x["id"] for x in out] == [s["id"] for e in vn_script if e["kind"] == "LOI" for s in e["sentences"]]
    return out


def make_markers(script, items):
    markers = [{"type": "INTRO", "start": 0.0, "end": 22.41}]
    starts_by_el = {}
    for it in items:
        starts_by_el.setdefault(it["element"], it["start"])
    el_order = [e["id"] for e in script]
    prev_act, prev_end = None, None
    first_of_act = {}
    for it in items:
        if it["act"] not in first_of_act:
            first_of_act[it["act"]] = it["start"]
    for e in script:
        if e["kind"] in ("BGM", "SFX"):
            nxt = next((x for x in el_order[el_order.index(e["id"]) + 1:] if x in starts_by_el), None)
            at = starts_by_el.get(nxt, items[-1]["end"])
            markers.append({"type": e["kind"], "id": e["id"], "at": round(at, 3), "desc": e.get("desc", "")})
    acts = sorted(first_of_act)
    for a in acts:
        if a == acts[0]:
            continue
        markers.append({"type": "ACT", "act": a, "start": round(first_of_act[a] - 2.0, 3), "end": round(first_of_act[a], 3)})
    markers.sort(key=lambda m: m.get("at", m.get("start", 0)))
    act_ranges = {}
    for it in items:
        r = act_ranges.setdefault(str(it["act"]), [it["start"], it["end"]])
        r[1] = it["end"]
    return markers, act_ranges


# --- sinh .srt (sao logic subtitles.py, dùng trên item native) ---
def split_text(t, maxc, ja):
    t = t.strip()
    if len(t) <= maxc:
        return [t]
    mid = len(t) / 2
    pattern = r"[,;:–—―…、。』」）\)]\s*" if ja else r"[,;:–—]\s*"
    cuts = [m.end() for m in re.finditer(pattern, t) if 0 < m.end() < len(t) and (not ja or 3 <= m.end() <= len(t) - 3)]
    if not cuts:
        cuts = [m.start() for m in re.finditer(r"\s", t) if 0 < m.start() < len(t)]
    if not cuts:
        cuts = [int(mid)]
    c = min(cuts, key=lambda k: abs(k - mid))
    left, right = t[:c].strip(), t[c:].strip()
    if not left:
        return split_text(right, maxc, ja)
    if not right:
        return split_text(left, maxc, ja)
    return split_text(left, maxc, ja) + split_text(right, maxc, ja)


def two_lines(t, ja):
    max_line = 24 if ja else 42
    if len(t) <= max_line:
        return t
    if ja:
        mid = len(t) // 2
        cuts = [m.end() for m in re.finditer(r"[、。――…」）)\]]", t)]
        cuts = [c for c in cuts if len(t) - c >= 3]
        k = min(cuts, key=lambda i: abs(i - mid)) if cuts else mid
        a, b = t[:k].strip(), t[k:].strip()
        if not b:
            return a or t
        return a + "\n" + b
    words = t.split()
    if len(words) < 2:
        return t
    k = min(range(1, len(words)), key=lambda i: max(len(" ".join(words[:i])), len(" ".join(words[i:]))))
    return " ".join(words[:k]) + "\n" + " ".join(words[k:])


def ts_fmt(x):
    h, r = divmod(x, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"


def make_srt(lang, native_items):
    ja = lang == "ja"
    maxc = 40 if ja else 84
    tag = TAG[lang]
    cues, prev_el = [], None
    for it in native_items:
        parts = split_text(it["text"], maxc, ja)
        if it["element"] != prev_el:
            parts = split_text(parts[0], maxc - len(tag[it["role"]]) - 3, ja) + parts[1:]
        total = sum(len(p) for p in parts)
        t = it["start"]
        dur = it["end"] - it["start"]
        for k, p in enumerate(parts):
            d = dur * len(p) / total
            txt = f"[{tag[it['role']]}] {p}" if k == 0 and it["element"] != prev_el else p
            cues.append((t, t + d, two_lines(txt, ja)))
            t += d
        prev_el = it["element"]
    out = []
    for i, (a, b, txt) in enumerate(cues, 1):
        out.append(f"{i}\n{ts_fmt(a)} --> {ts_fmt(min(b, a + 6.0))}\n{txt}\n")
    return "\n".join(out), len(cues)


def master_dur(wav):
    r = subprocess.run([str(FFPROBE), "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=noprint_wrappers=1:nokey=1", str(ROOT / wav)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def main():
    write = "--write" in sys.argv
    for lang, cfg in LANGS.items():
        script, native, old_cues = build_native(lang, cfg)
        mok = cannghe_mok(ROOT / cfg["cannghe"])
        st = {i["id"]: i["start"] for i in native}
        diffs = [abs(st[sid] - mv) for sid, mv in mok.items() if sid in st]
        missing = [sid for sid in mok if sid not in st]
        vn = merge_to_vn(lang, cfg, native)
        total = round(master_dur(cfg["wav"]), 2)
        markers, acts = make_markers(script, vn)
        med_n, lt_n, ng_n, mn_n, mx_n = pause_stats(native)
        med_v, lt_v, ng_v, mn_v, mx_v = pause_stats(vn)
        print(f"\n=== {lang.upper()} ===")
        print(f" native: {len(native)} câu (cue cũ {len(old_cues)}) | mốc CanNghe khớp: {len(diffs)}/{len(mok)}"
              f" | lệch lớn nhất {max(diffs) if diffs else 0:.3f}s | thiếu mốc {missing[:3]}")
        print(f" VN-merged: {len(vn)} items | total={total} (master ffprobe) | câu cuối end={vn[-1]['end']} | outro={total - vn[-1]['end']:.2f}s")
        print(f" pause native: median {med_n:.2f}s · <0.4s {lt_n}/{ng_n} · min {mn_n:.2f} max {mx_n:.2f}")
        print(f" pause VN-mrg: median {med_v:.2f}s · <0.4s {lt_v}/{ng_v} · min {mn_v:.2f} max {mx_v:.2f}")
        if diffs and max(diffs) > 0.06:
            print(f"  !! CẢNH BÁO lệch mốc >0.06s — xem lại trước khi --write")
        srt_text, ncues = make_srt(lang, native)
        print(f" SRT mới: {ncues} cue (cũ {len(old_cues)})")
        if write:
            tl = {"total": total, "intro": 22.41, "items": vn, "markers": markers, "acts": acts}
            (WORK / cfg["out"]).write_text(json.dumps(tl, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
            # bản native lưu kèm để đối chiếu (qc_pause_gate trên native: median 0.85, <0.4s 0%)
            n_markers, n_acts = make_markers(script, native)
            ntl = {"total": total, "intro": 22.41, "items": native, "markers": n_markers, "acts": n_acts}
            nname = cfg["out"].replace("timeline_s", "timeline_native")
            (WORK / nname).write_text(json.dumps(ntl, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
            print(f"  ĐÃ GHI {nname} (native {len(native)} câu)")
            (ROOT / cfg["srt"]).write_text(srt_text, encoding="utf-8", newline="\n")
            print(f"  ĐÃ GHI {cfg['out']} + {cfg['srt']}")
    if not write:
        print("\n(chạy thử — thêm --write để ghi)")


if __name__ == "__main__":
    main()
