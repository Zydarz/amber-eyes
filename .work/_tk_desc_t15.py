# -*- coding: utf-8 -*-
"""Dung file mo ta 36 nen Tap 15 (VI) kem act + ma cau + loi doc + prompt EN 4 tang.

Input : .work/bg_jobs_tap15.json (150 mo ta canh goc 16:9, prompt EN)
        02_SAN_XUAT/TIKTOK/Tap15/SPEC_AUDIO_CLIP_TAP15.json (VI - truong bg/text/source)
Output: .work/_tk15_desc_36.json
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
from _tk_src_t15 import PAIRS, prompt_for  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BJ = os.path.join(HERE, "bg_jobs_tap15.json")
SPEC = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK", "Tap15", "SPEC_AUDIO_CLIP_TAP15.json")


def main():
    raw = json.load(io.open(BJ, encoding="utf-8"))
    jobs = {it["name"]: it for it in raw}
    spec = json.load(io.open(SPEC, encoding="utf-8"))

    use = {}
    for cid, c in spec["clips"].items():
        for ln in c["lines"]:
            bg = ln.get("bg")
            if bg and bg not in use:
                use[bg] = []
            if bg:
                use[bg].append((cid, ln["code"], ln["text"], ln.get("source", "")))

    out = []
    for n9, n16 in PAIRS:
        it = jobs.get(n16, {})
        rows = use.get(n16, [])
        out.append({
            "nen_16x9": n16,
            "nen_doc": n9,
            "act": it.get("act"),
            "shots": it.get("shots"),
            "cau": [r[1] for r in rows],
            "clip": sorted({r[0] for r in rows}),
            "desc_vi": it.get("desc", ""),
            "loi_doc_vi": [r[2] for r in rows],
            "prompt_9x16": prompt_for(n9),
        })

    p = os.path.join(HERE, "_tk15_desc_36.json")
    json.dump(out, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("-> %s (%d nen)" % (p, len(out)))
    miss = [r["nen_16x9"] for r in out if not r["desc_vi"]]
    print("thieu mo ta goc:", miss)


if __name__ == "__main__":
    main()
