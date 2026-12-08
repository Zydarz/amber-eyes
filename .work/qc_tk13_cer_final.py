#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo CER cuối cho TikTok Tập 13 (Whisper large-v3, Q3a) + cập nhật manifest & qc_summary.

- CER toàn câu · bỏ số · bỏ tên riêng (3 vế), tách CTA "Amber Eyes" khỏi thân bài.
- G9 theo từng clip (cặp vai gần nhất).
- Lưu ASR thật vào `qc_cer_pass2_<lang>.json` để đối chiếu (A14: kết quả này chỉ dùng
  cho lượt đo hiện tại — transcribe lại từ file WAV đang có trên đĩa).

    /Users/duonganhhai/ai/.venv/bin/python .work/qc_tk13_cer_final.py [--model large-v3]
"""
import argparse
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vi_cer
import en_cer
import ja_cer

MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}
DIRS = {
    "vi": HERE / "audio_s_tk_t13_vi",
    "en": HERE / "audio_s_tk_t13_en",
    "ja": HERE / "audio_s_tk_t13_ja",
}


def is_cta(text):
    return "Amber Eyes" in text or "アンバー" in text


def avg(rs, k):
    return float(np.mean([r[k] for r in rs])) if rs else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="large-v3")
    ap.add_argument("--langs", nargs="+", default=["vi", "en", "ja"], choices=["vi", "en", "ja"])
    a = ap.parse_args()

    from faster_whisper import WhisperModel
    wm = WhisperModel(a.model, device="cpu", compute_type="int8")
    out = {}
    for lang in a.langs:
        d = DIRS[lang]
        man = json.loads((d / f"manifest_tk_t13_{lang}.json").read_text(encoding="utf-8"))
        mod = MOD[lang]
        rows = []
        for it in man:
            segs, _ = wm.transcribe(str(d / it["file"]), language=lang, beam_size=5)
            asr = " ".join(s.text for s in segs).strip()
            if lang == "vi":
                # Q3a: chuẩn hoá CẢ HAI VẾ. Lời đọc VI đã thay "911" → "chín một một"
                # (số khẩn cấp), nên bản ASR ghi "911" phải đổi về đúng cách đọc đã dùng,
                # nếu không vi_numbers() biến nó thành "chín trăm mười một" ⇒ CER giả.
                asr = asr.replace("911", "chín một một")
            rows.append({
                "id": it["id"], "role": it["vai"], "text": it["text"], "asr": asr,
                "cer": round(mod.cer_pair(it["text"], asr), 4),
                "cer_nonum": round(mod.cer_pair_nonum(it["text"], asr), 4),
                "cer_prop": round(mod.cer_pair_prop(it["text"], asr), 4),
            })
        cta = [r for r in rows if is_cta(r["text"])]
        body = [r for r in rows if not is_cta(r["text"])]
        summ = {
            "n": len(rows),
            "avg_cer": avg(rows, "cer"), "avg_nonum": avg(rows, "cer_nonum"),
            "avg_prop": avg(rows, "cer_prop"),
            "body_n": len(body), "body_cer": avg(body, "cer"),
            "body_nonum": avg(body, "cer_nonum"), "body_prop": avg(body, "cer_prop"),
            "cta_n": len(cta), "cta_cer": avg(cta, "cer"),
            "n_gt2pct": sum(1 for r in rows if r["cer"] > 0.02),
            "n_gt2pct_prop": sum(1 for r in rows if r["cer_prop"] > 0.02),
        }
        (d / f"qc_cer3_{lang}.json").write_text(
            json.dumps({"summary": summ, "items": rows}, ensure_ascii=False, indent=1),
            encoding="utf-8")
        (d / f"qc_cer_pass2_{lang}.json").write_text(
            json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")

        # Cập nhật manifest: cer chuẩn hoá + asr
        pass2 = {r["id"]: r for r in rows}
        for it in man:
            it["cer"] = pass2[it["id"]]["cer"]
            it["asr"] = pass2[it["id"]]["asr"]
        (d / f"manifest_tk_t13_{lang}.json").write_text(
            json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")

        # G9 theo clip + cả tập
        med_f0 = {}
        for it in man:
            med_f0.setdefault(it["vai"], []).append(it.get("f0_pyin") or it["f0"])
        med_f0 = {r: float(np.median(v)) for r, v in med_f0.items() if v and np.median(v) > 40.0}

        clips = {}
        for it in man:
            clips.setdefault(it["clip"], set()).add(it["vai"])
        per_clip = {}
        for cid, roles in sorted(clips.items()):
            rl = sorted(roles)
            pairs, ok = [], True
            for i in range(len(rl)):
                for j in range(i + 1, len(rl)):
                    x, y = rl[i], rl[j]
                    if x not in med_f0 or y not in med_f0:
                        continue
                    st = 12.0 * abs(np.log2(med_f0[x] / med_f0[y]))
                    pairs.append([x, y, round(st, 2)])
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
            "language": lang, "total_lines": len(man),
            "avg_cer": float(np.mean([x["cer"] for x in man])),
            "max_cer": float(np.max([x["cer"] for x in man])),
            "n_cer_over_2pct": sum(1 for x in man if x["cer"] > 0.02),
            "cer3": summ,
            "f0_medians": med_f0, "f0_method": "pyin (librosa), fallback autocorr",
            "g9_pairs_semitones": all_pairs, "g9_passed": g9_all,
            "g9_per_clip": per_clip,
            "g9_all_clips_passed": all(v["g9"] for v in per_clip.values()),
        }
        (d / f"qc_summary_{lang}.json").write_text(
            json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

        out[lang] = summ
        print(f"[{lang.upper()}] n={summ['n']} CER toàn câu {summ['avg_cer']*100:.2f}% "
              f"· bỏ số {summ['avg_nonum']*100:.2f}% · bỏ tên riêng {summ['avg_prop']*100:.2f}% "
              f"| thân bài (bỏ CTA): {summ['body_cer']*100:.2f}% | >2%: {summ['n_gt2pct']} câu | "
              f"G9 {('ĐẠT' if g9_all and summary['g9_all_clips_passed'] else 'TRƯỢT')} "
              f"F0={ {k: round(v,1) for k,v in med_f0.items()} }", flush=True)
        for cid, v in per_clip.items():
            print(f"    {cid}: {v['roles']} {v['pairs_semitones']} -> {'OK' if v['g9'] else 'FAIL'}")
    p = HERE / "qc_cer3_tk13.json"
    merged = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
    merged.update(out)
    p.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
