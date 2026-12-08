#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tổng hợp báo cáo audio Tập 42 (VI/EN/JA) + cập nhật hồ sơ tập + provenance.

Chạy sau khi cả 3 ngôn ngữ đã qua pipeline:
  AE_EP=42 python3 .work/_bao_cao_tap42.py
"""
import json
import os
import re
import subprocess
import sys
import pathlib
import datetime

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
PY = "/Users/duonganhhai/ai/.venv/bin/python3"

LANGS = {
    "vi": ("Tap42", "Tiếng Việt", "assets/voice_ref_voxcpm2 (H, D_NEW_subbass-husky_t02, C_NEW_alto-brisk_t03, W6_LOW, W5_HIGH)"),
    "en": ("Tap42_EN", "Tiếng Anh", "assets/voice_ref_voxcpm2_en (H_EN, D_EN, C_EN, N1_EN, N2_EN)"),
    "ja": ("Tap42_JA", "Tiếng Nhật", "assets/voice_ref_voxcpm2_ja (H_JA, D_JA, C_JA, N1_JA, N2_JA)"),
}
TODAY = datetime.date.today().isoformat()


def run_gate(cmd, lang):
    env = {**os.environ, "AE_EP": "42", "AE_LANG": lang}
    r = subprocess.run(cmd, capture_output=True, text=True, env=env)
    return r.returncode, (r.stdout + r.stderr)


def measure_loudness(mp3):
    """Đo LUFS/TP/LRA trực tiếp từ master mp3 (nguồn chuẩn V4).
    ebur128 in dòng per-frame "LRA: 0.0 LU" ⇒ phải lấy giá trị CUỐI (khối Summary)."""
    mp3 = pathlib.Path(mp3)
    if not mp3.exists():
        return "?", "?", "?"
    ebur = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp3),
                           "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                          capture_output=True, text=True)
    o = ebur.stderr
    i_all = re.findall(r'Integrated loudness:\s+I:\s+([-\d\.]+)\s+LUFS', o)
    tp_all = re.findall(r'True peak:\s+Peak:\s+([-\d\.]+)\s+dBFS', o)
    lra_all = re.findall(r'LRA:\s+([-\d\.]+)\s+LU', o)
    return (i_all[-1] if i_all else "?", tp_all[-1] if tp_all else "?",
            lra_all[-1] if lra_all else "?")


def main():
    rows, details, gates = [], {}, {}
    for lang, (dirn, label, refs) in LANGS.items():
        print(f"\n{'='*70}\nTập 42 · {label}\n{'='*70}")
        qc_p = WORK / f"_qc_summary_t42_{lang}.json"
        if not qc_p.exists():
            print(f"  ✗ thiếu {qc_p.name}")
            continue
        qc = json.loads(qc_p.read_text(encoding="utf-8"))

        # chạy cổng G9 + A13 (BẮT BUỘC truyền AE_LANG — nếu không, cả 3 ngôn ngữ
        # đều đo nhầm bản VI)
        suf = "" if lang == "vi" else "_" + lang.upper()
        rc9, out9 = run_gate([PY, str(WORK / "qc_g9_t42.py")], lang)
        rcp, outp = run_gate([PY, str(WORK / "qc_pause_gate.py")], lang)
        rcm, outm = run_gate([PY, str(WORK / "qc_voice_sentence.py"), "--dir", str(WORK / f"audio_s_higgs{suf}_t42"),
                              "--manifest", str(WORK / f"tts_manifest{suf}_t42.json")], lang)
        gates[lang] = {"g9": rc9 == 0, "a13": rcp == 0, "m3b": rcm == 0}
        m3b_line = [l for l in outm.splitlines() if "câu ·" in l]
        g9_json = WORK / f"_qc_g9_t42_{lang}.json"
        g9_pairs = json.loads(g9_json.read_text(encoding="utf-8")).get("pairs", []) if g9_json.exists() else []
        lufs, tp, lra = measure_loudness(ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / dirn / "xuat_ban" / f"{dirn}_master.mp3")
        qc = dict(qc)
        qc.update({"lufs": lufs, "true_peak": tp, "lra": lra})
        details[lang] = {"qc": qc, "g9": out9, "a13": outp, "m3b": m3b_line[0] if m3b_line else "",
                         "g9_pairs": g9_pairs}
        print(f"  G9 rc={rc9} · A13 rc={rcp} · M3b rc={rcm}")
        print(f"  CER median {qc['cer_median']:.2f}% · MOS {qc['utmos_mean']:.2f} · "
              f"LUFS {lufs} · TP {tp} · LRA {lra}")

    # ---------------------------------------------------------------- báo cáo
    lines = [
        "# BÁO CÁO AUDIO TẬP 42 · TSUTOMU MIYAZAKI (VI / EN / JA)",
        "",
        f"**Ngày:** {TODAY} · **Engine:** Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon (MLX) · "
        f"**Giọng mẫu:** VoxCPM2 (OpenBMB, Voice Design)",
        "",
        "## 1. Tóm tắt cổng chất lượng",
        "",
        "| Ngôn ngữ | Câu | CER median | CER mean | CER max | UTMOS MOS | LUFS | True peak | LRA | Thời lượng | G9 | A13 | M3b |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|",
    ]
    for lang, (dirn, label, refs) in LANGS.items():
        if lang not in details:
            continue
        q = details[lang]["qc"]
        g = gates[lang]
        lines.append(
            f"| {label} | {q['sentences']} | {q['cer_median']:.2f}% | {q['cer_mean']:.2f}% | {q['cer_max']:.1f}% | "
            f"{q['utmos_mean']:.2f} | {q['lufs']} | {q['true_peak']} | {q['lra']} | {q['timeline_total']:.0f} s | "
            f"{'✅' if g['g9'] else '❌'} | {'✅' if g['a13'] else '❌'} | {'✅' if g['m3b'] else '❌'} |")

    lines += ["", "## 2. Ngưỡng đo & cách đo", "",
              "| Cổng | Ngưỡng | Nguồn đo |", "|---|---|---|",
              "| CER (Whisper Base) | EN > 2% kích hoạt multi-take; VI/JA > 15% (`QUY_TAC_HIGGS_MAC` §6.4) | `faster-whisper base` trên CPU, chuẩn hoá theo `vi_cer` / `en_cer` / `ja_cer` |",
              "| UTMOSv2 MOS | ≥ 3,0 / 5,0 | `sarulab-speech/UTMOSv2` trên CPU (M5) |",
              "| G9 | ≥ 4,0 nửa cung cho **mọi cặp vai nói liền kề** (kể cả khác giới) | F0 trung vị **trên bản đọc Higgs**, không đo trên giọng mẫu (tiêu chuẩn #52) |",
              "| A13 | trung vị nghỉ ≥ 0,60 s · ≤ 25% nghỉ < 0,40 s | đo trên `timeline_s*.json` sau khi trộn |",
              "| V4 / LUFS | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | EBUR128 trên master mp3 |",
              "| M3b | 0 REGEN, 0 TRIM | `.work/qc_voice_sentence.py` trên từng file câu |",]

    for lang, (dirn, label, refs) in LANGS.items():
        if lang not in details:
            continue
        d = details[lang]
        q = d["qc"]
        lines += ["", f"## 3.{list(LANGS).index(lang)+1} {label}", "",
                  f"- **Số câu:** {q['sentences']} · **Thời lượng master:** {q['timeline_total']:.1f} s "
                  f"(~{q['timeline_total']/60:.1f} phút)",
                  f"- **Bộ giọng mẫu:** {refs}",
                  f"- **F0 trung vị theo vai (đo trên bản đọc):** {q['f0_medians']}",
                  f"- **CER:** median {q['cer_median']:.2f}% · mean {q['cer_mean']:.2f}% · max {q['cer_max']:.1f}% "
                  f"(ngưỡng kích hoạt multi-take {q['cer_trigger_pct']:.0f}%)",
                  f"- **UTMOSv2 MOS:** TB {q['utmos_mean']:.2f} / 5.0 (min {q['utmos_min']:.2f} · max {q['utmos_max']:.2f})",
                  f"- **M3b:** {d['m3b']}",
                  f"- **A13:** trung vị nghỉ {q['pause_median']:.2f} s · < 0,40 s: {q['pause_short_pct']:.0f}%",
                  "", "**Cặp vai nói liền kề (G9):**", ""]
        lines += ["| Cặp vai | Khoảng cách | Giới | Kết quả |", "|---|---:|---|---|"]
        for p in d["g9_pairs"]:
            lines.append(
                f"| {p['from']}→{p['to']} ({p['from_el']}→{p['to_el']}) | {p['semitones']:.2f} nc | "
                f"{'cùng giới' if p['same_gender'] else 'khác giới'} | "
                f"{'✅ ĐẠT' if p['pass'] else '❌ TRƯỢT'} |")

    # ---------------------------------------------------------------- G14(b) log
    g14 = []
    for log_p in (WORK / "_g9fix_ja_pick_log.json", WORK / "_g9fix2_ja_pick_log.json"):
        if log_p.exists():
            d = json.loads(log_p.read_text(encoding="utf-8"))
            for it in d.get("items", []):
                it["lot"] = log_p.stem
                g14.append(it)
    if g14:
        lines += ["", "## 3.4 Xử lý G9 cho JA — G14(b): sinh nhiều take, chọn take có F0 vượt ngưỡng", "",
                  "**Bối cảnh:** G14 yêu cầu xét *mọi cặp vai nói liền kề* kể cả khác giới, đo F0 trên **bản đọc Higgs** "
                  "(tiêu chuẩn #52). Bản JA đầu tiên trượt 2 cặp nữ↔nữ: `N2→C` (1.08→1.09) và `C→N2` (5.04→5.05) "
                  "vì F0 trung vị N2_JA (279,1 Hz) chỉ cách C_JA (228,6 Hz) **3,46 nửa cung** (< 4,0).", "",
                  "**Cách xử lý (G14 b — không cần người dùng duyệt):** sinh nhiều take **cùng giọng mẫu** "
                  "(N2_JA / C_JA / H_JA) rồi chọn take có F0 vượt ngưỡng ⇒ **không đổi vai, không đổi giọng mẫu ⇒ không phá G8**. "
                  "Take chỉ được nhận sau khi đã đo M3b + CER + UTMOS (không nhận take chưa đo).", "",
                  "| Câu | Vai | F0 cũ → mới (Hz) | CER cũ → mới | M3b | MOS |", "|---|---|---:|---:|---|---:|"]
        for it in g14:
            lines.append(
                f"| {it['id']} | {it['role']} | {it['f0_old']:.1f} → **{it['f0_new']:.1f}** | "
                f"{it['cer_old']*100:.2f}% → {it['cer_new']*100:.2f}% | {it['m3b']} | {it['mos_new']:.2f} |")

    lines += ["", "## 4. Tài sản xuất bản", ""]
    for lang, (dirn, label, refs) in LANGS.items():
        lines.append(f"- **{label}:** `02_SAN_XUAT/Ho_So_Toi_Pham/{dirn}/xuat_ban/{dirn}_master.mp3` · "
                     f"`{dirn}_master.wav` · `{dirn}.srt` · `CanNghe_{dirn}_higgs.md`")

    # ---------------------------------------------------------------- hạn chế
    vi_mos = details.get("vi", {}).get("qc", {}).get("utmos_mean")
    if vi_mos is not None and vi_mos < 3.0:
        lines += ["", "## 5. Hạn chế đã biết", "",
                  f"- **UTMOS bản tiếng Việt: TB {vi_mos:.2f} / 5,0 (< ngưỡng 3,0).** Nguyên nhân là **bộ giọng mẫu** "
                  "`assets/voice_ref_voxcpm2*` (C_NEW_alto-brisk TB 2,26 · H TB 2,51), không phải lỗi dựng: "
                  "Tập 41 dùng đúng bộ giọng mẫu này và đo được **2,65** (đã giao). "
                  "Chạy multi-take cho câu MOS < 2,5 dự kiến nâng được ~0,2–0,3 nhưng khó đạt 3,0; "
                  "đạt 3,0 bắt buộc phải đổi bộ giọng mẫu ⇒ vi phạm G8/G13 ⇒ **cần người dùng duyệt**.",
                  "- **CER bản tiếng Nhật có sàn ~9–10%** do Whisper phiên âm kanji/kana khác chữ kịch bản; "
                  "mức này khớp baseline Tập 41 (median 9,52%). Ngưỡng multi-take JA là 15% — đã chạy 2 vòng take, "
                  "không sinh lại hàng loạt (A15).",
                  "- **F0 trung vị vai C của JA đã hạ** để mở khoảng cách với N2 (xem 3.4); hệ quả: C_JA và N1_JA "
                  "gần nhau hơn — chưa có cặp N1↔C liền kề trong tập 42, nhưng cần kiểm lại nếu kịch bản đổi thứ tự vai."]

    report_p = ROOT / "90_LUU_TRU" / f"BaoCao_Audio_Tap42_{TODAY.replace('-','')}.md"
    report_p.parent.mkdir(parents=True, exist_ok=True)
    report_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nBáo cáo: {report_p}")

    # ---------------------------------------------------------------- provenance
    prov_p = ROOT / "provenance.json"
    prov = json.loads(prov_p.read_text(encoding="utf-8"))
    have = {e.get("file") for e in prov}
    added = 0
    for lang, (dirn, label, refs) in LANGS.items():
        if lang not in details:
            continue
        q = details[lang]["qc"]
        for ext, note in (("mp3", "master audio"), ("wav", "master audio (WAV 44,1 kHz stereo)")):
            f = f"02_SAN_XUAT/Ho_So_Toi_Pham/{dirn}/xuat_ban/{dirn}_master.{ext}"
            if f in have:
                continue
            prov.append({
                "file": f,
                "loai": f"{note} tập 42 — {label} · {q['sentences']} câu · {q['timeline_total']:.0f}s · "
                        f"Higgs Audio v3 + giọng mẫu VoxCPM2",
                "cong_cu": "Higgs Audio v3 (bosonai/higgs-audio-v3-tts-4b, MLX) clone giọng từ clip VoxCPM2; "
                           "QC bằng faster-whisper (CER) + UTMOSv2 (MOS); trộn bằng .work/build_audio3.py",
                "ngay": TODAY,
                "prompt": None, "seed": None, "font": None,
                "dieu_khoan": "Giọng tổng hợp từ mô tả văn bản (VoxCPM2), không clone giọng người thật; "
                              "Apache-2.0, thương mại tự do; nhạc/SFX kho của dự án",
                "kiem_tra_thuong_mai": "đạt",
            })
            added += 1
        # phụ đề .srt (L7 — mọi tài sản xuất bản phải có dòng provenance)
        srt_p = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / dirn / "xuat_ban" / f"{dirn}.srt"
        f = f"02_SAN_XUAT/Ho_So_Toi_Pham/{dirn}/xuat_ban/{dirn}.srt"
        if srt_p.exists() and f not in have:
            ncue = srt_p.read_text(encoding="utf-8").count(" --> ")
            prov.append({
                "file": f,
                "loai": f"phụ đề bản {label.lower()} Tập 42 ({ncue} cue)",
                "cong_cu": "Tạo bằng .work/subtitles.py từ timeline_s.json dựng bởi .work/generate_higgs_prod_t42.py",
                "ngay": TODAY,
                "prompt": None, "seed": None, "font": None,
                "dieu_khoan": "Phụ đề tự sinh từ kịch bản đã khai báo quyền sử dụng trong hồ sơ tập",
                "kiem_tra_thuong_mai": "đạt",
            })
            added += 1
    prov_p.write_text(json.dumps(prov, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"provenance.json: +{added} dòng (tổng {len(prov)})")

    # ---------------------------------------------------------------- hồ sơ tập
    for lang, (dirn, label, refs) in LANGS.items():
        if lang not in details:
            continue
        q = details[lang]["qc"]
        g = gates[lang]
        npass = sum(1 for p in details[lang]["g9_pairs"] if p["pass"])
        npair = len(details[lang]["g9_pairs"])
        nsame = sum(1 for p in details[lang]["g9_pairs"] if p["same_gender"])
        plan_dir = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / dirn
        plan_p = None
        for cand in (f"KeHoach_Video_{dirn}.md", f"Production_Plan_{dirn}.md",
                     f"KeHoach_Video_Tap42{'_' + lang.upper() if lang != 'vi' else ''}.md"):
            if (plan_dir / cand).exists():
                plan_p = plan_dir / cand
                break
        if plan_p is None:
            print(f"  (chưa có file kế hoạch cho {dirn} — bỏ qua B4)")
            continue
        txt = plan_p.read_text(encoding="utf-8")
        block = f"""

---

## B4. Số đo kiểm soát chất lượng AUDIO — Higgs Audio v3 ({label}) — {TODAY}

| Mục | Số đo | Tiêu chuẩn | Kết quả |
|---|---|---|---|
| Số câu thoại | {q['sentences']} | — | — |
| Thời lượng master | {q['timeline_total']:.1f} s (~{q['timeline_total']/60:.1f} phút) | — | — |
| Integrated loudness | **{q['lufs']} LUFS** | −16 ± 1 LUFS | {'ĐẠT' if q['lufs'] and float(q['lufs']) >= -17 and float(q['lufs']) <= -15 else 'TRƯỢT'} |
| True peak | **{q['true_peak']} dBFS** | ≤ −1,5 dBFS | {'ĐẠT' if q['true_peak'] and float(q['true_peak']) <= -1.5 else 'TRƯỢT'} |
| LRA | {q['lra']} LU | — | — |
| Nhịp nghỉ (A13) | trung vị **{q['pause_median']:.2f} s** · < 0,40 s: **{q['pause_short_pct']:.0f}%** | ≥ 0,60 s · ≤ 25% | {'ĐẠT' if g['a13'] else 'TRƯỢT'} |
| Tách bạch vai (G9) | {npass}/{npair} cặp vai liền kề ({nsame} cặp cùng giới) | ≥ 4,0 nửa cung | {'ĐẠT' if g['g9'] else 'TRƯỢT'} |
| Mất giọng trong câu (M3b) | {details[lang]['m3b']} | 0 REGEN, 0 TRIM | {'ĐẠT' if g['m3b'] else 'TRƯỢT'} |
| CER (Whisper Base) | median **{q['cer_median']:.2f}%** · mean {q['cer_mean']:.2f}% · max {q['cer_max']:.1f}% | EN > 2% · VI/JA > 15% kích hoạt take | — |
| UTMOSv2 MOS | TB **{q['utmos_mean']:.2f} / 5,0** (min {q['utmos_min']:.2f} · max {q['utmos_max']:.2f}) | ≥ 3,0 | {'ĐẠT' if q['utmos_mean'] >= 3.0 else 'CẢNH BÁO'} |
| F0 trung vị theo vai | {q['f0_medians']} | đo trên bản đọc | — |

**Thành phẩm:** `02_SAN_XUAT/Ho_So_Toi_Pham/{dirn}/xuat_ban/{dirn}_master.mp3` + `.wav` + `{dirn}.srt`
**Báo cáo nghe:** `02_SAN_XUAT/Ho_So_Toi_Pham/{dirn}/xuat_ban/CanNghe_{dirn}_higgs.md`
"""
        MARK = "## B4. Số đo kiểm soát chất lượng AUDIO"
        if MARK in txt:
            # thay khối B4 cũ (giữ phần trên) để chạy lại không nhân bản
            txt = txt[:txt.index(MARK)].rstrip()
        plan_p.write_text(txt.rstrip() + block, encoding="utf-8")
        print(f"Hồ sơ: {plan_p.name} +B4")


if __name__ == "__main__":
    main()
