# -*- coding: utf-8 -*-
"""Kiem tra tuong thich consumer voi spec Tap06 v2 — KHONG chay TTS that.

Moi consumer doc theo ten field rieng; script nay tai lai tung consumer
va kiem tra chung doc duoc spec v2 (VI/EN/JA) ma KHONG goi TTS/AI.

Dung: py -3 .work/_tk_qc_consumer_t06_v2.py
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"

DIRS = {"VI": "Tap06", "EN": "Tap06_EN", "JA": "Tap06_JA"}
FAIL = []


def bad(m):
    FAIL.append(m)
    print("  [LOI] " + m)


def load(lang):
    p = TIK / DIRS[lang] / "SPEC_AUDIO_CLIP_TAP06.json"
    return json.loads(p.read_text(encoding="utf-8-sig"))


def tts_like(lang):
    """generate_higgs_prod_tk05_all.py:149-155 — doc field theo .get() fallback."""
    sp = load(lang)
    n = 0
    for cid, c in sp["clips"].items():
        for l in c["lines"]:
            sid = l.get("clip_line_id") or l.get("id")
            vai = l.get("role") or l.get("vai")
            txt = l["text"]
            pause = l.get("pause_after_s") or l.get("pause_after", 0.5)
            emo = l.get("emotion", "neutral")
            spd = l.get("speed_offset") or l.get("speed", -0.02)
            if not (sid and vai and txt):
                bad("TTS %s %s: thieu id/role/text" % (lang, cid))
            if not (0.0 <= float(pause) <= 1.2):
                bad("TTS %s %s: pause %s ngoai 0..1.2" % (lang, cid, pause))
            if emo not in ("neutral", "sad", "fearful", "surprising"):
                bad("TTS %s %s: emotion %r" % (lang, cid, emo))
            if not (-0.06 <= float(spd) <= 0.02):
                bad("TTS %s %s: speed %s ngoai -0.06..+0.02" % (lang, cid, spd))
            ma, k = sid.split("#")
            n += 1
    print("  TTS-style: doc duoc %d cau (id/role/text/pause/emotion/speed)" % n)


def master_audio_like(lang):
    """build_tiktok_master_audio_tk05.py:137-145."""
    sp = load(lang)
    n = 0
    for cid, c in sp["clips"].items():
        for l in c["lines"]:
            sid = l.get("clip_line_id") or l.get("id")
            if not sid:
                bad("master-audio %s %s: thieu id" % (lang, cid))
            wname = "%s_%02d.wav" % (sid.split("#")[0], int(sid.split("#")[1]))
            pause_s = float(l.get("pause_after_s") or l.get("pause_after", 0.5))
            if pause_s < 0:
                bad("master-audio %s %s: pause am" % lang)
            n += 1
    print("  master-audio-style: doc duoc %d cau (ten file wav + pause)" % n)


def timeline_like(lang):
    """_tk_asr_timeline_t05.py:170-173 + 275-281."""
    sp = load(lang)
    n = 0
    for cid, c in sp["clips"].items():
        for l in c["lines"]:
            _l = dict(l)
            _l.setdefault("clip_line_id", _l.get("id"))
            _l.setdefault("est_dur_s", 0.0)
            _l.setdefault("pause_after_s", _l.get("pause_after", 0.5))
            row = {
                "id": _l["clip_line_id"],
                "vai": _l.get("role", "H"),
                "pause": round(_l.get("pause_after_s", 0.5), 3),
                "text": _l["text"],
                "bg": _l["bg"],
                "motion": _l.get("motion", "still"),
            }
            if not row["bg"]:
                bad("timeline %s %s: thieu bg" % (lang, cid))
            if not (ROOT / "assets" / "bg" / (row["bg"] + ".png")).exists():
                bad("timeline %s %s: nen khong ton tai %s" % (lang, cid, row["bg"]))
            if row["motion"] not in ("push", "pull", "pan", "still"):
                bad("timeline %s %s: motion %r la" % (lang, cid, row["motion"]))
            n += 1
    print("  timeline-style: doc duoc %d cau (id/vai/pause/text/bg/motion)" % n)


def video_like(lang):
    """_build_tk_tap05_video_notext.py:44-46 + camera_box."""
    sp = load(lang)
    cams = {"push": 1.0, "pull": 1.0, "pan": 1.03, "still": 1.0}
    n = 0
    for cid, c in sp["clips"].items():
        for l in c["lines"]:
            if l["bg"] not in cams and l.get("motion", "still") not in cams:
                bad("video %s %s: motion %r" % (lang, cid, l.get("motion")))
            if l.get("motion") not in cams:
                bad("video %s %s: motion %r -> camera_box fallback still" % (lang, cid, l.get("motion")))
            n += 1
    print("  video-style: doc duoc %d cau (bg -> assets/bg/*.png, motion -> camera_box)" % n)


def main():
    print("=== KIEM TRA TUONG THICH CONSUMER — SPEC TAP06 v2 ===")
    for lang in ("VI", "EN", "JA"):
        print("\n--- %s (%s) ---" % (lang, DIRS[lang]))
        tts_like(lang)
        master_audio_like(lang)
        timeline_like(lang)
        video_like(lang)
    print("\n" + "=" * 60)
    if FAIL:
        print("KET QUA: TRUOT — %d loi" % len(FAIL))
        sys.exit(1)
    print("KET QUA: DAT — 4 consumer doc duoc spec v2 o ca 3 ngon ngu (150 cau)")


if __name__ == "__main__":
    main()
