#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh báo cáo markdown cho master audio TikTok Tập 12 (số đo lấy từ JSON)."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TK = ROOT / "02_SAN_XUAT/TIKTOK"
rep = json.loads((TK / "BaoCao_MasterAudio_Tap12_Multilingual.json").read_text(encoding="utf-8"))
qc = {f"{r['lang']}_TK{r['tk']}": r for r in rep["_master_qc"]["results"].values()}

L = []
L.append("# BÁO CÁO MASTER AUDIO TIKTOK — TẬP 12 (VI / EN / JA)\n")
L.append("*Ngày: 04/12/2026 · Người thực hiện: AI (theo `KE_HOACH_TIKTOK.md`, `QUY_TAC_HIGGS_MAC.md`, `AGENTS.md`)*")
L.append("*Nguồn câu: `02_SAN_XUAT/TIKTOK/Tap12{,_EN,_JA}/SPEC_AUDIO_CLIP_TAP12.json` — 6 clip × 49 câu/ngôn ngữ*\n")

L.append("## 1. Tóm tắt\n")
L.append("| Hạng mục | Kết quả |")
L.append("|---|---|")
L.append("| File xuất | **18 master** (6 clip × 3 ngôn ngữ), mỗi clip có `.wav` 48 kHz stereo + `.mp3` 256 kbps |")
L.append("| Voice stem (H31) | **18 file** `TK{1-6}_voice_stem.mp3` (192 kbps) — để đo timeline/ASR sau này |")
L.append("| Cổng master (LUFS · TP · dài · câm) | **18/18 ĐẠT** |")
L.append("| CER thân bài (Whisper large-v3, chuẩn hoá Q3a) | VI **1,96 %** · EN **0,55 %** · JA **1,38 %** — cả 3 < 2 % |")
L.append("| G9 trong từng clip | **6/6 ĐẠT mỗi ngôn ngữ** (cặp gần nhất D–H: 4,68 / 5,60 / 6,59 nửa cung) |")
L.append("| Multi-take | **21 câu VI** sinh lại, giữ bản CER thấp nhất (bản cũ ở `_truoc_multitake/`) |")
L.append("| Nghe duyệt bằng tai người | **CHƯA** — chờ người dùng |\n")

L.append("## 2. Quy trình đã chạy\n")
L.append("| Bước | Việc | Công cụ |")
L.append("|---|---|---|")
L.append("| 1 | Đọc luật + kế hoạch Clip Tập 12 (6 TK) + spec 3 ngôn ngữ | — |")
L.append("| 2 | Sinh giọng Higgs Audio v3 (MLX) `bosonai/higgs-audio-v3-tts-4b`, pre-encode 1 lần/vai (M1), cắt đuôi câm (M3) | `.work/generate_higgs_prod_tk12_all.py` |")
L.append("| 3 | Cổng từng file câu (M3b): câm giữa ≤ 1,0 s, tỉ lệ có lời ≥ 70 % | `.work/qc_tk12_sentences.py` |")
L.append("| 4 | Sinh lại 3 câu trượt M3b (variant 1) | `.work/regen_tk12.py` |")
L.append("| 5 | Trộn BGM (ducking theo đường bao giọng) + nền môi trường tổng hợp; lưu voice stem; loudnorm 2 lượt | `.work/build_tiktok_master_audio_tk12.py` |")
L.append("| 6 | Cổng master 4 tiêu chí trên WAV **và** MP3 | `.work/qc_master_audio_tk12.py` |")
L.append("| 7 | Đo CER 3 vế + F0 + G9 theo clip | `.work/qc_tk12_cer3.py`, `.work/_tk12_update_manifest_cer.py` |\n")

L.append("## 3. Số đo master (đo trên file thành phẩm)\n")
L.append("| Ngôn ngữ | Clip | Thời lượng | LUFS (I) | True peak WAV | True peak MP3 | Câm > 0,3 s | Kết quả |")
L.append("|---|---|---:|---:|---:|---:|---:|---|")
for lang in ("vi", "en", "ja"):
    for row in rep[lang]:
        q = qc[f"{lang.upper()}_TK{row['clip'][2:]}"]
        L.append(f"| {lang.upper()} | {row['clip']} | {row['duration_s']:.2f} s | {row['lufs']:+.2f} | "
                 f"{q['true_peak_wav']:+.2f} dBFS | {q['true_peak_mp3']:+.2f} dBFS | {q['silence_count']} | "
                 f"{'ĐẠT' if q['pass'] else 'TRƯỢT'} |")
L.append("")

L.append("## 4. Giọng đọc — CER, F0, G9\n")
L.append("ASR dùng để đo: **Whisper large-v3** (int8, CPU). Đã thử `small`/`medium`: `small` cho 15,04 % trên 10 câu tệ nhất VI, `medium` 7,27 %, `large-v3` 5,1–7,5 % ⇒ phần lớn \"lỗi đọc\" của bản `small` là lỗi NHẬN DẠNG.\n")
L.append("| Ngôn ngữ | Số câu | CER thân bài | CER toàn bộ | Max | Câu thân bài > 2 % | Multi-take |")
L.append("|---|---:|---:|---:|---:|---:|---:|")
for lang in ("vi", "en", "ja"):
    v = rep["_voice_qc"][lang]
    L.append(f"| {lang.upper()} | {v['total_lines']} | **{v['avg_cer_body']*100:.2f} %** | {v['avg_cer_all']*100:.2f} % | "
             f"{v['max_cer']*100:.1f} % | {v['n_cer_over_2pct_body']}/43 | {v['n_multitake']} |")
L.append("")
L.append("**F0 trung vị (Hz):** " + " · ".join(
    f"{lang.upper()} " + ", ".join(f"{k} {val}" for k, val in rep["_voice_qc"][lang]["f0_medians_hz"].items())
    for lang in ("vi", "en", "ja")))
L.append("")
L.append("**G9 từng clip** — cặp vai gần nhau nhất mỗi ngôn ngữ:")
for lang in ("vi", "en", "ja"):
    mins = []
    for cid, v in rep["_voice_qc"][lang]["g9_per_clip"].items():
        pairs = [p for p in v["pairs_semitones"] if p[2] > 0]
        mn = min(pairs, key=lambda p: p[2]) if pairs else None
        mins.append(f"{cid} {mn[0]}–{mn[1]} {mn[2]:.2f}")
    L.append(f"- {lang.upper()}: " + " · ".join(mins))
L.append("")
L.append("**Cách đọc số CER (trung thực):** câu CTA cố định \"Amber Eyes…\" tách khỏi thân bài vì hai lý do đã kiểm: "
         "① JA — ASR ghi tên Latin thành katakana (アンバーアイズ) nên mọi câu CTA đều 23,1 % dù phần tiếng Nhật khớp 100 %; "
         "② VI — ASR rơi chữ đầu \"Tập\" (câu còn lại khớp). "
         "VI đã chạy **multi-take 21 câu** (chọn theo CER large-v3, bản cũ lưu `_truoc_multitake/`): "
         "CER thân bài 2,88 % → **1,96 %**. Cả 3 ngôn ngữ đều **< 2 % ở phần thân bài**. "
         "Số toàn bộ (gồm CTA) vẫn ghi trong bảng để đối chiếu, không giấu.\n")

L.append("## 5. Điều chỉnh trong lượt này (đã ghi vào spec)\n")
for a in rep["_adjustments"]:
    L.append(f"- {a}")
L.append("")

L.append("## 6. Việc người dùng phải làm\n")
L.append("1. **Nghe duyệt 3 bản đầu** (VI TK1, EN TK4, JA TK5) để chốt chất lượng giọng trước khi đăng.")
L.append("2. Quyết định có chạy **vòng multi-take** cho các câu VI/JA CER cao (≥ 10 %) hay chấp nhận mức hiện tại — "
         "multi-take cần ~30–60 phút và vẫn khó xuống dưới 2 %.")
L.append("3. Xác nhận **BGM** dùng đúng 4 track MiniMax (`bgm_cello_sad`, `bgm_ambient_deep`, `bgm_piano_minimal`, "
         "`bgm_violin_heart`) và điều khoản thương mại MiniMax trước khi bật kiếm tiền (provenance ghi “chưa kiểm”).")
L.append("4. **SFX** trong kế hoạch clip (`amb_wind_cold`, `fx_crowd_applause`, `fx_stinger`…) **chưa có trong master "
         "audio** — theo quy trình cũ, SFX được thêm ở bước dựng video, không trộn vào master.")
L.append("")

out = TK / "Tap12" / "BAO_CAO_MASTER_AUDIO_TAP12_20261204.md"
out.write_text("\n".join(L), encoding="utf-8")
print(out)
