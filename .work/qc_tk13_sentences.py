#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cổng M3b cho TikTok Tập 13 — dùng lại logic của .work/qc_voice_sentence.py
nhưng nhận tên file TikTok (TK1.01#1 -> TK1.01_01.wav).

    /Users/duonganhhai/ai/.venv/bin/python .work/qc_tk13_sentences.py --langs vi en ja [--fix]
"""
import argparse
import hashlib
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qc_voice_sentence as Q

OUT_DIRS = {
    "vi": HERE / "audio_s_tk_t13_vi",
    "en": HERE / "audio_s_tk_t13_en",
    "ja": HERE / "audio_s_tk_t13_ja",
}


def fname(sid):
    ma, k = sid.split("#")
    return f"{ma}_{int(k):02d}.wav"


def run_lang(lang, fix):
    d = OUT_DIRS[lang]
    man = json.loads((d / f"manifest_tk_t13_{lang}.json").read_text(encoding="utf-8"))
    rows = []
    for it in man:
        p = d / fname(it["id"])
        txt = it.get("text", "")
        # JA: đếm KÝ TỰ (bỏ khoảng trắng) thay vì "từ" — \w+ biến cả câu Nhật thành 1 từ.
        words = len(txt.replace(" ", "").replace("\u3000", "")) if lang == "ja" else len(Q.re.findall(r"\w+", txt))
        r = {"id": it["id"], "role": it.get("vai"), "file": p.name, "words": words}
        if not p.exists():
            r.update(verdict="REGEN", why=["thiếu file"])
            rows.append(r)
            continue
        x, sr, _ = Q.read(p)
        m = Q.measure(x, sr)
        r["_x"], r["_sr"], r["_m"] = x, sr, m
        rows.append(r)

    wps = {}
    for role in {r["role"] for r in rows}:
        v = [r["words"] / r["_m"]["dur"] for r in rows
             if r["role"] == role and "_m" in r and r["_m"]["speech"] > 0.5
             and r["_m"]["gap_mid"] <= Q.GAP_MID_MAX and r["_m"]["active"] >= Q.ACTIVE_MIN]
        wps[role] = float(np.median(v)) if v else 2.5

    for r in rows:
        if "_m" not in r:
            continue
        x, sr, m = r.pop("_x"), r.pop("_sr"), r.pop("_m")
        why, verdict = [], "OK"
        exp = r["words"] / wps[r["role"]] if r["words"] else m["dur"]
        if m["gap_mid"] > Q.GAP_MID_MAX:
            why.append(f"câm giữa {m['gap_mid']:.1f}s")
        if m["active"] < Q.ACTIVE_MIN:
            why.append(f"có lời {m['active']:.0%}")
        if why:
            verdict = "REGEN"
        elif m["dur"] > Q.RATIO_MAX * exp or m["dur"] > exp + Q.OVER_MAX:
            verdict = "NGHE"
            why.append(f"dài {m['dur']:.1f}s / dự kiến {exp:.1f}s")
        elif m["lead"] > Q.LEAD_MAX or m["tail"] > Q.TAIL_MAX:
            verdict = "TRIM"
            why.append(f"câm đầu {m['lead']:.1f}s · đuôi {m['tail']:.1f}s")
            if fix:
                x = Q.trim(d / r["file"], x, sr, m, d / "_truoc_trim")
                m = Q.measure(x, sr)
                verdict = "TRIMMED"
        r.update(verdict=verdict, why=why, dur=round(m["dur"], 2), lead=round(m["lead"], 2),
                 tail=round(m["tail"], 2), gap_mid=round(m["gap_mid"], 2),
                 active=round(m["active"], 3), expected=round(exp, 2),
                 sha256=hashlib.sha256((d / r["file"]).read_bytes()).hexdigest()[:16])

    out = {"dir": str(d), "wps": wps, "items": rows}
    (d / "qc_voice_sentence.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    cnt = {v: sum(r["verdict"] == v for r in rows) for v in ("OK", "NGHE", "TRIM", "TRIMMED", "REGEN")}
    print(f"[{lang.upper()}] {len(rows)} câu · {cnt} · từ/s: " + ", ".join(f"{k} {v:.2f}" for k, v in sorted(wps.items())))
    for r in rows:
        if r["verdict"] in ("REGEN", "TRIM", "NGHE"):
            print(f"  {r['verdict']:5} {r['id']:10} {r.get('role')}: {'; '.join(r['why'])}")
    return cnt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", nargs="+", default=["vi", "en", "ja"])
    ap.add_argument("--fix", action="store_true")
    a = ap.parse_args()
    bad = False
    for lang in a.langs:
        c = run_lang(lang, a.fix)
        if c["REGEN"] or c["TRIM"]:
            bad = True
    print("KẾT QUẢ M3b:", "TRƯỢT" if bad else "ĐẠT")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
