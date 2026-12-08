#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tổng hợp báo cáo audio Tập 43 (VI/EN/JA) + cập nhật hồ sơ tập + provenance.

Chạy sau khi cả 3 ngôn ngữ đã qua pipeline:
  AE_EP=43 python3 .work/_bao_cao_tap43.py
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
    "vi": ("Tap43", "Tiếng Việt", "assets/voice_ref_voxcpm2 (H, D_NEW_subbass-husky_t02, C_NEW_alto-brisk_t03, W6_LOW, W5_HIGH)"),
    "en": ("Tap43_EN", "Tiếng Anh", "assets/voice_ref_voxcpm2_en (H_EN, D_EN, C_EN, N1_EN, N2_EN)"),
    "ja": ("Tap43_JA", "Tiếng Nhật", "assets/voice_ref_voxcpm2_ja (H_JA, D_JA, C_JA, N1_JA, N2_JA)"),
}
TODAY = datetime.date.today().isoformat()


def run_gate(cmd, lang):
    env = {**os.environ, "AE_EP": "43", "AE_LANG": lang}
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
        print(f"\n{'='*70}\nTập 43 · {label}\n{'='*70}")
        qc_p = WORK / f"_qc_summary_t43_{lang}.json"
        if not qc_p.exists():
            print(f"  ✗ thiếu {qc_p.name}")
            continue
        qc = json.loads(qc_p.read_text(encoding="utf-8"))

        # chạy cổng G9 + A13 (BẮT BUỘC truyền AE_LANG — nếu không, cả 3 ngôn ngữ
        # đều đo nhầm bản VI)
        suf = "" if lang == "vi" else "_" + lang.upper()
        rc9, out9 = run_gate([PY, str(WORK / "qc_g9_t43.py")], lang)
        rcp, outp = run_gate([PY, str(WORK / "qc_pause_gate.py")], lang)
        rcm, outm = run_gate([PY, str(WORK / "qc_voice_sentence.py"), "--dir", str(WORK / f"audio_s_higgs{suf}_t43"),
                              "--manifest", str(WORK / f"tts_manifest{suf}_t43.json")], lang)
        gates[lang] = {"g9": rc9 == 0, "a13": rcp == 0, "m3b": rcm == 0}
        m3b_line = [l for l in outm.splitlines() if "câu ·" in l]
        g9_json = WORK / f"_qc_g9_t43_{lang}.json"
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
        "# BÁO CÁO AUDIO TẬP 43 · SUZANE VON RICHTHOFEN (VI / EN / JA)",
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
    for log_p in sorted(WORK.glob("_g9fix*_pick_log.json")):
        if log_p.exists():
            d = json.loads(log_p.read_text(encoding="utf-8"))
            for it in d.get("items", []):
                it["lot"] = log_p.stem
                g14.append(it)
    if g14:
        lines += ["", "## 3.4 Xử lý G9 — G14(b): sinh nhiều take, chọn take có F0 vượt ngưỡng", "",
                  "**Bối cảnh:** G14 yêu cầu xét *mọi cặp vai nói liền kề* kể cả khác giới, đo F0 trên **bản đọc Higgs** "
                  "(tiêu chuẩn #52).", "",
                  "**Cách xử lý (G14 b — không cần người dùng duyệt):** sinh nhiều take **cùng giọng mẫu** "
                  "(N2_JA / C_JA / H_JA) rồi chọn take có F0 vượt ngưỡng ⇒ **không đổi vai, không đổi giọng mẫu ⇒ không phá G8**. "
                  "Take chỉ được nhận sau khi đã đo M3b + CER + UTMOS (không nhận take chưa đo).", "",
                  "| Câu | Vai | F0 cũ → mới (Hz) | CER cũ → mới | M3b | MOS |", "|---|---|---:|---:|---|---:|"]
        for it in g14:
            lines.append(
                f"| {it['id']} | {it['role']} | {it['f0_old']:.1f} → **{it['f0_new']:.1f}** | "
                f"{it['cer_old']*100:.2f}% → {it['cer_new']*100:.2f}% | {it['m3b']} | {it['mos_new']:.2f} |")

    # ---------------------------------------------------------------- M3d/M3e/M3f/M3h
    lines += ["", "## 3.5 Kiểm soát lỗi đầu-câu & đọc thừa từ (M3d · M3e · M3f · M3h)", "",
              "**Vì sao cần riêng một mục:** Higgs Audio v3 đôi khi **cắt mất âm đầu của từ đầu tiên**; "
              "Whisper **tự điền chỉnh** từ bị cắt theo ngữ cảnh ⇒ **CER = 0 %**, **M3b = OK** ⇒ không phép đo "
              "văn bản nào bắt được ⇒ phải NGHE THẬT phần đầu câu.",
              "",
              "**M3h — lớp lỗi mới phát hiện 08/12/2026:** khi lỗi cắt rơi đúng **ranh giới từ** "
              "(\"The moment…\" → \"moment…\") thì âm đầu nghe vẫn **trọn vẹn** (đầu của một từ) ⇒ câu hỏi "
              "\"âm đầu có bị cắt giữa từ không?\" trả lời **OK** ⇒ lọt vào master. Phép đo bắt được là "
              "**hỏi thẳng từ đầu tiên của kịch bản có mặt ở đầu audio không** (`HAS_WORD`), kèm **căn chỉnh "
              "vị trí** chép nguyên văn với kịch bản (offset > 0 ⇒ đầu bị cắt).", "",
              "| Ngôn ngữ | Câu quét | Nghi vấn đọc thừa ở đuôi (M3d/M3f) | Đầu câu bị cắt — phát hiện (v2) | Take sinh lại (v9) | Take nhận (v9) | Còn lại → v10 |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for lang, (dirn, label, refs) in LANGS.items():
        n_scan = n_extra = n_cut = n_regen = n_left = n_acc = 0
        fp = WORK / f"_t43_fullscan_{lang}.jsonl"
        if fp.exists():
            rows = [json.loads(x) for x in fp.read_text(encoding="utf-8").splitlines() if x.strip()]
            n_scan = len(rows)
            # phân loại LẠI bằng classifier v2 (bản v1 quá hẹp ⇒ bỏ sót nhiều)
            try:
                sys.path.insert(0, str(WORK))
                from _t43_headcheck import classify_full
                n_cut = sum(1 for r in rows if classify_full(r.get("desc", ""), lang) in ("CUT", "EXTRA_PREFIX"))
            except Exception as e:
                print(f"  (không phân loại lại được {lang}: {e})")
                n_cut = sum(1 for r in rows if r.get("verdict") in ("CUT", "EXTRA_PREFIX"))
        ep = WORK / f"_t43_extra_tail_{lang}.json"
        if ep.exists():
            n_extra = len(json.loads(ep.read_text(encoding="utf-8")))
        bp = WORK / f"_t43_head_bad_{lang}.txt"
        if bp.exists():
            n_regen = len([x for x in bp.read_text(encoding="utf-8").splitlines() if x.strip()])
        ap = WORK / f"_t43_accept_{lang}_var9.txt"
        if ap.exists():
            n_acc = len([x for x in ap.read_text(encoding="utf-8").splitlines() if x.strip()])
        rp = WORK / f"_t43_var10_{lang}.txt"
        if rp.exists():
            n_left = len([x for x in rp.read_text(encoding="utf-8").splitlines() if x.strip()])
        lines.append(f"| {label} | {n_scan} | {n_extra} | {n_cut} | {n_regen} | {n_acc} | {n_left} |")
    lines += ["",
              "**Nghi vấn đọc thừa ở đuôi:** đã xác minh bằng nghe thật là **lỗi ASR**, không phải lỗi thành phẩm "
              "(JA 0 · VI 1 (\"bốn\"→\"dreamturd\") · EN 1 (ASR thêm \" in tia\")) ⇒ **0 lỗi đọc thừa thật**.\n",
              "**Phương pháp (đã hiệu chuẩn):** nghe **toàn câu** và bắt model *chép nguyên văn* ⇒ phần đầu bị "
              "cắt lộ rõ (model phải nói ra đoạn vần: \"…しんが\", \"…ưới\", \"…uing\"); câu bị bộ lọc an toàn "
              "chặn thì dùng **crop 2,5 s đầu**; phép đo **tất định** bằng Whisper chạy local trên crop "
              "(`.work/_t43_whisper_head.py`) là chuẩn quyết định.",
              "",
              "**Tiêu chí nhận take mới (M3g + M3h):** *2 lần nghe độc lập, cả 2 lần đều* "
              "**(a) âm đầu không bị cắt giữa từ (ONSET = OK)** *và* **(b) từ đầu tiên của kịch bản có mặt "
              "ở đầu audio (HAS_WORD = YES)**. Take không đạt đủ 2 điều kiện ⇒ **giữ bản gốc**, không thay thế.",
              "",
              "**Bài học đã ghi vào `00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md` (M3g):** phán đoán \"đầu câu có bị "
              "cắt không\" bằng model đa phương thức **không đáng tin** — cùng một file, cùng prompt, hai lần "
              "cho kết quả ngược nhau. Không được kết luận lỗi đầu-câu chỉ từ lời model. "
              "(M3h): vì vậy phải hỏi **hiện trạng cụ thể** (từ đầu tiên có mặt không) chứ không hỏi "
              "\"có bị cắt không\" — và **hai phép đo độc lập phải cùng kết luận**.", ""]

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
                  "Tập 42 dùng đúng bộ giọng mẫu này và đo được **2,61** (đã giao). "
                  "Chạy multi-take cho câu MOS < 2,5 dự kiến nâng được ~0,2–0,3 nhưng khó đạt 3,0; "
                  "đạt 3,0 bắt buộc phải đổi bộ giọng mẫu ⇒ vi phạm G8/G13 ⇒ **cần người dùng duyệt**.",
                  "- **CER bản tiếng Nhật có sàn ~9–10%** do Whisper phiên âm kanji/kana khác chữ kịch bản; "
                  "mức này khớp baseline Tập 42 (median 9,84%). Ngưỡng multi-take JA là 15% — đã chạy 2 vòng take, "
                  "không sinh lại hàng loạt (A15).",
                  "- **CER bản tiếng Việt là CẬN TRÊN** (A15): Whisper Base cắt mất âm tiết đầu ở file ngắn; "
                  "ngưỡng multi-take VI là 15% — chỉ sinh lại câu có vấn đề thật, không sinh lại hàng loạt.",
                  "- **N2 của Tập 43 là Daniel Cravinhos (giọng nam trong hướng dẫn kịch bản) nhưng dùng chung clip "
                  "N2 (`W5_HIGH` VI / `N2_*` EN-JA) với Tập 41/42** để giữ nhất quán diện mạo kênh. "
                  "Đổi giọng mẫu cần người dùng duyệt (L4 + G8/G13) ⇒ giữ nguyên, ghi rõ hạn chế này."]

    report_p = ROOT / "90_LUU_TRU" / f"BaoCao_Audio_Tap43_{TODAY.replace('-','')}.md"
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
                "loai": f"{note} tập 43 — {label} · {q['sentences']} câu · {q['timeline_total']:.0f}s · "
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
                "loai": f"phụ đề bản {label.lower()} Tập 43 ({ncue} cue)",
                "cong_cu": "Tạo bằng .work/subtitles.py từ timeline_s.json dựng bởi .work/generate_higgs_prod_t43.py",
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
                     f"KeHoach_Video_Tap43{'_' + lang.upper() if lang != 'vi' else ''}.md"):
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
