# -*- coding: utf-8 -*-
"""Sinh 46 nen DOC 9:16 Tap 19 bang Cloudflare Workers AI FLUX.2 Klein 4b.

Nguon prompt: .work/bg_jobs_tap19.json (+new61) — da lam sach theo H26 §6.1:
bo moi thong tin chu khoi mo ta (labeled/titled/transcript/typed/stamp/dates...),
vat mang chu -> be mat trong + menh de "completely blank and unmarked with no
writing at all"; nguoi chi bang bong lung V5; khong split-screen.
Style/Frame/Negative dung lai tu _tk_src_t18 (bo 4 tang H21 cua kenh).

Raw: .work/tk_img_raw_t19_cf2/tk19_<ten>.jpg
usage: py -3 .work/_tk_gen_bg_t19_cf2.py [--limit N] [--only name1,name2]
"""
import argparse
import json
import os
import pathlib
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from _tk_src_t18 import STYLE, FRAME, NEG  # noqa: E402
from _tk_gen_bg_t18_cf2 import generate, MODELS  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
RAW = HERE / "tk_img_raw_t19_cf2"
DST = ROOT / "assets" / "bg"

BLANK = " Every visible surface is completely blank and unmarked with no writing at all."

# Ghi de tay cho cac canh nguy co chu / mat / split-screen trong bg_jobs goc.
OVERRIDE = {
    "tk19_amber_eyes_closing_dossier_cruz":
        "Signature Amber Eyes closing shot: dark mahogany desk, a plain closed manila case folder with a "
        "completely blank unmarked cover resting beside a small amber feather emblem and a dim desk lamp, "
        "contemplative closing atmosphere, graphic novel noir.",
    "tk19_a2_09_acknowledgment_of_free_will_legal_lock":
        "Forensic still life of plain blank interview transcript sheets resting on a dark interrogation table, "
        "one page softly highlighted by a cold overhead light, pages totally empty, graphic novel noir.",
    "tk19_a2_14_self_recorded_manifesto_video_playback":
        "A gritty CRT monitor in a dark room glowing with a soft blank unfocused wash of cold light, no picture, "
        "no figure and no graphics on the screen, a dark silhouette seen from behind watching it, graphic novel noir.",
    "tk19_a3_03_malingering_diagnostic_manual_dsm5":
        "Forensic close-up of a thick closed psychiatric diagnostic manual with a plain blank cover beside a "
        "magnifying glass on a mahogany desk, warm desk lamp, graphic novel noir.",
    "tk19_a3_05_clinical_inconsistency_proof_chart":
        "Investigative pinboard with plain blank index cards connected by red yarn forming an abstract web, "
        "no writing or numbers anywhere, cold evidence-room light, graphic novel noir.",
    "tk19_a3_13_escalation_cycle_diagram_chalkboard":
        "Investigative blackboard with abstract chalk arrows and plain empty circular nodes only, no letters "
        "and no dates, chalk dust in cold side light, graphic novel noir.",
    "tk19_a3_17_scientific_verdict_demolished_excuse":
        "Official forensic psychiatric evaluation report lying on a polished mahogany desk, pages completely "
        "blank with only an abstract red seal blob and no letters, cold overhead light, graphic novel noir.",
    "tk19_a3_04_genuine_psychosis_vs_movie_stereotype":
        "Conceptual noir scene of fragmented chaotic chalk lines dissolving into darkness on a worn wall, "
        "single continuous scene with no split screen, graphic novel noir.",
    "tk19_a4_14_florida_legislature_statute_reform_book":
        "Legal still life of a closed official leather-bound statute book with a plain blank cover under warm "
        "library lighting, a fountain pen beside it, graphic novel noir.",
    "tk19_a5_05_behavioral_threat_assessment_btam_manual":
        "Professional still life of a closed thick plain-covered assessment manual on a desk beside a "
        "magnifying glass, cover completely blank, graphic novel noir.",
    "tk19_a5_03_missed_red_flags_timeline_investigation":
        "Forensic investigative board with plain blank cards and red yarn connecting them in a chain, no "
        "writing and no dates on any card, cold police office light, graphic novel noir.",
    "tk19_a1_13_curcio_calm_piercing_gaze_shadow":
        "Atmospheric noir shot of a veteran detective silhouette seen from behind seated in dim office "
        "lighting, arms folded, deep shadow hiding all facial features, graphic novel noir.",
    "tk19_a2_03_peeking_at_mirror_calculating_eyes":
        "Tense psychological shot: a dark two-way interrogation mirror reflecting only an indistinct shadowy "
        "shape, a hunched silhouette seen from behind glancing toward it, no visible eyes, graphic novel noir.",
    "tk19_a4_10_judge_scherer_formal_sentencing_gavel":
        "Dignified courtroom shot: a wooden judicial gavel resting on its sounding block on the mahogany "
        "bench beside a plain blank sheet, a smooth round seal with no letters, cold overhead light, graphic novel noir.",
    "tk19_a4_11_cruz_sentencing_collapse_of_grandeur":
        "Dramatic courtroom composition: a lone defendant silhouette seen from behind seated between two "
        "attorney silhouettes, shoulders slumping, faces completely hidden in shadow, graphic novel noir.",
}


def spec_names():
    spec = json.loads((ROOT / "02_SAN_XUAT/TIKTOK/Tap19/SPEC_AUDIO_CLIP_TAP19.json").read_text(encoding="utf-8-sig"))
    out = []
    for cid in sorted(spec["clips"]):
        for ln in spec["clips"][cid]["lines"]:
            tk = "tk19_" + ln["bg"][4:] if ln["bg"].startswith("t19_") else ln["bg"]
            if tk not in out:
                out.append(tk)
    return out


def bg_jobs_prompts():
    jobs = {}
    for fn in ["bg_jobs_tap19.json", "bg_jobs_tap19_new61.json"]:
        for it in json.loads((HERE / fn).read_text(encoding="utf-8")):
            tk = "tk19_" + it["name"][4:] if it["name"].startswith("t19_") else it["name"]
            jobs[tk] = it.get("prompt", "")
    return jobs


JOBS = bg_jobs_prompts()


def scene_for(name):
    if name in OVERRIDE:
        return OVERRIDE[name] + BLANK
    base = JOBS.get(name, "").strip()
    if not base:
        raise KeyError("khong co prompt cho nen: %s" % name)
    # bo cau co tu gay chu o cuoi prompt neu co
    return base.rstrip(".") + "." + BLANK


def prompt_for(name):
    return STYLE + scene_for(name) + " " + FRAME + " " + NEG


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", default="")
    args = ap.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    only = set(args.only.split(",")) if args.only else None
    todo = [n for n in spec_names()
            if (not only or n in only)
            and not (DST / (n + ".png")).exists()
            and not (RAW / (n + ".jpg")).exists()]
    if args.limit:
        todo = todo[: args.limit]
    print("can sinh CF2 Tap19: %d nen" % len(todo), flush=True)
    ok = fail = 0
    for name in todo:
        print("[%d/%d] %s" % (ok + fail + 1, len(todo), name), flush=True)
        dst = RAW / (name + ".jpg")
        try:
            im, model_used = generate(prompt_for(name), MODELS)
            im.save(dst, "JPEG", quality=95)
            print("  OK %s (%s, %d KB)" % (name, im.size, os.path.getsize(dst) // 1024), flush=True)
            ok += 1
        except Exception as e:  # noqa: BLE001
            print("  FAIL %s: %s" % (name, str(e)[:300]), flush=True)
            fail += 1
        import time
        time.sleep(1)
    print("\nXONG CF2 Tap19: OK %d · FAIL %d" % (ok, fail), flush=True)


if __name__ == "__main__":
    main()
