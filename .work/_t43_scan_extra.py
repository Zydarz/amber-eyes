#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quét tìm câu bị ĐỌC THỪA TỪ (hallucination đuôi câu) — bổ sung cho M3b.

M3b (qc_voice_sentence.py) chỉ phát hiện đuôi CÂM (im lặng) bằng mốc thời gian từ
Whisper; NÓ KHÔNG phát hiện đuôi THỪA TỪ (mô hình đọc thêm từ ngoài kịch bản).
Vì vậy phải so ĐỘ DÀI nội dung: nếu ASR có NHIỀU từ hơn kịch bản ⇒ có thể đọc thừa.

Dùng:  python3 .work/_t43_scan_extra.py vi|en|ja
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
LANG = sys.argv[1] if len(sys.argv) > 1 else "vi"
TAG = {"vi": "t43", "en": "EN_t43", "ja": "JA_t43"}[LANG]


def norm(s):
    s = s.lower()
    s = re.sub(r"[^0-9a-z\u00c0-\u024f\u3040-\u30ff\u4e00-\u9fff]+", " ", s)
    return " ".join(s.split())


def main():
    p = HERE / f"higgs_cer_rows_{TAG}.json"
    rows = json.loads(p.read_text(encoding="utf-8"))
    flagged = []
    for r in rows:
        a, b = norm(r["text"]), norm(r["asr"])
        na, nb = len(a.split()), len(b.split())
        if nb == 0:
            continue
        extra = nb - na
        # chỉ nghi ngờ khi ASR dài hơn bản gốc ≥ 2 từ VÀ tỉ lệ CER ≥ 5%
        if extra >= 2 and r["cer"] >= 0.05:
            flagged.append((r, extra, na, nb))
    flagged.sort(key=lambda x: -x[1])
    print(f"[{LANG}] nghi ngờ đọc thừa: {len(flagged)}/{len(rows)} câu\n")
    for r, extra, na, nb in flagged:
        print(f"{r['id']:9} {r['role']:2} CER {r['cer']*100:6.2f}%  "
              f"gốc {na:3d} từ → ASR {nb:3d} từ (+{extra})")
        print(f"   gốc: {r['text'][:96]}")
        print(f"   ASR: {r['asr'][:96]}")
    out = HERE / f"_t43_extra_{LANG}.json"
    out.write_text(json.dumps([{"id": r["id"], "role": r["role"], "cer": r["cer"],
                                "text": r["text"], "asr": r["asr"], "extra_tokens": e}
                               for r, e, _, _ in flagged], ensure_ascii=False, indent=1),
                   encoding="utf-8")
    print(f"\n-> {out}")


if __name__ == "__main__":
    main()
