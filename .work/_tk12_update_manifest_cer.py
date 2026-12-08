#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cập nhật `manifest_tk_t12_<lang>.json` + `qc_summary` bằng CER ĐÃ CHUẨN HOÁ.

Lý do: bản sinh đầu tiên gọi `vi_cer.cer()` (CER thô, không chuẩn hoá số/kana)
⇒ VI 10,71 % · JA 16,90 %, cao giả. Q3a: phải chuẩn hoá cả hai vế.

Nguồn ASR: `qc_cer_pass2_<lang>.json` (transcribe lại SAU khi audio đã chốt).
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vi_cer
import en_cer
import ja_cer
from voice_audition import cer as raw_cer

MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}


def main():
    for lang, mod in MOD.items():
        d = HERE / f"audio_s_tk_t12_{lang}"
        man = json.loads((d / f"manifest_tk_t12_{lang}.json").read_text(encoding="utf-8"))
        pass2 = {r["id"]: r for r in json.loads(
            (d / f"qc_cer_pass2_{lang}.json").read_text(encoding="utf-8"))}
        for it in man:
            asr = pass2[it["id"]]["asr"]
            it["cer_raw"] = round(raw_cer(it["text"], asr), 4)
            it["cer"] = round(mod.cer_pair(it["text"], asr), 4)
            it["asr"] = asr
        (d / f"manifest_tk_t12_{lang}.json").write_text(
            json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")

        roles_f0 = {}
        for it in man:
            if it["f0"] > 40.0:
                roles_f0.setdefault(it["vai"], []).append(it["f0"])
        med_f0 = {r: float(np.median(v)) for r, v in roles_f0.items() if v}

        clips = {}
        for it in man:
            clips.setdefault(it["clip"], set()).add(it["vai"])
        per_clip = {}
        for cid, roles in sorted(clips.items()):
            rl = sorted(roles)
            pairs = []
            ok = True
            for i in range(len(rl)):
                for j in range(i + 1, len(rl)):
                    a, b = rl[i], rl[j]
                    if a not in med_f0 or b not in med_f0:
                        continue
                    st = 12.0 * abs(np.log2(med_f0[a] / med_f0[b]))
                    pairs.append([a, b, round(st, 2)])
                    if st < 4.0:
                        ok = False
            per_clip[cid] = {"roles": rl, "pairs_semitones": pairs, "g9": ok}

        all_pairs, g9_all = [], True
        rl = list(med_f0)
        for i in range(len(rl)):
            for j in range(i + 1, len(rl)):
                st = 12.0 * abs(np.log2(med_f0[rl[i]] / med_f0[rl[j]]))
                all_pairs.append([rl[i], rl[j], round(st, 2)])
                if st < 4.0:
                    g9_all = False

        summary = {
            "language": lang,
            "total_lines": len(man),
            "avg_cer": float(np.mean([x["cer"] for x in man])),
            "max_cer": float(np.max([x["cer"] for x in man])),
            "avg_cer_raw_unnormalised": float(np.mean([x["cer_raw"] for x in man])),
            "n_cer_over_2pct": sum(1 for x in man if x["cer"] > 0.02),
            "f0_medians": med_f0,
            "g9_pairs_semitones": all_pairs,
            "g9_passed": g9_all,
            "g9_per_clip": per_clip,
            "g9_all_clips_passed": all(v["g9"] for v in per_clip.values()),
            "cer_note": "CER chuẩn hoá 2 vế (Q3a); cer_raw giữ để so với bản đầu",
        }
        (d / f"qc_summary_{lang}.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{lang}: CER chuẩn hoá {summary['avg_cer']*100:.2f}% (thô {summary['avg_cer_raw_unnormalised']*100:.2f}%) "
              f"max {summary['max_cer']*100:.1f}% | >2%: {summary['n_cer_over_2pct']}/49 | "
              f"G9 cả tập {'ĐẠT' if g9_all else 'TRƯỢT'} · G9 từng clip "
              f"{'ĐẠT' if summary['g9_all_clips_passed'] else 'TRƯỢT'}")
        for cid, v in per_clip.items():
            print(f"   {cid}: {v['roles']} {v['pairs_semitones']} -> {'OK' if v['g9'] else 'FAIL'}")


if __name__ == "__main__":
    main()
