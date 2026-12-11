#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sửa lỗi tách JSON của kịch bản JA Tập 31 — 4 chỉ dẫn sân khấu bị nuốt vào lời thoại.

VÌ SAO:
Markdown JA (`01_KICH_BAN/Ho_So_Toi_Pham/Tap31/kichban_tap31_27112026_JA.md`) ghi 4 dòng
`**[Pause 1.5s – …]**` nằm GIỮA các khối thoại — là CHỈ DẪN, không phải lời đọc.
Bản VI/EN biểu diễn đúng 4 mốc đó bằng element `[NGHI]` (1.03 · 2.04 · 3.04 · 5.03,
thời lượng 1,5 · 1,2 · 1,5 · 1,5 s). Khi tách JSON, 4 dòng này bị đưa vào mảng
`sentences` của element trước ⇒ Higgs đọc thành tiếng rác / hố câm:

  1.02#14  dur 3,20 s · 81 % khung có tiếng  → tiếng rác
  2.03#8   dur 18,36 s · 4 % khung có tiếng   → hố câm 18 s
  3.02#16  dur 5,16 s · 75 % khung có tiếng  → tiếng rác
  5.02#7   dur 5,72 s · 63 % khung có tiếng  → tiếng rác

Cách sửa: BỎ 4 câu chỉ dẫn khỏi JSON (mảng `sentences`), **không** thêm element
NGHI mới — số thứ tự element JA đã kín (1.04 / 2.05 / 4.04 là mốc SFX, 1.06 / 4.07
đã gán N1/N2 trong `edition.EPISODES["31"]["n_element"]`) nên chèn element sẽ phải
đánh số lại và làm hỏng các tham chiếu đó.
Khoảng lặng tự nhiên giữa 2 element = PAUSE_AFTER(câu cuối element) 0,80 s +
GAP_SPEAKER 0,70 s (hoặc GAP_SENT 0,35 s nếu cùng vai) = **1,15–1,50 s** ⇒ khớp đúng
thời lượng 1,2–1,5 s mà chỉ dẫn yêu cầu.

KHÔNG đổi nội dung lời thoại: 279 câu còn lại giữ nguyên mã câu, nguyên văn, nguyên vai.

    AE_EP=31 AE_LANG=ja /Users/duonganhhai/ai/.venv/bin/python3 .work/_fix_ja_stage_dirs_t31.py
"""
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
WORK = HERE
BAK = WORK / "_cu" / "t31_20261210"

STAGE_DIRS = {
    "1.02#14": "1.5",
    "2.03#8": "1.2",
    "3.02#16": "1.5",
    "5.02#7": "1.5",
}


def main():
    p = WORK / "script_tap31_JA.json"
    BAK.mkdir(parents=True, exist_ok=True)
    bak = BAK / (p.name + ".bak_20261210")
    if not bak.exists():
        shutil.copy2(p, bak)
        print(f"sao lưu: {bak.relative_to(ROOT)}")

    sc = json.loads(p.read_text(encoding="utf-8"))
    n0 = sum(len(e.get("sentences", [])) for e in sc if e["kind"] == "LOI")
    removed = []
    for e in sc:
        if e["kind"] != "LOI":
            continue
        keep = []
        for s in e["sentences"]:
            if s["id"] in STAGE_DIRS and s["text"].strip().startswith("["):
                removed.append((s["id"], s["text"]))
            else:
                keep.append(s)
        e["sentences"] = keep
    n1 = sum(len(e.get("sentences", [])) for e in sc if e["kind"] == "LOI")

    if len(removed) != len(STAGE_DIRS):
        print(f"!! chỉ bỏ được {len(removed)}/{len(STAGE_DIRS)} chỉ dẫn — DỪNG")
        for r in removed:
            print("   ", r)
        sys.exit(1)

    # script_tap31_JA.json là LIST ⇒ ghi chú sửa đổi vào file bên cạnh
    (WORK / "_fix_ja_stage_dirs_t31_20261210.md").write_text(
        "# Tập 31 (JA) — sửa lỗi tách JSON: bỏ 4 chỉ dẫn sân khấu\n\n"
        "Ngày: 10/12/2026\n\n"
        "Markdown `01_KICH_BAN/Ho_So_Toi_Pham/Tap31/kichban_tap31_27112026_JA.md` ghi 4 dòng\n"
        "`**[Pause …]**` nằm GIỮA các khối thoại — là CHỈ DẪN, không phải lời đọc.\n"
        "Bản VI/EN biểu diễn đúng 4 mốc đó bằng element `[NGHI]` (1.03 · 2.04 · 3.04 · 5.03,\n"
        "thời lượng 1,5 · 1,2 · 1,5 · 1,5 s). Khi tách JSON, 4 dòng bị đưa vào mảng\n"
        "`sentences` ⇒ Higgs đọc thành tiếng rác / hố câm:\n\n"
        "| Câu | Thời lượng | Khung có tiếng | M3b |\n|---|---:|---:|---|\n"
        "| 1.02#14 | 3,20 s | 81 % | OK (nhưng là tiếng rác) |\n"
        "| 2.03#8 | 18,36 s | 4 % | REGEN — câm giữa 11,9 s |\n"
        "| 3.02#16 | 5,16 s | 75 % | REGEN — có lời 68 % |\n"
        "| 5.02#7 | 5,72 s | 63 % | REGEN — có lời 57 % |\n\n"
        "Hệ quả: master JA có 3 đoạn tiếng rác + 1 hố câm 18 s ⇒ cổng A14 (qc_voice_gap) TRƯỢT.\n\n"
        "**Cách sửa**: bỏ 4 câu chỉ dẫn khỏi mảng `sentences`. KHÔNG chèn element NGHI mới\n"
        "vì số thứ tự element JA đã kín (1.04 / 2.05 / 4.04 là mốc SFX; 1.06 / 4.07 đã gán\n"
        "N1/N2 trong `edition.EPISODES[\"31\"][\"n_element\"]`) — chèn element sẽ phải đánh số\n"
        "lại và làm hỏng các tham chiếu đó. Khoảng lặng tự nhiên giữa 2 element =\n"
        "PAUSE_AFTER 0,80 s + GAP_SPEAKER 0,70 s (hoặc GAP_SENT 0,35 s nếu cùng vai)\n"
        "= **1,15–1,50 s** ⇒ khớp thời lượng 1,2–1,5 s mà chỉ dẫn yêu cầu.\n\n"
        "**279 câu thoại thật giữ nguyên mã câu, nguyên văn, nguyên vai.**\n\n"
        "Bản gốc: `.work/_cu/t31_20261210/script_tap31_JA.json.bak_20261210`\n",
        encoding="utf-8")

    p.write_text(json.dumps(sc, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"script_tap31_JA.json: {n0} → {n1} câu thoại (bỏ {len(removed)} chỉ dẫn)")
    for sid, txt in removed:
        print(f"   − {sid}: {txt}")

    # dọn 4 WAV cũ + manifest audio
    ad = WORK / "audio_s_higgs_JA_t31"
    man_p = ad / "higgs_manifest.json"
    if man_p.exists():
        man = json.loads(man_p.read_text(encoding="utf-8"))
        for sid in STAGE_DIRS:
            ma, k = sid.split("#")
            a, b = ma.split(".")
            wav = ad / f"s{a}_{b}_{int(k):02d}.wav"
            if wav.exists():
                wav.unlink()
                print(f"   − xoá WAV cũ {wav.name}")
            man.pop(sid, None)
        man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"higgs_manifest.json: còn {len(man)} câu")


if __name__ == "__main__":
    main()
