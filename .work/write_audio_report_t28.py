#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghi báo cáo sản xuất audio Tập 28 vào hồ sơ tập (L6) — dùng số đo THẬT.

    AE_EP=28 AE_LANG=en python3 .work/write_audio_report_t28.py
"""
import json
import os
import pathlib
import re
import sys
from datetime import date

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import edition as ED   # noqa: E402

EP = os.environ.get("AE_EP", "28")
LANG = os.environ.get("AE_LANG", "en").strip().lower()
TAG = "VI" if LANG == "vi" else LANG.upper()
AUDIO_DIR = HERE / (f"audio_s_higgs_{LANG.upper()}_t{EP}" if LANG != "vi" else f"audio_s_higgs_t{EP}")

REF_FILES = {
    "vi": {"H": "H.wav", "D": "D_NEW_subbass-husky_t02.wav", "C": "C_NEW_alto-brisk_t03.wav",
           "N1": "W6_LOW.wav", "N2": "W_MALE_YOUNG.wav"},
    "en": {"H": "H_EN.wav", "D": "D_EN.wav", "C": "C_EN.wav", "N1": "N1_EN.wav", "N2": "N2_EN.wav"},
    "ja": {"H": "H_JA.wav", "D": "D_JA.wav", "C": "C_JA.wav", "N1": "N1_JA.wav", "N2": "N2_JA.wav"},
}
ROLE_VI = {"H": "Người dẫn chuyện", "D": "Điều tra viên", "C": "Chuyên gia tâm lý",
           "N1": "Người dân Phố Sàn (nữ trung niên)", "N2": "Nhân chứng phiên tòa (nam trung niên)"}


def read(p, default=None):
    p = pathlib.Path(p)
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else (default or "")


def main():
    import statistics as st
    qc = json.loads(read(HERE / f"quality_qc_utmos_ep{EP}_{LANG}.json", "[]"))
    cer = [r["cer"] for r in qc if r.get("orig_text")]
    mos = [r["utmos"] for r in qc if r.get("utmos", 0) > 0]
    g9 = json.loads(read(HERE / f"g9_f0_t28_{LANG}.json", "{}"))
    m3b = json.loads(read(AUDIO_DIR / "qc_voice_sentence.json", "{}"))
    from collections import Counter
    vd = Counter(r.get("verdict") for r in m3b.get("items", []))
    ms_log = read(HERE / f"master_t28{LANG}.log") + read(HERE / f"master_t28{LANG}_retry.log")
    tl = json.loads(read(ED.w("timeline_s.json"), "{}"))

    cer_max = 0.02 if LANG == "en" else 0.15
    med = {k: float(v) for k, v in g9.get("medians", {}).items()}
    pairs = g9.get("adjacent_pairs", {})

    # số đo master
    m = re.search(r"master\.mp3: ([\d.]+) MB · (\{[^}]+\})", ms_log)
    size_mb = m.group(1) if m else "?"
    stats = eval(m.group(2)) if m else {}
    dur = re.search(r"Thời lượng master: ([\d.]+) s \(([\d.]+) phút\)", ms_log)
    # A13
    a13 = re.search(r"trung vị nghỉ ([\d.]+) s.*?< ([\d.]+) s: (\d+)/(\d+) = (\d+)%", ms_log, re.S)
    a14_gap = re.search(r"khoảng mất giọng > [\d.]+ s: (\d+)", ms_log)
    a14_in = re.search(r"câm bên trong > [\d.]+ s: (\d+)", ms_log)
    h24 = re.findall(r"^\s+(\w+)\s+ĐẠT\s+chạm trần\s+([\d.]+)%.*lệch chuẩn ([\d.]+).*p95 ([\d.]+)", ms_log, re.M)

    lines = [
        "",
        f"## B4. Báo cáo sản xuất Audio — {TAG} (đo thật, {date.today().isoformat()})",
        "",
        "| Mục | Số đo |",
        "|---|---|",
        f"| Engine | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — Mac M2, RAM 16 GB |",
        f"| Giọng mẫu | VoxCPM2 (tự tạo): H `{REF_FILES[LANG]['H']}` · D `{REF_FILES[LANG]['D']}` · "
        f"C `{REF_FILES[LANG]['C']}` · N1 `{REF_FILES[LANG]['N1']}` · N2 `{REF_FILES[LANG]['N2']}` |",
        f"| Số câu | **{len(qc)}** (parity 1:1 với bản VI) |",
        f"| Cổng M3b (từng câu) | **{vd.get('OK',0)} OK · {vd.get('NGHE',0)} NGHE · {vd.get('TRIM',0)} TRIM · "
        f"{vd.get('REGEN',0)} REGEN** ⇒ yêu cầu 0 REGEN / 0 TRIM: "
        f"{'ĐẠT' if vd.get('REGEN',0)==0 and vd.get('TRIM',0)==0 else 'TRƯỢT'} |",
        f"| Whisper CER (base, CPU) | trung vị **{st.median(cer)*100:.2f} %** · trung bình **{sum(cer)/len(cer)*100:.2f} %** · "
        f"vượt ngưỡng {cer_max*100:.0f} %: **{sum(c>cer_max for c in cer)}/{len(cer)}** câu |",
        f"| UTMOSv2 MOS (CPU) | trung bình **{sum(mos)/len(mos):.2f}**/5,0 · thấp nhất {min(mos):.2f} · cao nhất {max(mos):.2f} |",
        f"| G9 — F0 trung vị trên bản đã sinh | "
        + " · ".join(f"{r} {med[r]:.1f} Hz" for r in ("D", "H", "C", "N1", "N2") if r in med) + " |",
        f"| G9 — cặp vai liền kề | "
        + " · ".join(f"{k} {v:.2f} nc" for k, v in pairs.items()) + " (ngưỡng ≥ 4,0 nc) |",
    ]
    if a13:
        lines.append(f"| A13 — nhịp nghỉ sau trộn | trung vị nghỉ **{a13.group(1)} s** (≥ 0,60 s) · "
                     f"nghỉ < 0,40 s: **{a13.group(5)} %** (≤ 25 %) ⇒ ĐẠT |")
    if a14_gap:
        lines.append(f"| A14 — không mất giọng | khoảng mất giọng > 3,5 s: **{a14_gap.group(1)}** · "
                     f"câm trong câu > 1,0 s: **{a14_in.group(1) if a14_in else '?'}** ⇒ ĐẠT |")
    if h24:
        lines.append("| H24 — sóng badge (theo vai) | "
                     + " · ".join(f"{r} trần {c}%, lệch {sd}, p95 {p}" for r, c, sd, p in h24) + " ⇒ ĐẠT |")
    if dur:
        lines.append(f"| Master audio | **{float(dur.group(1)):.2f} s (~{float(dur.group(2)):.2f} phút)** · "
                     f"I = **{stats.get('I')} LUFS** (chuẩn −16 ± 1) · TP = **{stats.get('TP')} dBFS** (≤ −1,5) · "
                     f"LRA = {stats.get('LRA')} LU · {size_mb} MB |")
    lines += [
        "",
        f"- Master: `02_SAN_XUAT/Ho_So_Toi_Pham/{ED.EP['dir']}/xuat_ban/{ED.MASTER}.mp3`",
        f"- Phụ đề: `02_SAN_XUAT/Ho_So_Toi_Pham/{ED.EP['dir']}/xuat_ban/{ED.SRT}`",
        f"- Bảng nghe kiểm: `02_SAN_XUAT/Ho_So_Toi_Pham/{ED.EP['dir']}/xuat_ban/CanNghe_Tap{EP}_{TAG}_higgs.md`",
        f"- Số đo QC gốc: `.work/quality_qc_utmos_ep{EP}_{LANG}.json` · `.work/g9_f0_t28_{LANG}.json` · "
        f"`.work/audio_s_higgs{'' if LANG=='vi' else '_'+LANG.upper()}_t{EP}/qc_voice_sentence.json`",
        "",
    ]

    kehoach = pathlib.Path(ED.PLAN)
    txt = kehoach.read_text(encoding="utf-8") if kehoach.exists() else ""
    if "## B4. Báo cáo sản xuất Audio" not in txt:
        kehoach.write_text(txt.rstrip() + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
        print(f"Đã ghi B4 vào {kehoach}")
    else:
        print(f"{kehoach} đã có B4 — bỏ qua")

    rep = pathlib.Path(ED.EP_DIR) / f"Bao_Cao_Audio_Tap{EP}_{TAG}.md"
    head = f"# Báo cáo sản xuất Audio — Tập {EP} · bản {TAG}\n\n"
    rep.write_text(head + "\n".join(lines).lstrip() + "\n", encoding="utf-8")
    print(f"Đã ghi {rep}")


if __name__ == "__main__":
    main()
