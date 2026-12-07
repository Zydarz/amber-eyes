#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh CAPTION cho 8 clip TikTok Tin nong Jensen Huang (VI/EN/JA).

Nguon: .work/_jh_tk_caption_meta.json (hook/chu de/tags) + timeline do that (thoi luong).
Kiem tra: caption <= 2200 ky tu (T5/T11) · hashtag 5-8 co #AmberEyes ·
          nhan AIGC nam trong phan dan (T3).

MO TA DAI KHONG con sinh o day (07/12/2026): v1 mo ta dai dung CHUNG mot doan
"Vi sao chuyen nay dang doc" + mot khoi "Lu u" cho ca 8 clip => noi dung khong
khop tung clip. Da tach: mo ta dai do .work/_jh_tk_desc.py sinh tu
.work/_jh_desc_{vi,en,ja}.py. Script nay CHI ghi Caption_TK*.txt.

Usage: py -3 .work/_jh_tk_caption.py
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
B = ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang"
META = json.loads((ROOT / ".work" / "_jh_tk_caption_meta.json").read_text(encoding="utf-8"))
LANGS = {"vi": "vi", "en": "en", "ja": "ja"}
CLIPS = [f"TK{i}" for i in range(1, 9)]

SRC = {
    "vi": "techcrunch.com — timeline vụ việc · CNBC — phiên điều trần 03/12/2026 · "
          "New York Times · Newsweek · Fortune · Benzinga · CBC",
    "en": "techcrunch.com — case timeline · CNBC — Senate testimony 03/12/2026 · "
          "New York Times · Newsweek · Fortune · Benzinga · CBC",
    "ja": "techcrunch.com — 事件経過 · CNBC — 上院証言 2026年12月3日 · "
          "New York Times · Newsweek · Fortune · Benzinga · CBC",
}

TPL = {
    "vi": dict(
        aigc="Nội dung do AI tạo hình và giọng, dùng để phân tích tâm lý — không phải phóng sự.",
        line2="Tin nóng · {chude}",
        line3="Hồ sơ có thật, dữ liệu có nguồn.",
        line6="📺 {yt}",
        line7="🔎 Tin nóng · phân tích tâm lý hành vi · hồ sơ có thật",
        head="{hook} 👁️",
    ),
    "en": dict(
        aigc="Content created with AI assistance for behavioral analysis. Not journalism.",
        line2="Breaking News · {chude}",
        line3="Real case file, source-verified.",
        line6="📺 {yt}",
        line7="🔎 Breaking news · behavioral psychology · real case file",
        head="{hook} 👁️",
    ),
    "ja": dict(
        aigc="音声・画像・音楽はAIで作成しています（合成コンテンツ / AIGC）。",
        line2="速報 · {chude}",
        line3="実在の事件ファイル、信息源は明記。",
        line6="📺 {yt}",
        line7="🔎 速報 · 行動心理学の分析 · 実在の事件ファイル",
        head="{hook} 👁️",
    ),
}

NOTE = {
    "vi": "Ghi chú khi đăng (KHÔNG dán vào caption):\n"
          "- BẬT toggle \"Nội dung do AI tạo\" (AI-generated content) — TikTok bắt buộc nhãn AIGC.\n"
          "- Dòng nhãn AIGC ĐÃ nằm sẵn trong phần dán: không cần thêm khi dán.\n"
          "- Link YouTube tập dài: điền vào ô \"Links / Website\" trong Edit profile (chỉ ô này click được).\n"
          "- URL gõ tay trong caption/bio KHÔNG click được.\n",
    "en": "Publishing notes (DO NOT paste into caption):\n"
          "- TOGGLE ON 'AI-generated content' label on TikTok.\n"
          "- The AIGC line is already inside the pasteable part.\n"
          "- Put the YouTube episode URL in the 'Links / Website' field of Edit profile (only that field is clickable).\n",
    "ja": "投稿時の注意（キャプションには貼り付けないこと）:\n"
          "- TikTokの「AI生成コンテンツ」トグルをONにしてください。\n"
          "- AIGCの記載は貼り付け可能な部分にすでに入っています。\n"
          "- YouTube本のURLはプロフィールの「Links / Website」欄に入れてください。\n",
}

DUR_LINE = {
    "vi": "- Thời lượng đo thật: {d:.1f} s ({n} câu).\n",
    "en": "- Measured duration: {d:.1f} s ({n} lines).\n",
    "ja": "- 実測尺: {d:.1f}秒（{n}文）。\n",
}
FILE_LINE = {
    "vi": "- File video: {clip}_video.mp4 (1080×1920, 30 fps).\n",
    "en": "- Video file: {clip}_video.mp4 (1080×1920, 30 fps).\n",
    "ja": "- 動画ファイル: {clip}_video.mp4 (1080×1920, 30 fps).\n",
}

results = []
for lang in LANGS:
    for clip in CLIPS:
        d = B / lang
        tl_p = d / f"{clip}_timeline.json"
        if not tl_p.exists():
            results.append((lang, clip, "THIEU TIMELINE", 0, 0))
            continue
        tl = json.loads(tl_p.read_text(encoding="utf-8"))
        dur = float(tl["total"])
        n = len(tl["sentences"])
        m = META[clip][lang]
        t = TPL[lang]
        tags = m["tags"]
        cap = "\n".join([
            t["head"].format(hook=m["hook"]),
            "",
            t["line2"].format(chude=m["chude"]),
            t["line3"],
            "",
            t["line6"].format(yt=m["yt"]),
            t["line7"],
            "",
            t["aigc"],
            "",
            tags,
        ])
        dan = cap.split("\n---\n")[0]
        note = (NOTE[lang]
                + DUR_LINE[lang].format(d=dur, n=n)
                + FILE_LINE[lang].format(clip=clip))
        (d / f"Caption_{clip}.txt").write_text(cap + "\n---\n" + note, encoding="utf-8", newline="\n")
        ntags = len(tags.split())
        errs = []
        if len(dan) > 2200:
            errs.append(f"caption {len(dan)}>2200")
        if not 5 <= ntags <= 8:
            errs.append(f"hashtag {ntags}")
        if "#AmberEyes" not in tags:
            errs.append("thieu #AmberEyes")
        if "AI" not in dan and "AI" not in t["aigc"]:
            errs.append("thieu nhan AIGC")
        results.append((lang, clip, "OK" if not errs else "; ".join(errs), len(dan), 0))

print(f"{'lang/clip':<12} {'ket':<6} {'caption':>8} {'mota':>6}")
bad = 0
for lang, clip, st, c, d in results:
    print(f"{lang+'/'+clip:<12} {st:<6} {c:>8} {d:>6}")
    if st != "OK":
        bad += 1
print("LOI:", bad, "/", len(results))
