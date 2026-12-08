#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3e — phép đo THỨ HAI, hoàn toàn cục bộ: đối chiếu CHÉP NGUYÊN VĂN của model với kịch bản.

Ý tưởng: nếu model nghe đúng, phần đầu nó chép phải khớp kịch bản từ vị trí 0.
Nếu đầu câu bị cắt, phần chép sẽ khớp kịch bản từ vị trí k > 0 ⇒ THỪA THIẾU Ở ĐẦU.

  - Chuẩn hoá bằng đúng bộ của ngôn ngữ (`vi_cer` / `en_cer` / `ja_cer`) ⇒ lệch
    kanji/kana hay dấu thanh không tính thành thiếu chữ.
  - offset = vị trí trong kịch bản mà đoạn chép bắt đầu khớp.
    offset > 0 ⇒ ĐẦU BỊ CẮT ; offset = 0 ⇒ khớp từ đầu ; không khớp ⇒ UNKNOWN.

Đây là phép đo KHÔNG phụ thuộc lời kết luận của model ⇒ dùng để
  (1) hiệu chuẩn bộ phân loại từ khoá, (2) bắt lỗi mà bộ lọc an toàn chặn.

Dùng:  python3 .work/_t43_offset_check.py ja|vi|en <file.jsonl>
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vi_cer  # noqa: E402
import en_cer  # noqa: E402
import ja_cer  # noqa: E402

MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}
QUOTE = re.compile(r"[\"“”「『]([^\"“”」』\n]{2,120})[\"“”」』]")


def transcription(desc):
    """Lấy phần CHÉP NGUYÊN VĂN (mục 1) của câu trả lời."""
    t = (desc or "").replace("**", "")
    i = t.find("書き起こし")
    if i < 0:
        i = t.find("Chép lại")
    if i < 0:
        i = t.find("Transcription")
    if i < 0:
        i = t.find("Onset")
    seg = t[i:i + 900] if i >= 0 else t[:900]
    # ưu tiên dấu nháy kép (tiếng Anh), sau đó « » (tiếng Việt), sau đó 「 」(tiếng Nhật)
    for pat in (r"\"([^\"\n]{2,120})\"", r"“([^”\n]{2,120})”", r"「([^」\n]{2,120})」",
                r"『([^』\n]{2,120})』"):
        m = re.search(pat, seg)
        if m:
            return m.group(1)
    m = QUOTE.search(seg)
    return m.group(1) if m else ""


def offset(ref, frag, lang):
    mod = MOD[lang]
    a = mod.norm_ref(ref or "")
    b = mod.norm_hyp((frag or "").lstrip(" .…·-–—"))
    if not a or not b:
        return None
    for k in range(0, min(len(a), 20)):
        L = min(12, len(b))
        if L >= 3 and a[k:k + L] == b[:L]:
            return k
    return None


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "ja"
    src = pathlib.Path(sys.argv[2])
    rows = [json.loads(l) for l in src.read_text(encoding="utf-8").splitlines() if l.strip()]
    from collections import Counter
    res = Counter()
    agree, disagree = [], []
    for r in rows:
        desc = r.get("desc") or ""
        ref = r.get("ref") or ""
        if not ref:
            ref = ""
        frag = transcription(desc)
        off = offset(ref, frag, lang)
        r["_offset"] = off
        r["_frag"] = frag[:80]
        if off is None:
            v = "UNKNOWN"
        elif off > 0:
            v = "CUT"
        else:
            v = "OK"
        kw = r.get("verdict")
        if v == "UNKNOWN":
            res["UNKNOWN"] += 1
        else:
            res[v] += 1
            if kw in ("CUT", "EXTRA_PREFIX") and v == "OK":
                disagree.append((r["id"], kw, v, frag[:40]))
            elif kw == "OK" and v == "CUT":
                disagree.append((r["id"], kw, v, frag[:40]))
    print(f"[{lang}] phép đo offset: {dict(res)}")
    print(f"  mâu thuẫn với phân loại từ khoá: {len(disagree)}")
    for d in disagree[:25]:
        print("   ", d)
    out = src.with_name(src.stem + "_offset.jsonl")
    out.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    print(f"-> {out}")


if __name__ == "__main__":
    main()
