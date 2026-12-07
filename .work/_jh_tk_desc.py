#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh lại MÔ TẢ DÀI (MoTa_Dai_TK*.txt) cho 8 clip TikTok Tin nóng Jensen Huang.

Lý do viết lại (07/12/2026): bản cũ dùng CHUNG một đoạn "VÌ SAO CHUYỆN NÀY ĐÁNG ĐỌC"
+ một khối "LƯU Ý" cho cả 8 clip ⇒ nội dung không khớp từng clip (cả 8 clip đều bị
ghi là "ba chiếc hộp, một bí mật và mười một ngày"; cả 8 clip đều nhắc cáo buộc tình
báo dù chỉ TK4 có). Bản mới: mỗi clip có đoạn giải thích riêng + các ý chính riêng
+ nguồn riêng + lưu ý riêng + câu hỏi tương tác.

Nguồn nội dung : .work/_jh_desc_vi.py · _jh_desc_en.py · _jh_desc_ja.py
Khung chung    : .work/_jh_tk_caption_meta.json (hook / chủ đề / tags / CTA)
Kiểm tra       : độ dài ≤ 4.000 (giới hạn ô Description của TikTok) · JA không lẫn
                  chữ Hán chỉ có trong tiếng Trung (bộ CN2JP) · không ký tự lẫn.

usage: py -3 .work/_jh_tk_desc.py
"""
import importlib
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
ROOT = HERE.parent
B = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang"
META = json.loads((HERE / "_jh_tk_caption_meta.json").read_text(encoding="utf-8"))
CLIPS = [f"TK{i}" for i in range(1, 9)]

DATA = {lang: importlib.import_module("_jh_desc_%s" % lang).CLIPS for lang in ("vi", "en", "ja")}

MAX_LEN = 4000          # giới hạn ô Description của TikTok
MAX_LEN_PROJECT = 5000  # luật dự án (KE_HOACH_TIKTOK)

HEAD = {
    "vi": ("VÌ SAO CHUYỆN NÀY ĐÁNG ĐỌC", "TRONG CLIP NÀY", "NGUỒN THAM KHẢO", "LƯU Ý"),
    "en": ("WHY THIS ONE IS WORTH YOUR TIME", "IN THIS CLIP", "SOURCES", "PLEASE NOTE"),
    "ja": ("なぜこの事件が重要なのか", "このクリップの内容", "参考資料", "ご注意"),
}
TOP = {
    "vi": ("Tin nóng · {chude}", "Hồ sơ có thật, dữ liệu có nguồn."),
    "en": ("Breaking News · {chude}", "Real case file, source-verified."),
    "ja": ("速報 · {chude}", "実在の事件ファイル、情報源は明記。"),
}
CTA = {
    "vi": "📺 Tập đầy đủ trên YouTube — link trong bio",
    "en": "📺 Watch the full episode on YouTube — link in bio",
    "ja": "📺 全編をYouTubeで公開中 — プロフィールのリンクから",
}
COMMON = {
    "vi": [
        "Nội dung không phù hợp cho trẻ em.",
        "Đây là bản phân tích tâm lý hành vi mang tính giáo dục, không thay thế tư vấn y khoa, tâm lý hay pháp lý.",
        "Kênh không chẩn đoán tâm thần cho bất kỳ ai; các nhận định là khung lý thuyết và kịch bản có điều kiện, không phải kết luận.",
        "Lời của Người dân là bình luận mạng xã hội dựng lại để minh hoạ, không phải lời người thật.",
        "Giọng đọc, hình ảnh và âm nhạc được tạo bằng công cụ AI (nội dung tổng hợp / AIGC).",
    ],
    "en": [
        "Not suitable for children.",
        "Educational behavioral-psychology analysis; not a substitute for medical, psychological or legal advice.",
        "The channel makes no psychiatric diagnosis of anyone; statements are theoretical frameworks and conditional scenarios, not conclusions.",
        "Viewer voices are reconstructed social-media-style comments for illustration, not real people.",
        "Voices, imagery and music were generated with AI tools (synthetic / AIGC content).",
    ],
    "ja": [
        "お子様向けではありません。",
        "教育目的の行動心理学分析であり、医学的・心理学的・法的助言に代わるものではありません。",
        "特定の人物への精神医学的診断は行いません。内容は理論的枠組みと条件付きシナリオであり、結論ではありません。",
        "視聴者の声はSNS風コメントの再現で、実在の人物ではありません。",
        "音声・画像・音楽はAIツールで作成しています（合成コンテンツ / AIGC）。",
    ],
}

# --- bộ chữ Hán chỉ có trong tiếng Trung (tái sử dụng từ .work/_ja_scan_cn_only.py) ---
try:
    _cn = importlib.import_module("_ja_scan_cn_only")
    CN2JP = _cn.CN2JP
except Exception:  # noqa: BLE001
    CN2JP = {}

BANNED_OTHER = {
    "cyrillic": (0x0400, 0x04FF),
    "greek": (0x0370, 0x03FF),
    "hangul": (0xAC00, 0xD7AF),
    "arabic": (0x0600, 0x06FF),
}
CJK = (0x4E00, 0x9FFF)


def build(lang, clip):
    m = META[clip][lang]
    d = DATA[lang][clip]
    h1, h2, h3, h4 = HEAD[lang]
    t2, t3 = TOP[lang]
    parts = [
        "%s 👁️" % m["hook"],
        "",
        t2.format(chude=m["chude"]),
        t3,
        "",
        "——————\n%s\n——————" % h1,
        d["why"],
        "",
        "——————\n%s\n——————" % h2,
    ]
    parts += ["• " + p for p in d["points"]]
    parts += [
        "",
        "——————\n%s\n——————" % h3,
        "• " + d["src"],
        "",
        "——————\n%s\n——————" % h4,
    ]
    parts += ["• " + d["note"]] + ["• " + c for c in COMMON[lang]]
    parts += ["", d["q"], "", CTA[lang], "", m["tags"]]
    return "\n".join(parts) + "\n"


def check(lang, clip, text):
    errs = []
    n = len(text)
    if n > MAX_LEN:
        errs.append("dai %d > %d" % (n, MAX_LEN))
    if n > MAX_LEN_PROJECT:
        errs.append("dai %d > %d (luat du an)" % (n, MAX_LEN_PROJECT))
    if "AmberEyes" not in text:
        errs.append("thieu #AmberEyes")
    if text.count("#") < 5:
        errs.append("it hashtag (%d)" % text.count("#"))
    for name, (a, b) in BANNED_OTHER.items():
        hits = sorted({c for c in text if a <= ord(c) <= b})
        if hits:
            errs.append("ky tu %s: %s" % (name, "".join(hits)))
    if lang == "ja":
        cn = sorted({c for c in text if c in CN2JP})
        if cn:
            errs.append("chu Han chi co trong tieng Trung: %s -> %s"
                        % ("".join(cn), "".join(CN2JP[c] for c in cn)))
    else:
        cjk = sorted({c for c in text if CJK[0] <= ord(c) <= CJK[1]})
        if cjk:
            errs.append("co ky tu CJK: %s" % "".join(cjk))
    return n, errs


print("%-9s %-6s %7s %6s %s" % ("lang/clip", "ket", "chars", "doi", "loi"))
bad = 0
for lang in ("vi", "en", "ja"):
    for clip in CLIPS:
        text = build(lang, clip)
        n, errs = check(lang, clip, text)
        st = "OK" if not errs else "LOI"
        if errs:
            bad += 1
        print("%-9s %-6s %7d %6d %s" % (lang + "/" + clip, st, n, n - len(text), "; ".join(errs)))
        if not errs:
            (B / lang / ("MoTa_Dai_%s.txt" % clip)).write_text(text, encoding="utf-8", newline="\n")
print("\nLOI:", bad, "/ 24")
print("ghi file: MoTa_Dai_TK*.txt trong thu muc vi/en/ja")
