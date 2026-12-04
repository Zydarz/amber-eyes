#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo CER 3 vế cho TikTok Tập 12 (Q3a): toàn câu · bỏ số · bỏ tên riêng.

Lưu bản ASR thật vào JSON để lần sau không phải chạy lại (A14: CẤM dùng ASR cũ
cho kết luận mới — nhưng ở đây mỗi lần chạy đều transcribe lại từ file hiện tại).

    /Users/duonganhhai/ai/.venv/bin/python .work/qc_tk12_cer3.py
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

MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}


def main():
    from faster_whisper import WhisperModel
    wm = WhisperModel("small", device="cpu", compute_type="int8")
    out = {}
    for lang in ("vi", "en", "ja"):
        d = HERE / f"audio_s_tk_t12_{lang}"
        man = json.loads((d / f"manifest_tk_t12_{lang}.json").read_text(encoding="utf-8"))
        mod = MOD[lang]
        rows = []
        for it in man:
            segs, _ = wm.transcribe(str(d / it["file"]), language=lang, beam_size=5)
            asr = " ".join(s.text for s in segs).strip()
            rows.append({
                "id": it["id"], "role": it["vai"], "text": it["text"], "asr": asr,
                "cer": round(mod.cer_pair(it["text"], asr), 4),
                "cer_nonum": round(mod.cer_pair_nonum(it["text"], asr), 4),
                "cer_prop": round(mod.cer_pair_prop(it["text"], asr), 4),
            })
        cta = [r for r in rows if "Amber Eyes" in r["text"] or "アンバー" in r["text"]]
        body = [r for r in rows if r not in cta]
        def avg(rs, k):
            return float(np.mean([r[k] for r in rs])) if rs else 0.0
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
        out[lang] = summ
        print(f"[{lang.upper()}] n={summ['n']} CER toàn câu {summ['avg_cer']*100:.2f}% "
              f"· bỏ số {summ['avg_nonum']*100:.2f}% · bỏ tên riêng {summ['avg_prop']*100:.2f}% "
              f"| thân bài (bỏ CTA): {summ['body_cer']*100:.2f}% / {summ['body_nonum']*100:.2f}% / "
              f"{summ['body_prop']*100:.2f}% | >2%: {summ['n_gt2pct']} câu "
              f"({summ['n_gt2pct_prop']} câu sau khi bỏ tên riêng)", flush=True)
    (HERE / "qc_cer3_tk12.json").write_text(json.dumps(out, ensure_ascii=False, indent=2),
                                           encoding="utf-8")


if __name__ == "__main__":
    main()
