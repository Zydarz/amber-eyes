# -*- coding: utf-8 -*-
"""Generator MoTa_Dai_TK1..6 cho Tap09, Tap10, Tap11 (VI/EN/JA) — format chuan Tap08 (24 dong).
Nguon du lieu: .work/_tk_v3_t09.py, .work/_tk_v3_t10.py, .work/_tk_v3_t11.py
Hook: dong dau tien trong SPEC_AUDIO_CLIP_TAPxx.json cua tung thu muc ngon ngu.
Backup ban cu (18 dong) vao .work/_cu/mota_dai_v3_pre_20261218/ truoc khi ghi de.
"""
import json
import importlib.util
import shutil
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parent
ROOT = WORK.parent
TT = ROOT / "02_SAN_XUAT" / "TIKTOK"
BACKUP_ROOT = WORK / "_cu" / "mota_dai_v3_pre_20261218"

BANNED_VI = [
    "máu", "thi thể", "sát hại", "đòn", "trói", "bầm", "đập", "đầu độc",
    "diệt cỏ", "bỏ đói", "móc áo", "hiếp", "cắt đầu", "vâng hãm", "hiếp dâm",
    "lột da", "ngắt tay", "bóp cổ", "trần trụi",
]

CLIPS = ["TK1", "TK2", "TK3", "TK4", "TK5", "TK6"]

META = {
    "VI": "Hồ sơ có thật, dữ liệu có nguồn.",
    "EN": "An authentic case file, with sourced data.",
    "JA": "実在の事件記録。データにも出所がある。",
}

NOTES = {
    "VI": [
        "Nội dung do AI tạo hình và giọng, dùng để phân tích tâm lý — không phải phóng sự.",
        "Nội dung không phù hợp cho trẻ em. Nếu bạn hoặc người bạn quen đang khó khăn, gọi 111 (ẩn danh, miễn phí).",
        "Mang tính giáo dục, phân tích tâm lý tội phạm; không thay thế tư vấn y tế, tâm lý hay pháp lý.",
        "Kênh không kết tội, không bôi nhọ ai; các nhận định là khung lý thuyết và kịch bản có điều kiện, không phải chẩn đoán lâm sàng.",
        "Hồ sơ có thật — dữ liệu đối chiếu hồ sơ điều tra và phán quyết tư pháp {country}.",
    ],
    "EN": [
        "Visuals and voice are AI-generated for psychological analysis — not a news report.",
        "Not suitable for children. If you or someone you know is struggling, call 111 (anonymous, free).",
        "Educational criminal-psychology analysis; not a substitute for medical, psychological, or legal advice.",
        "The channel does not convict or defame anyone; assessments are theoretical frameworks and conditional scenarios, not clinical diagnoses.",
        "A true case file — data cross-referenced with investigative records and judicial rulings of {country}.",
    ],
    "JA": [
        "画像と音声はAIによる生成で、心理分析を目的としたものであり、報道ではありません。",
        "児童には適していません。自分や身近な人が苦しい状況にある場合は、お住まいの地域の相談窓口（匿名・無料）へご連絡ください。",
        "犯罪心理学の教育的な解説であり、医療・心理・法律の専門的な助言に代わるものではありません。",
        "本チャンネルはいかなる個人の罪も断定・中傷せず、見解はすべて理論的な枠組みと条件付きのシナリオであり、臨床診断ではありません。",
        "実在の事件記録 — データは捜査記録および{country}の司法判断と照合しています。",
    ],
}

EPISODES = [
    {
        "code": "09",
        "data_file": "_tk_v3_t09.py",
        "dirs": {"VI": "Tap09", "EN": "Tap09_EN", "JA": "Tap09_JA"},
        "spec": "SPEC_AUDIO_CLIP_TAP09.json",
        "minutes": 28,
        "link": "https://www.youtube.com/watch?v=zWtbPNWhq7c",
        "titles": {"VI": "Nghệ Thuật Xóa Bỏ Bản Ngã", "EN": "The Art of Ego Erasure", "JA": "自我消滅の技術"},
        "country": {"VI": "Hoa Kỳ", "EN": "the United States", "JA": "アメリカ合衆国"},
        "tags": {
            "VI": ["#AmberEyes", "#TamLyToiPham", "#HosoCoThat", "#CharlesManson", "#HelterSkelter"],
            "EN": ["#AmberEyes", "#CriminalPsychology", "#HosoCoThat", "#CharlesManson", "#HelterSkelter"],
            "JA": ["#AmberEyes", "#犯罪心理学", "#HosoCoThat", "#チャールズマンソン", "#ヘルタースケルター"],
        },
    },
    {
        "code": "10",
        "data_file": "_tk_v3_t10.py",
        "dirs": {"VI": "Tap10", "EN": "Tap10_EN", "JA": "Tap10_JA"},
        "spec": "SPEC_AUDIO_CLIP_TAP10.json",
        "minutes": 34,
        "link": "https://www.youtube.com/watch?v=A6lUIOBYHpE",
        "titles": {"VI": "Chiếc Hộp Gỗ Dưới Gầm Giường", "EN": "The Wooden Box Under the Bed", "JA": "ベッドの下の木箱"},
        "country": {"VI": "Hoa Kỳ", "EN": "the United States", "JA": "アメリカ合衆国"},
        "tags": {
            "VI": ["#AmberEyes", "#TamLyToiPham", "#HosoCoThat", "#ColleenStan", "#CameronHooker"],
            "EN": ["#AmberEyes", "#CriminalPsychology", "#HosoCoThat", "#ColleenStan", "#CameronHooker"],
            "JA": ["#AmberEyes", "#犯罪心理学", "#HosoCoThat", "#コーリンスタン", "#キャメロンフッカー"],
        },
    },
    {
        "code": "11",
        "data_file": "_tk_v3_t11.py",
        "dirs": {"VI": "Tap11", "EN": "Tap11_EN", "JA": "Tap11_JA"},
        "spec": "SPEC_AUDIO_CLIP_TAP11.json",
        "minutes": 39,
        "link": "https://www.youtube.com/watch?v=fHjz9ecOq7E",
        "titles": {"VI": "Cặp Đôi Ken & Barbie", "EN": "The Ken & Barbie Killers", "JA": "ケン＆バービー連続殺人事件"},
        "country": {"VI": "Canada", "EN": "Canada", "JA": "カナダ"},
        "tags": {
            "VI": ["#AmberEyes", "#TamLyToiPham", "#HosoCoThat", "#PaulBernardo", "#KarlaHomolka"],
            "EN": ["#AmberEyes", "#CriminalPsychology", "#HosoCoThat", "#PaulBernardo", "#KarlaHomolka"],
            "JA": ["#AmberEyes", "#犯罪心理学", "#HosoCoThat", "#ポールベルナルド", "#カーラホモルカ"],
        },
    },
]


def load_data(filename):
    path = WORK / filename
    spec = importlib.util.spec_from_file_location(path.stem, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.DATA


def load_hooks(spec_path):
    with open(spec_path, encoding="utf-8") as f:
        j = json.load(f)
    clips = j.get("clips", j)
    hooks = {}
    for k in CLIPS:
        c = clips[k]
        lines = c["lines"]
        first = lines[0]
        if isinstance(first, dict):
            text = first.get("text") or first.get("text_vi") or first.get("vi") or ""
        else:
            text = str(first)
        hooks[k] = text.strip()
    return hooks


def build_title(lang, code, title, marker):
    if lang == "VI":
        return f"Tập {code} · {title} — Chỉ dấu {marker}."
    if lang == "EN":
        return f"Ep. {code} · {title} — Psychological Marker {marker}."
    return f"第{code}話 · {title} — 心理指標 {marker}。"


def build_cta(lang, code, minutes, link):
    if lang == "VI":
        return f"📺 Xem trọn vẹn Tập {code} ({minutes} phút) trên YouTube — link trong {link}"
    if lang == "EN":
        return f"📺 Watch the full Episode {code} ({minutes} minutes) on YouTube — link: {link}"
    return f"📺 YouTubeで第{code}話（{minutes}分）の完全版を公開中 — リンク：{link}"


def build_lines(ep, lang, clip, entry, hook):
    marker, intro, facts, marker_line, question = entry
    if not isinstance(facts, (list, tuple)) or len(facts) != 4:
        raise ValueError(f"{lang} {clip}: facts must have 4 items")
    if lang == "JA":
        marker = marker.replace("（", "（")  # keep full-width parens as typed
    code = ep["code"]
    title = ep["titles"][lang]
    lines = [
        hook + " 👁️",
        "",
        build_title(lang, code, title, marker),
        META[lang],
        "",
        intro.strip(),
        "",
    ]
    lines += ["• " + f.strip() for f in facts]
    lines.append("• " + marker_line.strip())
    lines.append("")
    country = ep["country"][lang]
    lines += ["• " + n.format(country=country) for n in NOTES[lang]]
    lines.append("")
    q = question.strip()
    if q.endswith("👇"):
        q = q[:-1].rstrip()
    lines.append(q + " 👇")
    lines.append("")
    lines.append(build_cta(lang, code, ep["minutes"], ep["link"]))
    lines.append("")
    tags = ep["tags"][lang] + [f"#TK{clip[2:]}", "#TrueCrimeVN"]
    lines.append(" ".join(tags))
    return lines


def validate(ep, lang, clip, lines, marker):
    errs = []
    code = ep["code"]
    if len(lines) != 24:
        errs.append(f"line count {len(lines)} != 24")
    if not lines[0].endswith("👁️"):
        errs.append("hook missing eye")
    marker_prefix = {"VI": "Chỉ dấu #", "EN": "Marker #", "JA": "心理指標 #"}[lang]
    if marker_prefix not in lines[2]:
        errs.append("line 3 missing marker")
    if lines[2] != build_title(lang, ep["code"], ep["titles"][lang], marker):
        errs.append("line 3 mismatch")
    if lines[3] != META[lang]:
        errs.append("line 4 meta mismatch")
    if lines[5] == "" or lines[6] != "":
        errs.append("intro spacing wrong")
    if lines[7] == "" or lines[10] == "" or lines[11] == "":
        errs.append("facts spacing wrong")
    if not lines[11].startswith("• " + {"VI": "Chỉ dấu #", "EN": "Marker #", "JA": "心理指標 #"}[lang]):
        errs.append("marker line prefix wrong")
    if lines[12] != "":
        errs.append("blank 13 wrong")
    if any(not lines[i].startswith("• ") for i in range(13, 18)):
        errs.append("notes bullets wrong")
    if lines[18] != "" or lines[20] != "" or lines[22] != "":
        errs.append("spacing near bottom wrong")
    if not lines[19].endswith("👇"):
        errs.append("question missing down")
    if ep["link"] not in lines[21]:
        errs.append("CTA missing link")
    tags = lines[23].split(" ")
    if len(tags) != 7:
        errs.append(f"hashtag count {len(tags)} != 7")
    if not lines[23].startswith("#AmberEyes"):
        errs.append("hashtags not starting #AmberEyes")
    if f"#TK{clip[2:]}" not in tags or "#TrueCrimeVN" not in tags or "#HosoCoThat" not in tags:
        errs.append("hashtags missing required tag")
    for i, ln in enumerate(lines, 1):
        if ln != ln.rstrip():
            errs.append(f"trailing whitespace line {i}")
        if "..." in ln:
            errs.append(f"ellipsis line {i}")
    full = "\n".join(lines)
    if len(full) > 4000:
        errs.append(f"length {len(full)} > 4000")
    if lang == "VI":
        low = full.lower()
        for w in BANNED_VI:
            if w in low:
                errs.append(f"banned word: {w}")
        for i in range(7, 11):
            if '"' in lines[i]:
                errs.append(f"quote in fact line {i+1}")
    return errs, len(full)


def main():
    report = []
    # Phase 1: build everything and validate before any write.
    planned = []
    marker_nums = {}
    for ep in EPISODES:
        data = load_data(ep["data_file"])
        for lang in ["VI", "EN", "JA"]:
            spec_path = TT / ep["dirs"][lang] / ep["spec"]
            hooks = load_hooks(spec_path)
            for clip in CLIPS:
                entry = data[lang][clip]
                marker = entry[0]
                mnum = marker.split(":")[0].strip()
                marker_nums.setdefault((ep["code"], clip), mnum)
                if marker_nums[(ep["code"], clip)] != mnum:
                    raise ValueError(f"marker number mismatch {ep['code']} {clip} {lang}: {mnum}")
                lines = build_lines(ep, lang, clip, entry, hooks[clip])
                errs, clen = validate(ep, lang, clip, lines, marker)
                if errs:
                    for e in errs:
                        print(f"FAIL {ep['dirs'][lang]} {clip}: {e}")
                    sys.exit(1)
                out = TT / ep["dirs"][lang] / f"MoTa_Dai_{clip}.txt"
                planned.append((out, lines, ep["dirs"][lang]))
                report.append((ep["dirs"][lang], clip, clen))
    print(f"Validated {len(planned)} files; max chars = {max(x[2] for x in report)}")

    # Phase 2: backup current files once, then write.
    for out, lines, dname in planned:
        if out.exists():
            dst = BACKUP_ROOT / dname / out.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.exists():
                shutil.copy2(str(out), str(dst))
    for out, lines, dname in planned:
        with open(out, "w", encoding="utf-8", newline="\r\n") as f:
            f.write("\n".join(lines) + "\n")
    print(f"Wrote {len(planned)} files.")
    # Per-episode char summary
    for ep in EPISODES:
        for lang in ["VI", "EN", "JA"]:
            xs = [c for d, _, c in report if d == ep["dirs"][lang]]
            print(f"{ep['dirs'][lang]}: chars {min(xs)}..{max(xs)}")


if __name__ == "__main__":
    main()
