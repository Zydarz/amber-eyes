#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3e — phân loại lỗi ĐẦU CÂU cho Tập 43 (JA / VI / EN).

Ba bài học từ các lần chạy sai (ghi lại để không lặp lại):
  1. BỎ markdown trước khi so khớp — "onset is **cut off**" không khớp "onset is cut off".
  2. Phải CẮT THEO MỤC (mục "âm đầu của từ đầu tiên" / "Onset analysis"), không dò toàn
     văn bản — nếu không, phủ định ở mục 3 ("không có từ thừa") sẽ xoá nhầm kết luận.
  3. Phủ định phải xét TRƯỚC CẬN câu (tiếng Việt hay dùng "không X hay Y" để phủ định
     cả hai vế) và SAU trong cùng câu.

Dùng:  python3 .work/_t43_headcheck.py ja <file.jsonl> [full|crop]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ja_cer  # noqa: E402
import vi_cer  # noqa: E402
import en_cer  # noqa: E402

MOD = {"ja": ja_cer, "vi": vi_cer, "en": en_cer}

# ------------------------------------------------------------------ tiếng Nhật
JA_CUT = ("語頭が欠けて", "語頭が欠落", "語頭が切れて", "語頭が途切", "頭欠け", "頭が欠落",
          "途中の音節", "欠けて始ま", "欠落しており", "欠落し", "途切れて始ま",
          "途中から始ま", "頭が切れて", "語頭から始ま", "音頭が欠落", "先頭の音節が欠け",
          "途中の音")
JA_OK = ("語頭の欠けはなく", "語頭が欠けることなく", "頭切れはなく", "語頭の欠けはなし",
         "欠けはなく", "欠落はありま", "自然に始ま", "途切れなく", "明瞭に発音",
         "自然に発音", "原文の最初の語として自然", "語頭からきれいに", "語頭から綺麗",
         "欠落してい", "欠けていま", "語頭の欠落は", "語頭が明瞭", "欠落はありません",
         "語頭の欠けはありま", "語頭が欠けること", "語頭できちんと",
         "欠けることなく", "欠けることな", "音節の欠落や", "欠落や途中から")
JA_EXTRA = ("先行して入っています", "独立した音節", "音節が先立って", "入り込んで",
            "別の音節が入っ", "音節が前置き", "が前置き")

# ------------------------------------------------------------------ tiếng Việt
VI_CUT = ("GIỮA CHỪNG", "giữa chừng", "mất âm đầu", "mất phụ âm đầu", "bị cắt mất",
          "bị cắt", "bắt đầu ở giữa", "thiếu âm đầu", "cắt mất", "âm đầu bị mất",
          "bắt đầu đột ngột", "giữa chừng một từ")
VI_OK = ("có đầy đủ", "hoàn toàn đầy đủ", "không bị mất âm đầu", "bình thường và trọn vẹn",
         "không bị cắt", "trọn vẹn", "không mất", "nguyên vẹn", "không bị thiếu",
         "không bắt đầu ở giữa", "đầy đủ, rõ ràng", "rõ ràng, không bị mất",
         "không mất âm đầu", "đầu đủ", "có đầy đủ, rõ ràng")
VI_EXTRA = ("có từ thừa", "từ thừa", "lặp lại ở cuối", "thêm từ", "sau câu cuối",
            "lặp lại", "có từ/phụ âm đứng trước")

# ------------------------------------------------------------------ tiếng Anh
EN_CUT = ("onset is cut off", "onset is cut", "starts mid-word", "starts mid word",
          "begins abruptly mid-word", "clips in mid-word", "cut off", "missing the initial",
          "starts in the middle", "beginning of the word is missing", "onset is missing",
          "clipped", "truncated", "starts abruptly")
EN_OK = ("not cut off", "no missing", "complete beginning", "onset is complete", "is complete",
         "starts cleanly", "no missing initial", "fully present", "not clipped", "intact",
         "clearly pronounced", "starts at the beginning", "complete and", "not missing")
EN_EXTRA = ("extra word", "additional word", "after the final sentence", "repeated at the end",
            "extra syllable", "trailing")

NEG = ("いません", "ない", "なく", "ません", "おらず", "ずに", "無し",
       "không", "không bị", "no ", "not ", "without", "does not", "is not")


def norm(text):
    """Bỏ markdown + gộp khoảng trắng."""
    t = (text or "").replace("**", "").replace("*", "").replace(">", " ")
    t = t.replace("「", "「").replace("」", "」")
    return re.sub(r"[ \t]+", " ", t)


def start_section(text, lang):
    """Cắt phần 'âm đầu của từ đầu tiên'."""
    t = norm(text)
    if lang == "vi":
        i = t.find("Về âm đầu")
        if i < 0:
            i = t.find("âm đầu của từ đầu tiên")
        if i < 0:
            return t
        j = t.find("Về từ thừa", i)
        k = t.find("**3.", i)
        j = j if j > 0 else (k if k > 0 else len(t))
        return t[i:j]
    if lang == "en":
        for m in ("Onset Analysis", "Onset evaluation", "Onset Assessment", "Onset analysis",
                  "onset analysis", "On the onset", "About the onset"):
            i = t.find(m)
            if i >= 0:
                j = t.find("---", i)
                return t[i:j if j > 0 else len(t)]
        return t
    # JA: từ "開始位置" / "語の始まり" tới mục kế tiếp
    for m in ("開始位置", "語の始まり", "始まり方", "開始状態", "最初の一文字目",
              "冒頭の音の判定", "冒頭の判定", "冒頭の状態", "冒頭の音", "冒頭の判定結果"):
        i = t.find(m)
        if i >= 0:
            j = t.find("本文前", i)
            k = t.find("先行", i)
            cand = [x for x in (j, k) if x > 0]
            return t[i:min(cand)] if cand else t[i:]
    return t


def cut_without_negation(text, keys, win=45):
    """Cụm 'cắt' chỉ tính nếu KHÔNG bị phủ định trong cùng câu (trước hoặc sau)."""
    for m in re.finditer("|".join(map(re.escape, keys)), text):
        before = text[max(0, m.start() - win):m.start()]
        after = text[m.end():m.end() + win]
        before = re.split(r"[。\n]|(?<=[a-zA-ZÀ-ỹ])\.\s", before)[-1]
        after = re.split(r"[。\n]|(?<=[a-zA-ZÀ-ỹ])\.\s", after)[0]
        if any(n in after for n in NEG):
            continue
        if any(n in before for n in NEG):
            continue
        # tiếng Việt: "không X hay Y" ⇒ cả X lẫn Y đều bị phủ định
        if re.search(r"không[^.。]{0,45}(hay|hoặc)[^.。]{0,25}$", before):
            continue
        return True
    return False


# ============================================================ v2 (08/12/2026)
# Bài học từ take-check JA: 42/89 verdict ra UNKNOWN dù 2 lần nghe đều rõ ràng
# ("語の先頭できちんと始まっています" bị bỏ sót vì list cũ chỉ có "語頭できちんと" —
# có chữ "の" xen giữa). ⇒ tốn 75 câu sinh lại vô ích + bỏ sót take tốt.
#
# v2 chia làm 3 loại bằng chứng, đọc trên TOÀN BỘ mô tả (không cắt mục ⇒ tránh
# việc phần chép bị lẫn vào phần kết luận):
#   STRONG_OK — phủ định tường minh ("欠けていません", "頭欠けはありません", "not cut off")
#   WEAK_OK   — mệnh đề khẳng định đầu câu đầy đủ ("語の先頭…始まっている")
#   CUT_EV    — dấu hiệu bị cắt, đã loại trừ trường hợp bị phủ định
# Quy tắc: CUT thắng WEAK_OK; chỉ STRONG_OK mới thắng CUT (nếu STRONG_OK đến
# SAU CUT ⇒ kết luận cuối cùng là "đầy đủ").
V2_STRONG_OK = {
    "ja": [r"欠け[^。\n]{0,8}(ありません|ない|ません|なく|無い|なし)",
           r"欠落[^。\n]{0,8}(ありません|ない|ません|なく|無い|なし)",
           r"頭欠け[^。\n]{0,10}(ありません|ない|ません|なく|無い|なし)",
           r"途切れなく", r"明瞭に発音", r"自然に始ま", r"完全に始ま"],
    "en": [r"not cut off", r"no missing", r"is complete", r"starts cleanly",
           r"fully present", r"not clipped", r"intact", r"starts at the beginning",
           r"no clipping", r"clearly pronounced", r"nothing is missing"],
    "vi": [r"không bị cắt", r"không mất âm đầu", r"không bị mất", r"trọn vẹn",
           r"nguyên vẹn", r"không bị thiếu", r"không thiếu", r"đầy đủ, rõ ràng",
           r"không bị thiếu âm"],
}
V2_WEAK_OK = {
    "ja": [r"語[の]?先頭[^。\n]{0,45}始ま", r"語頭[^。\n]{0,45}始ま",
           r"先頭[^。\n]{0,25}始ま", r"頭[^。\n]{0,12}から[^。\n]{0,15}(始ま|入っ)"],
    "en": [r"(word|initial|first word|beginning|onset)[^.]{0,70}(is complete|is intact|"
           r"is present|starts cleanly|is whole)",
           r"starts[^.]{0,40}(cleanly|at the beginning of the word)"],
    "vi": [r"(đầu|âm đầu)[^.]{0,45}(đầy đủ|trọn vẹn|nguyên vẹn|bắt đầu đúng)"],
}
V2_CUT_EV = {
    "ja": [r"語[の]?途中", r"途中[^。\n]{0,14}始ま", r"音節[^。\n]{0,5}(欠|切)",
           r"欠落", r"欠け", r"切れて", r"途切", r"欠い", r"頭が欠",
           r"語頭[^。\n]{0,14}(欠|切)"],
    "en": [r"mid-word", r"cut off", r"clipped", r"truncated", r"missing the initial",
           r"onset is missing", r"starts abruptly", r"in the middle of a word",
           r"begins in the middle", r"partial word", r"missing onset", r"cut mid",
           r"starts mid", r"missing the beginning"],
    "vi": [r"giữa chừng", r"mất âm đầu", r"bị cắt", r"cắt mất", r"thiếu âm đầu",
           r"bắt đầu ở giữa", r"âm đầu bị thiếu", r"bị mất", r"giữa một từ",
           r"thiếu âm đầu của"],
}


def _negated(text, pos, end, win=45):
    """Cụm tại [pos,end) có bị phủ định trong cùng câu (trước hoặc sau) không?"""
    before = text[max(0, pos - win):pos]
    after = text[end:end + win]
    before = re.split(r"[。\n]|(?<=[a-zA-ZÀ-ỹ])\.\s", before)[-1]
    after = re.split(r"[。\n]|(?<=[a-zA-ZÀ-ỹ])\.\s", after)[0]
    if any(n in after for n in NEG):
        return True
    if any(n in before for n in NEG):
        return True
    if re.search(r"không[^.。]{0,45}(hay|hoặc)[^.。]{0,25}$", before):
        return True
    return False


def _match_pats(text, pats):
    """Trả về (vị_trí_cuối, số_lần) của các mẫu khớp trong text."""
    best, cnt = -1, 0
    for p in pats:
        for m in re.finditer(p, text):
            cnt += 1
            best = max(best, m.end())
    return best, cnt


def classify_v2(desc, lang="ja"):
    """Phân loại v2: bằng chứng ngữ nghĩa + phủ định + thứ tự kết luận."""
    t = norm(desc)
    if not t:
        return "UNKNOWN"
    so, _ = _match_pats(t, V2_STRONG_OK[lang])
    wo, _ = _match_pats(t, V2_WEAK_OK[lang])
    cut_pos = -1
    for p in V2_CUT_EV[lang]:
        for m in re.finditer(p, t):
            if _negated(t, m.start(), m.end()):
                continue
            cut_pos = max(cut_pos, m.end())
    has_cut = cut_pos >= 0
    has_so = so >= 0
    has_wo = wo >= 0
    if has_cut and not has_so:
        return "CUT"
    if has_so and not has_cut:
        return "OK"
    if has_so and has_cut:
        return "OK" if so > cut_pos else "CUT"
    if has_wo and not has_cut:
        return "OK"
    if has_wo and has_cut:
        return "CUT"
    return "UNKNOWN"


def classify_full(desc, lang="ja"):
    t = norm(desc)
    if not t:
        return "UNKNOWN"
    sec = start_section(t, lang)
    if lang == "ja":
        cut, ok, extra = JA_CUT, JA_OK, JA_EXTRA
    elif lang == "vi":
        cut, ok, extra = VI_CUT, VI_OK, VI_EXTRA
    else:
        cut, ok, extra = EN_CUT, EN_OK, EN_EXTRA
    is_cut = cut_without_negation(sec, cut)
    # ưu tiên dấu hiệu "sạch" khi có phủ định tường minh (đáng tin hơn)
    has_ok = any(o in sec for o in ok)
    if is_cut:
        return "CUT"
    if has_ok:
        return "OK"
    if any(e in t for e in extra):
        return "EXTRA_PREFIX"
    # v1 không rõ ⇒ thử v2 (bằng chứng ngữ nghĩa trên toàn bộ mô tả)
    v2 = classify_v2(t, lang)
    if v2 != "UNKNOWN":
        return v2
    return "UNKNOWN"


def _first_quote(text):
    """Lấy đoạn trích dài nhất trong ngoặc kép — KHÔNG lấy đoạn đầu tiên.

    Bài học 08/12/2026: mô tả kiểu "…（「おじ」の「お」）できちんと始まって" có
    nhiều ngoặc kép NGẮN (gloss), còn phần chép thật thường KHÔNG nằm trong ngoặc.
    Lấy quote đầu tiên ⇒ "おじ" (2 ký tự) ⇒ không căn được ⇒ UNKNOWN.
    """
    qs = re.findall(r"[「『]([^」』]{1,160})[」』]", text or "")
    if not qs:
        return ""
    long_qs = [q for q in qs if len(q.strip()) >= 6]
    if long_qs:
        return max(long_qs, key=len).strip()
    return max(qs, key=len).strip()


# Nhãn phần chép nguyên văn trong mô tả của model (dùng để căn chỉnh định lượng)
_TRANS_LABEL = {
    "ja": ("書き起こし",),
    "en": ("transcription", "transcript", "what i hear"),
    "vi": ("chép lại", "bản chép", "ghi âm", "những gì nghe được", "chép nguyên văn",
           "chính xác"),
}
# Câu kết luận KHÔNG phải phần chép → loại khỏi ứng viên
_REJECT_TEXT = {
    "ja": ("判定", "以下", "結果", "確認"),
    "en": ("determin", "onset", "starting at", "begins at", "starts at",
           "the first sound", "first syllable", "conclusion"),
    "vi": ("âm đầu", "kết luận", "nhận định", "đánh giá"),
}


def extract_transcription(desc, lang="ja"):
    """Rút phần chép nguyên văn (sau nhãn) — dùng để căn chỉnh với kịch bản."""
    t = norm(desc)
    low = t.lower()
    best = ""
    for lab in _TRANS_LABEL[lang]:
        start = 0
        while True:
            i = low.find(lab, start)
            if i < 0:
                break
            s = t[i + len(lab):]
            s = s.lstrip(" \t\n:*-–—•>）)】】\"'")
            s = s.split("\n")[0].strip()
            for cut in ("###", "---", "**"):
                if cut in s:
                    s = s.split(cut)[0].strip()
            s = s.strip(" 「」『』【】\"'")
            if len(s) >= 6 and not any(r in s for r in _REJECT_TEXT[lang]):
                if len(s) > len(best):
                    best = s
            start = i + len(lab)
    if best:
        return best
    return _first_quote(t)


def _align_offset(ref, hyp, lang):
    """So khớp chép nguyên văn với kịch bản → vị trí lệch (0 = khớp ngay đầu)."""
    mod = MOD[lang]
    a, b = mod.norm_ref(ref or ""), mod.norm_hyp(hyp or "")
    if not a or not b:
        return None
    for k in range(0, min(len(a), 16)):
        L = min(10, len(b))
        if L >= 4 and a[k:k + L] == b[:L]:
            return k
    return None


def classify_crop(desc, ref, lang="ja"):
    """Crop 2,5 s: bằng chứng ngữ nghĩa (v2) + căn chỉnh định lượng với kịch bản.

    Thứ tự quyết định (sửa 08/12/2026):
      1. Bằng chứng ngữ nghĩa trong mô tả (có xử lý phủ định) là CHÍNH.
      2. Nếu mô tả không rõ ⇒ dùng căn chỉnh chép nguyên văn với kịch bản.
      3. Lệch > 0 ⇒ CUT; khớp ngay đầu ⇒ OK.
    Lưu ý: KHÔNG dùng căn chỉnh để đảo kết luận "CUT" của model — model đa
    phương thức có thể TỰ HOÀN CHỈNH từ bị cắt theo ngữ cảnh (chính là lỗi
    M3e mà ta đang săn), nên "chép khớp đầu" không chứng minh âm đầu còn đủ.
    """
    t = norm(desc)
    if not t:
        return "UNKNOWN"
    frag = extract_transcription(desc, lang)
    off = _align_offset(ref, frag, lang)
    kw = classify_v2(desc, lang)
    if kw != "UNKNOWN":
        return kw
    v1 = classify_full(desc, lang)
    if v1 != "UNKNOWN":
        return v1
    if off == 0:
        return "OK"
    if off is not None and off > 0:
        return "CUT"
    return "UNKNOWN"


def main():
    LANG = sys.argv[1] if len(sys.argv) > 1 else "ja"
    SRC = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / f"_t43_fullscan_{LANG}.jsonl"
    MODE = sys.argv[3] if len(sys.argv) > 3 else "full"
    rows = [json.loads(l) for l in SRC.read_text(encoding="utf-8").splitlines() if l.strip()]
    from collections import Counter
    for r in rows:
        r["verdict"] = (classify_crop(r.get("desc"), r.get("ref", ""), LANG) if MODE == "crop"
                        else classify_full(r.get("desc"), LANG))
    SRC.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    print(f"[{LANG}/{MODE}] {len(rows)} câu · {dict(Counter(r['verdict'] for r in rows))}")
    bad = sorted([r for r in rows if r["verdict"] in ("CUT", "EXTRA_PREFIX")], key=lambda r: r["id"])
    unk = [r for r in rows if r["verdict"] in ("UNKNOWN", "BLOCKED")]
    print(f"LỖI ({len(bad)}): " + ", ".join(r["id"] for r in bad))
    if unk:
        print(f"CHƯA RÕ ({len(unk)}): " + ", ".join(r["id"] for r in unk))
    # CHỈ ghi đè danh sách câu lỗi khi nguồn là file fullscan — nếu không, lần chạy
    # phân loại take-check sẽ XOÁ danh sách đã sinh (sự cố 08/12/2026).
    if "_fullscan_" in SRC.name:
        (HERE / f"_t43_head_bad_{LANG}.txt").write_text(
            "\n".join(r["id"] for r in bad) + ("\n" if bad else ""), encoding="utf-8")


if __name__ == "__main__":
    main()
