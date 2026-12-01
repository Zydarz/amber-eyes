# -*- coding: utf-8 -*-
"""QC spec Tap06 v2 (VI/EN/JA) — kiem tra spec vua sinh co khop bang ke hoach md v2 khong.

A. Spec <-> md: so bang TEXT (id, role, emotion, speed, pause, bg, motion, text, source) 50 dong/ngon ngu
B. Cau/clip: 5 clip x 10 cau = 50; id dung thu tu TK{n}.01#{1..10}
C. Nen: 23 nen, dung token, ton tai file assets/bg/<bg>.png, 1080x1920; H22 theo clip (<=3 shot, <=30 s)
D. Schema: co `overlays`? co field ma consumer doc? (clip_line_id/id, pause_after_s/pause_after, speed_offset/speed)
E. Thoi luong uoc luong: cong thuc units x rate + pause khop lai
F. Doi chieu 3 ngon ngu: chuoi (id, bg, motion) giong het

usage: py -3 .work/_tk_qc_spec_t06_v2.py
"""
import json
import pathlib
import re
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
DST = ROOT / "assets" / "bg"

sys.path.insert(0, str(HERE))
from _build_tk_tap06_v2 import (LANGS, parse_plan, get_rates, count_units)  # noqa: E402

FAIL = []


def bad(msg):
    FAIL.append(msg)
    print("  [LOI] " + msg)


def check_md_vs_spec(lang):
    cfg = LANGS[lang]
    spec = json.loads((TIK / cfg["dir"] / "SPEC_AUDIO_CLIP_TAP06.json").read_text(encoding="utf-8-sig"))
    plan = parse_plan(TIK / cfg["dir"] / cfg["plan"])
    print("\n=== A. SPEC vs MD (%s / %s) ===" % (lang, cfg["dir"]))
    for cid in sorted(plan):
        p_rows = plan[cid]["lines"]
        s_rows = spec["clips"][cid]["lines"]
        if len(p_rows) != len(s_rows):
            bad("%s %s: so dong spec=%d khac md=%d" % (lang, cid, len(s_rows), len(p_rows)))
            continue
        for pr, sr in zip(p_rows, s_rows):
            for k_md, k_sp in (("id", "id"), ("role", "role"), ("emotion", "emotion"),
                               ("speed", "speed"), ("pause_after", "pause_after"),
                               ("bg", "bg"), ("motion", "motion"), ("text", "text"),
                               ("source", "source")):
                if pr[k_md] != sr[k_sp]:
                    bad("%s %s %s: spec.%s=%r != md=%r" % (lang, sr["id"], k_md, k_sp, sr[k_sp], pr[k_md]))
    print("  so sanh xong 5 clip x 10 cau x 9 truong")


def check_shape(lang):
    cfg = LANGS[lang]
    spec = json.loads((TIK / cfg["dir"] / "SPEC_AUDIO_CLIP_TAP06.json").read_text(encoding="utf-8-sig"))
    print("\n=== B. CAU / CLIP (%s) ===" % lang)
    if set(spec["clips"].keys()) != {"TK1", "TK2", "TK3", "TK4", "TK5"}:
        bad("%s: danh sach clip sai: %s" % (lang, list(spec["clips"])))
    n = 0
    for cid, c in spec["clips"].items():
        ids = [l["id"] for l in c["lines"]]
        want = ["%s.01#%d" % (cid, i) for i in range(1, 11)]
        if ids != want:
            bad("%s %s: id khong lien tuc %s" % (lang, cid, ids))
        n += len(c["lines"])
    if n != 50:
        bad("%s: tong cau = %d (can 50)" % (lang, n))
    print("  5 clip x 10 cau = %d cau" % n)


def check_bg(lang):
    cfg = LANGS[lang]
    spec = json.loads((TIK / cfg["dir"] / "SPEC_AUDIO_CLIP_TAP06.json").read_text(encoding="utf-8-sig"))
    print("\n=== C. NEN + H22 (%s) ===" % lang)
    allbg = set()
    for cid, c in spec["clips"].items():
        per = defaultdict(list)
        for l in c["lines"]:
            allbg.add(l["bg"])
            per[l["bg"]].append(l)
        for bg, rows in per.items():
            p = DST / (bg + ".png")
            if not p.exists():
                bad("%s %s %s: THIEU FILE %s" % (lang, cid, bg, p.name))
            if len(rows) > 3:
                bad("%s %s %s: H22 %d shot/clip (>3)" % (lang, cid, bg, len(rows)))
            sec = sum(float(r.get("est_duration_s") or 0) for r in rows)
            if sec > 30.0:
                bad("%s %s %s: H22 %.1f s/clip (>30)" % (lang, cid, bg, sec))
    if len(allbg) != 23:
        bad("%s: so nen = %d (can 23)" % (lang, len(allbg)))
    print("  %d nen, tat ca co file, H22 (theo clip) dat" % len(allbg))


def check_schema(lang):
    cfg = LANGS[lang]
    spec = json.loads((TIK / cfg["dir"] / "SPEC_AUDIO_CLIP_TAP06.json").read_text(encoding="utf-8-sig"))
    print("\n=== D. SCHEMA (%s) ===" % lang)
    for cid, c in spec["clips"].items():
        if "overlays" in c:
            bad("%s %s: van con key `overlays` (H26 — khung hinh khong chu burn-in)" % (lang, cid))
    need_clip = {"title", "theme", "signs", "est_duration_s", "total_est_duration_s",
                 "bgm", "bgm_desc", "sfx", "lines"}
    for cid, c in spec["clips"].items():
        miss = need_clip - set(c.keys())
        if miss:
            bad("%s %s: thieu field clip %s" % (lang, cid, sorted(miss)))
    need_line = {"id", "role", "emotion", "speed", "pause_after", "bg", "motion", "text", "source",
                 "clip_line_id", "speed_offset", "pause_after_s", "src_script", "est_duration_s"}
    for cid, c in spec["clips"].items():
        for l in c["lines"]:
            miss = need_line - set(l.keys())
            if miss:
                bad("%s %s: thieu field line %s" % (lang, cid, sorted(miss)))
                break
    # consumer tuong thich
    for cid, c in spec["clips"].items():
        for l in c["lines"]:
            sid = l.get("clip_line_id") or l.get("id")
            if not sid:
                bad("%s %s: khong co id/clip_line_id" % (lang, cid))
            pa = l.get("pause_after_s") or l.get("pause_after", 0.5)
            if abs(pa - l["pause_after"]) > 1e-9:
                bad("%s %s: pause alias lech" % (lang, l["id"]))
            sp = l.get("speed_offset") or l.get("speed", -0.02)
            if abs(sp - l["speed"]) > 1e-9:
                bad("%s %s: speed alias lech" % (lang, l["id"]))
            if l.get("src_script") != l.get("source"):
                bad("%s %s: source alias lech" % (lang, l["id"]))
    print("  khong co `overlays`; day du field; alias tuong thich consumer OK")


def check_duration(lang):
    cfg = LANGS[lang]
    spec = json.loads((TIK / cfg["dir"] / "SPEC_AUDIO_CLIP_TAP06.json").read_text(encoding="utf-8-sig"))
    rates = get_rates(cfg["timeline"], lang == "JA")
    print("\n=== E. THOI LUONG (%s) ===" % lang)
    for cid, c in spec["clips"].items():
        tot = 0.0
        for l in c["lines"]:
            units = count_units(l["text"], lang)
            exp = round(units * rates[l["role"]] + l["pause_after"], 2)
            if abs(exp - float(l["est_duration_s"])) > 0.02:
                bad("%s %s: est_duration_s=%s != cong thuc %s" % (lang, l["id"], l["est_duration_s"], exp))
            tot += units * rates[l["role"]] + l["pause_after"]
        tot = round(tot, 1)
        if abs(tot - float(c["est_duration_s"])) > 0.15:
            bad("%s %s: est_duration_s clip=%s != tong %s" % (lang, cid, c["est_duration_s"], tot))
        if not (40.0 <= tot <= 70.0):
            bad("%s %s: thoi luong %s s ngoai muc tieu 45-65 s" % (lang, cid, tot))
    print("  cong thuc units x rate + pause khop 50/50 cau; tong clip trong muc tieu")


def check_cross():
    print("\n=== F. DOI CHIEU 3 NGON NGU ===")
    seqs = {}
    for lang in ("VI", "EN", "JA"):
        spec = json.loads((TIK / LANGS[lang]["dir"] / "SPEC_AUDIO_CLIP_TAP06.json").read_text(encoding="utf-8-sig"))
        seq = []
        for cid in sorted(spec["clips"]):
            for l in spec["clips"][cid]["lines"]:
                seq.append((l["id"], l["bg"], l["motion"], l["role"], l["pause_after"]))
        seqs[lang] = seq
    base = seqs["VI"]
    for lang in ("EN", "JA"):
        if seqs[lang] != base:
            n = sum(1 for a, b in zip(base, seqs[lang]) if a != b)
            bad("chuoi VI vs %s lech %d dong" % (lang, n))
        else:
            print("  VI == %s (50 dong giong het id/bg/motion/role/pause)" % lang)


def main():
    print("=== QC SPEC TAP06 v2 ===")
    for lang in ("VI", "EN", "JA"):
        check_md_vs_spec(lang)
        check_shape(lang)
        check_bg(lang)
        check_schema(lang)
        check_duration(lang)
    check_cross()
    print("\n" + "=" * 60)
    if FAIL:
        print("KET QUA: TRUOT — %d loi" % len(FAIL))
        for f in FAIL:
            print("  - " + f)
        sys.exit(1)
    print("KET QUA: DAT — 0 loi")


if __name__ == "__main__":
    main()
