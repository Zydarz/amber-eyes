# -*- coding: utf-8 -*-
"""Ghim nen MOI cho 2 shot cua kich ban moi Tap 05 (VI).

TK5.01#2 "Ngay 18 thang 8 nam 2005, tai toa an thanh pho Wichita."  -> nen toi a
TK5.01#3 "Dennis Rader nhan 10 ban an tu chung than lien tiep..."       -> nen toi a
Hai shot LIEN MACH cung mot khoanh khac (H22 cho phep dung lai 1 nen cho
shot lien mach, <=3 shot va <=30 s) nen 1 nen "toa an" vua du.

Sua: KE_HOACH_CLIP_TAP05.md (cot Nen) + SPEC_AUDIO_CLIP_TAP05.json (truong bg).
Backup truoc (L5) vao .work/_cu/tk05_remap_<ts>/. Kiem chung sau khi sua.

usage: py -3 .work/_tk_patch_remap_t05.py
"""
import json
import pathlib
import shutil
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = pathlib.Path("D:/TEST/Gax/amber-eyes/02_SAN_XUAT/TIKTOK/Tap05")
PLAN = BASE / "KE_HOACH_CLIP_TAP05.md"
SPEC = BASE / "SPEC_AUDIO_CLIP_TAP05.json"
WORK = pathlib.Path("D:/TEST/Gax/amber-eyes/.work")

NEW_BG = "tk05_wichita_courtroom_verdict"
REMAP = {"TK5.01#2": NEW_BG, "TK5.01#3": NEW_BG}
OLD = {"TK5.01#2": "tk05_shattered_mask_confession", "TK5.01#3": "tk05_narcissistic_throne"}


def main():
    ts = time.strftime("%Y%m%d_%H%M")
    bak = WORK / "_cu" / ("tk05_remap_" + ts)
    bak.mkdir(parents=True, exist_ok=True)
    shutil.copy2(PLAN, bak / PLAN.name)
    shutil.copy2(SPEC, bak / SPEC.name)
    print("backup ->", bak)

    # --- 1. plan md ---
    lines = PLAN.read_text(encoding="utf-8").splitlines(keepends=True)
    n_plan = 0
    for i, ln in enumerate(lines):
        for sid, old_bg in OLD.items():
            if ("`%s`" % sid) in ln and ("`%s`" % old_bg) in ln:
                lines[i] = ln.replace("`%s`" % old_bg, "`%s`" % NEW_BG)
                n_plan += 1
                print("  plan: %s -> %s" % (sid, NEW_BG))
    PLAN.write_text("".join(lines), encoding="utf-8", newline="")
    print("plan rows patched:", n_plan)

    # --- 2. spec json ---
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    n_spec = 0
    for ck, c in spec["clips"].items():
        for ln in c["lines"]:
            lid = ln.get("id") or ln.get("clip_line_id")
            if lid in REMAP:
                print("  spec: %s %s -> %s" % (ck, lid, REMAP[lid]))
                ln["bg"] = REMAP[lid]
                n_spec += 1
    SPEC.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print("spec lines patched:", n_spec)

    # --- 3. kiem chung ---
    t = PLAN.read_text(encoding="utf-8")
    sp = json.loads(SPEC.read_text(encoding="utf-8"))
    ok = True
    for sid, old_bg in OLD.items():
        row = [l for l in t.splitlines() if ("`%s`" % sid) in l]
        if not row:
            print("  FAIL: khong tim thay dong %s trong plan" % sid)
            ok = False
            continue
        good = ("`%s`" % NEW_BG) in row[0] and ("`%s`" % old_bg) not in row[0]
        print("  verify plan %s: %s" % (sid, "OK" if good else "FAIL"))
        ok = ok and good
        ln = next(l for l in sp["clips"]["TK5"]["lines"]
                  if (l.get("id") or l.get("clip_line_id")) == sid)
        good2 = ln["bg"] == NEW_BG
        print("  verify spec %s: %s" % (sid, "OK" if good2 else "FAIL"))
        ok = ok and good2
    print("KET QUA:", "DAT" if ok else "TRUOT")


if __name__ == "__main__":
    main()
