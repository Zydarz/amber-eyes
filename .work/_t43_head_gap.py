#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3e — phát hiện lỗi ĐẦU CÂU BỊ CẮT MẤT (truncated beginning) — Tập 43.

Bối cảnh (phát hiện 08/12/2026 khi nghe thật bản JA):
  Higgs Audio v3 đôi khi CẮT MẤT âm đầu của từ đầu tiên. Ví dụ:
    2.05#4  gốc "両親が自らの放縦な生活…"  → audio bắt đầu bằng "…しんが"
    2.04#1  gốc "事件直後から開始した…"      → audio bắt đầu bằng "…けん直後から"
    2.09#2  gốc "自らの完全犯罪を…"          → audio bắt đầu bằng "…izuから"
    4.03#3  gốc "…熱心な18歳の少女が…"      → audio bắt đầu bằng "…しんな18歳"
  M3b KHÔNG bắt được lỗi này (M3b chỉ đo câm giữa/đuôi-câm/thời lượng);
  quét theo "số từ" cũng không bắt được.

Cách đo — CĂN CHỈNH KÝ TỰ rồi đo "độ lệch đầu" (head offset):
  1. Chuẩn hoá ref (kịch bản) và hyp (ASR) bằng bộ chuẩn hoá của ngôn ngữ
     (`ja_cer` đưa về kana + số về kanji) ⇒ lệch kanji/kana của Whisper
     không tính thành thiếu chữ.
  2. `difflib.SequenceMatcher` → khối khớp đầu tiên (largest matching block
     có ref-start < HEAD_WINDOW).
  3. head_offset = vị trí (ký tự) trong ref mà khối khớp đầu tiên BẮT ĐẦU.
     head_offset lớn ⇒ đầu câu bị mất chữ.
  4. Ngưỡng: head_offset ≥ HEAD_MIN ⇒ nghi ngờ bị cắt đầu.

Dùng:  python3 .work/_t43_head_gap.py vi|en|ja
Kết quả: .work/_t43_head_gap_<lang>.json
"""
import difflib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vi_cer  # noqa: E402
import en_cer  # noqa: E402
import ja_cer  # noqa: E402

LANG = sys.argv[1] if len(sys.argv) > 1 else "vi"
TAG = {"vi": "t43", "en": "EN_t43", "ja": "JA_t43"}[LANG]
MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}[LANG]
HEAD_WINDOW = 30      # chỉ xét khối khớp có ref-start < 30 ký tự
HEAD_MIN = 3         # ≥ 3 ký tự hiệu hoá mất ở đầu ⇒ nghi ngờ cắt đầu
HEAD_MIN_JA = 2      # Nhật: 2 kana ≈ 1 âm tiết


def head_offset(a, b):
    """Vị trí trong `a` (ref) mà khối khớp dài nhất ở cửa sổ đầu bắt đầu."""
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    best = None
    for i, j, n in sm.get_matching_blocks():
        if i >= HEAD_WINDOW:
            break
        if best is None or n > best[2]:
            best = (i, j, n)
    if not best or best[2] < 2:
        return None, None
    return best[0], best[2]


def main():
    rows = json.loads((HERE / f"higgs_cer_rows_{TAG}.json").read_text(encoding="utf-8"))
    flagged = []
    for r in rows:
        a, b = MOD.norm_ref(r["text"]), MOD.norm_hyp(r["asr"])
        if not a or not b:
            continue
        off, n = head_offset(a, b)
        if off is None:
            continue
        thr = HEAD_MIN_JA if LANG == "ja" else HEAD_MIN
        if off >= thr:
            flagged.append({"id": r["id"], "role": r["role"], "cer": r["cer"],
                            "head_offset": off, "match_len": n,
                            "ref_head": a[:off + 14], "hyp_head": b[:24],
                            "text": r["text"], "asr": r["asr"]})
    flagged.sort(key=lambda x: -x["head_offset"])
    print(f"[{LANG}] nghi ngờ ĐẦU CÂU BỊ CẮT: {len(flagged)}/{len(rows)} câu "
          f"(head_offset ≥ {HEAD_MIN_JA if LANG == 'ja' else HEAD_MIN} ký tự)\n")
    for f in flagged:
        print(f"{f['id']:9} {f['role']:2} CER {f['cer']*100:6.2f}%  mất {f['head_offset']:2d} ký tự đầu")
        print(f"   ref đầu: {f['ref_head']}")
        print(f"   hyp đầu: {f['hyp_head']}")
    out = HERE / f"_t43_head_gap_{LANG}.json"
    out.write_text(json.dumps(flagged, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n-> {out}")


if __name__ == "__main__":
    main()
