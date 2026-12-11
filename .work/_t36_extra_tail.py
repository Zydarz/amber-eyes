#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3d — phát hiện lỗi ĐỌC THỪA TỪ ở ĐUÔI câu (Tập 36).

Vì sao cần script riêng (không sửa `qc_voice_sentence.py` — file dùng chung, L8/L9):
  - `qc_voice_sentence.py` chỉ phát hiện đuôi CÂM (im lặng), không phát hiện đuôi THỪA TỪ.
  - `_t36_scan_extra.py` đếm "số từ" (chunk ngăn cách bởi khoảng trắng) ⇒ ĐÚNG cho VI/EN
    nhưng SAI cho JA: Whisper tự chèn khoảng trắng trong tiếng Nhật, nên mọi câu đều
    "thừa từ" ⇒ 46/240 câu bị cờ giả. Đây là HIỆN TƯỢNG ĐO (M3c), không phải lỗi thành phẩm.

Cách đo ở đây — CĂN CHỈNH KÝ TỰ trên chuỗi đã chuẩn hoá:
  1. Chuẩn hoá cả bản gốc (ref) và bản ASR (hyp) bằng đúng bộ chuẩn hoá của ngôn ngữ
     (`vi_cer` / `en_cer` / `ja_cer`): tiếng Nhật đưa về kana + số về kanji ⇒ lệch
     kanji/kana của Whisper không còn tính thành "từ thừa".
  2. `difflib.SequenceMatcher` trên hai chuỗi ký tự ⇒ các khối `insert`/`replace` ở
     CUỐI chuỗi hyp là phần đọc thừa / đọc sai ở đuôi.
  3. Ngưỡng: phần đuôi thừa ≥ 6 ký tự hiệu hoá (≈ 2–3 âm tiết Nhật / 1 từ Việt-Anh)
     MÀ VẪN còn giống nội dung ⇒ nghi ngờ đọc thừa ở đuôi.

Dùng:  python3 .work/_t36_extra_tail.py vi|en|ja
Kết quả: .work/_t36_extra_tail_<lang>.json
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
TAG = {"vi": "t36", "en": "EN_t36", "ja": "JA_t36"}[LANG]
MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}[LANG]
MIN_TAIL = 6          # ký tự hiệu hoá
MIN_TAIL_JA = 4       # tiếng Nhật: 4 kana ≈ 2 âm tiết


def main():
    rows = json.loads((HERE / f"higgs_cer_rows_{TAG}.json").read_text(encoding="utf-8"))
    flagged = []
    for r in rows:
        a, b = MOD.norm_ref(r["text"]), MOD.norm_hyp(r["asr"])
        if not a or not b:
            continue
        sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
        ops = sm.get_opcodes()
        # tích lũp phần "thừa" ở đuôi: các opcode insert/replace liên tiếp chạm
        # tới cuối chuỗi hyp
        tail = []
        for tag, i1, i2, j1, j2 in reversed(ops):
            if tag == "equal":
                break
            tail.insert(0, (tag, i1, i2, j1, j2))
        if not tail:
            continue
        extra_chars = sum(j2 - j1 for tag, _, _, j1, j2 in tail)
        thr = MIN_TAIL_JA if LANG == "ja" else MIN_TAIL
        if extra_chars < thr:
            continue
        # phần đuôi hyp bị "thừa" = đoạn hyp không được ref bao phủ
        covered = sum(j2 - j1 for tag, _, _, j1, j2 in ops if tag == "equal")
        ratio = covered / len(b)
        flagged.append({
            "id": r["id"], "role": r["role"], "cer": r["cer"],
            "extra_chars": extra_chars, "tail_ratio": round(ratio, 3),
            "tail_ops": [{"tag": t, "ref": a[i1:i2], "hyp": b[j1:j2]} for t, i1, i2, j1, j2 in tail],
            "text": r["text"], "asr": r["asr"],
        })
    flagged.sort(key=lambda x: (-x["extra_chars"], x["cer"]))
    print(f"[{LANG}] nghi ngờ ĐỌC THỪA Ở ĐUÔI: {len(flagged)}/{len(rows)} câu "
          f"(ngưỡng ≥{MIN_TAIL_JA if LANG == 'ja' else MIN_TAIL} ký tự hiệu hoá)\n")
    for f in flagged:
        print(f"{f['id']:9} {f['role']:2} CER {f['cer']*100:6.2f}%  đuôi thừa {f['extra_chars']:3d} ký tự")
        for op in f["tail_ops"]:
            print(f"    [{op['tag']}] ref={op['ref']!r}  hyp={op['hyp']!r}")
    out = HERE / f"_t36_extra_tail_{LANG}.json"
    out.write_text(json.dumps(flagged, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n-> {out}")


if __name__ == "__main__":
    main()
