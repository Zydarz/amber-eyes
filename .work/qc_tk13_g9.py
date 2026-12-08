#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo F0 trung vị (librosa.pyin) + cổng G9 cho TikTok Tập 13, theo vai VÀ theo clip.

Vì sao không dùng bộ ước lượng tự tương quan cũ: giọng nam trầm của kênh (D ~ 88 Hz)
bị chọn nhầm hoá âm bậc 2 ⇒ đo ra 160–170 Hz (xem D_EN.wav: tự tương quan 168 Hz,
pyin 70,5 Hz). Sai đó làm G9 báo TRƯỢT sai. pyin có ràng buộc liên tục theo khung
nên không nhảy quãng tám.

    /Users/duonganhhai/ai/.venv/bin/python .work/qc_tk13_g9.py
"""
import json
import pathlib
import sys

import librosa
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
DIRS = {"vi": HERE / "audio_s_tk_t13_vi", "en": HERE / "audio_s_tk_t13_en", "ja": HERE / "audio_s_tk_t13_ja"}
THRESH = 4.0


def f0_median(path):
    y, sr = librosa.load(str(path), sr=16000, mono=True)
    f0, _, _ = librosa.pyin(y, fmin=60, fmax=420, sr=16000, frame_length=1024)
    v = f0[~np.isnan(f0)]
    if len(v) < 3:
        return 0.0, 0
    med = float(np.median(v))
    keep = v[(v > med / 1.9) & (v < med * 1.9)]
    return float(np.median(keep)), int(len(v))


def semis(a, b):
    return 12.0 * abs(np.log2(a / b))


def main():
    out = {}
    for lang, d in DIRS.items():
        man_p = d / f"manifest_tk_t13_{lang}.json"
        man = json.loads(man_p.read_text(encoding="utf-8"))
        for it in man:
            f0, n = f0_median(d / it["file"])
            it["f0_pyin"] = round(f0, 1)
            it["f0_voiced_frames"] = n
        man_p.write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")

        def med(vals):
            return float(np.median(vals)) if vals else 0.0

        role_all = {}
        for it in man:
            if it["f0_pyin"] > 0:
                role_all.setdefault(it["vai"], []).append(it["f0_pyin"])
        role_med = {r: med(v) for r, v in role_all.items()}

        clips = {}
        for it in man:
            clips.setdefault(it["clip"], []).append(it)

        print(f"\n=== {lang.upper()} — F0 trung vị theo vai (pyin): "
              + " · ".join(f"{r} {v:.1f} Hz" for r, v in sorted(role_med.items())))
        all_ok = True
        per_clip = {}
        for cid, items in sorted(clips.items()):
            roles = sorted({it["vai"] for it in items})
            rm = {}
            for r in roles:
                rm[r] = med([it["f0_pyin"] for it in items if it["vai"] == r and it["f0_pyin"] > 0])
            pairs, ok = [], True
            for i in range(len(roles)):
                for j in range(i + 1, len(roles)):
                    st = semis(rm[roles[i]], rm[roles[j]])
                    pairs.append([roles[i], roles[j], round(st, 2)])
                    if st < THRESH:
                        ok = False
            per_clip[cid] = {"roles": roles, "f0": {k: round(v, 1) for k, v in rm.items()},
                             "pairs_semitones": pairs, "g9": bool(ok)}
            if not ok:
                all_ok = False
            flag = "OK  " if ok else "FAIL"
            bad = [f"{p[0]}↔{p[1]} {p[2]}" for p in pairs if p[2] < THRESH]
            print(f"  {cid} {flag} " + " · ".join(f"{k} {v:.1f}" for k, v in rm.items())
                  + (("   ← dưới 4 nc: " + ", ".join(bad)) if bad else ""))

        # cặp liền kề THEO THỨ TỰ CÂU (đúng luật G9 của QUY_TAC_AUDIO_HIGGS)
        adj = []
        for i in range(1, len(man)):
            a, b = man[i - 1], man[i]
            if a["vai"] != b["vai"] and a["f0_pyin"] > 0 and b["f0_pyin"] > 0:
                r_a = [x["f0_pyin"] for x in man if x["vai"] == a["vai"] and x["f0_pyin"] > 0]
                r_b = [x["f0_pyin"] for x in man if x["vai"] == b["vai"] and x["f0_pyin"] > 0]
                st = semis(med(r_a), med(r_b))
                adj.append({"pair": f"{a['vai']}→{b['vai']}", "at": f"{a['id']}→{b['id']}",
                            "semitones": round(st, 2), "ok": bool(st >= THRESH)})
        bad_adj = [x for x in adj if not x["ok"]]
        print(f"  Cặp vai liền kề theo câu: {len(adj)} cặp · dưới 4 nc: {len(bad_adj)}"
              + ("" if not bad_adj else " → " + ", ".join(f"{x['pair']}({x['at']}) {x['semitones']}" for x in bad_adj)))

        out[lang] = {"role_f0_pyin": {k: round(v, 1) for k, v in role_med.items()},
                     "per_clip": per_clip, "all_clips_pass": all_ok,
                     "adjacent_pairs": adj, "adjacent_fail": bad_adj}
        print(f"  ⇒ G9 theo clip: {'ĐẠT' if all_ok else 'TRƯỢT'}")

    (HERE / "qc_g9_tk13.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
