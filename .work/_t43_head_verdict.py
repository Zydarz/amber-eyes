#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Phân loại lại kết quả quét đầu câu (M3e) — Tập 43.

Bài học từ 2 lần chạy sai:
  1. Phải TÁCH MỤC theo VỊ TRÍ MARKER (開始位置 / 語の始まり / 始まり方 / 開始状態
     và 先行 / 本文前), KHÔNG theo số thứ tự — model dùng lẫn "1. **...**" lẫn "• **...**".
  2. Phủ định phải áp theo CỬA SỔ NGAY SAU cụm cắt (≤ 60 ký tự), không áp cho cả đoạn:
     ví dụ "…（途中で切れて入ってきたものではありません）" ⇒ KHÔNG phải lỗi.

Kết luận: OK · CUT (đầu bị cắt) · EXTRA_PREFIX (có âm lạc tiền tố) · UNKNOWN

Dùng:  python3 .work/_t43_head_verdict.py ja
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
LANG = sys.argv[1] if len(sys.argv) > 1 else "ja"
P = HERE / f"_t43_headscan_{LANG}.jsonl"

START_MARKERS = ("開始位置", "語の始まり", "言葉の始まり", "始まり方", "開始状態",
                 "開始について", "の始まり")
PRE_MARKERS = ("先行する音", "本文前の音", "本文の前", "先行音", "先行する独立",
               "本文前の独立", "本文前")

CUT_STRONG = ("語の途中", "途中の音節", "最初の音節が欠けている", "音節の頭が欠ける",
              "語頭が欠落", "語頭の", "音節が欠落", "欠落しており", "脱落し",
              "途切れて", "途中から切り出", "頭が欠け", "語頭が欠けて", "語頭が切れて")
OK_STRONG = ("語の先頭できちんと", "きちんと始まって", "先頭から綺麗に", "頭切れはありま",
             "欠けていません", "欠落していません", "先頭から明瞭")
NEG = ("ではありません", "ありません", "ない", "not start", "does not", "no missing")
EXTRA_STRONG = ("独立した短い音節", "先行して入っています", "音節が先立って",
                "独立した音や別の音節", "独立した音や不要", "不 incondi")
EN_CUT = ("middle of a word", "mid-word", "clipped", "cut off", "truncated", "missing")
EN_OK = ("starts cleanly", "cleanly at", "properly", "starts at the beginning")


def sections(desc):
    """Tách theo vị trí marker → (đầu_câu, âm_lạc_tiền_tố)."""
    t = desc or ""
    def first_pos(markers):
        best = None
        for m in markers:
            i = t.find(m)
            if i >= 0 and (best is None or i < best):
                best = i
        return best
    s = first_pos(START_MARKERS)
    p = first_pos(PRE_MARKERS)
    if s is None and p is None:
        return t, ""
    if s is None:
        return t, t[p:]
    if p is None or p < s:
        return t[s:], ""
    return t[s:p], t[p:]


def cut_without_negation(sec, keys, negs):
    """True nếu có cụm 'cắt' KHÔNG bị phủ định trong 60 ký tự ngay sau."""
    for m in re.finditer("|".join(map(re.escape, keys)), sec):
        tail = sec[m.end():m.end() + 60]
        if not any(n in tail for n in negs):
            return True
    return False


def classify(desc, lang):
    start_sec, pre_sec = sections(desc)
    if lang == "ja":
        cut = cut_without_negation(start_sec, CUT_STRONG, NEG)
        extra = any(e in pre_sec or e in start_sec for e in EXTRA_STRONG)
        ok = any(o in start_sec for o in OK_STRONG)
        if extra:
            return "EXTRA_PREFIX"
        if cut:
            return "CUT"
        if ok:
            return "OK"
        return "UNKNOWN"
    low = start_sec.lower()
    cut = cut_without_negation(low, EN_CUT, ("does not", "no, ", "not start", "is not"))
    extra = "standalone syllable before" in pre_sec.lower() or "extra syllable before" in pre_sec.lower()
    ok = any(o in low for o in EN_OK)
    if extra:
        return "EXTRA_PREFIX"
    if cut:
        return "CUT"
    if ok:
        return "OK"
    return "UNKNOWN"


def main():
    rows = [json.loads(l) for l in P.read_text(encoding="utf-8").splitlines() if l.strip()]
    from collections import Counter
    for r in rows:
        r["verdict"] = classify(r.get("desc"), LANG)
    P.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    c = Counter(r["verdict"] for r in rows)
    print(f"[{LANG}] đã quét {len(rows)} câu · {dict(c)}")
    bad = sorted([r for r in rows if r["verdict"] in ("CUT", "EXTRA_PREFIX")], key=lambda r: r["id"])
    unk = sorted([r for r in rows if r["verdict"] == "UNKNOWN"], key=lambda r: r["id"])
    print(f"\nLỖI ĐẦU CÂU ({len(bad)}):\n  " + ", ".join(r["id"] for r in bad))
    print(f"\nCHƯA RÕ ({len(unk)}):\n  " + ", ".join(r["id"] for r in unk))
    (HERE / f"_t43_head_bad_{LANG}.txt").write_text(
        "\n".join(r["id"] for r in bad) + ("\n" if bad else ""), encoding="utf-8")
    print(f"\n-> .work/_t43_head_bad_{LANG}.txt")


if __name__ == "__main__":
    main()
