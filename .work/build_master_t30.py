#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trộn master Tập 30 + 3 cổng QC bắt buộc (A13 · A14 · H24).

    AE_EP=30 AE_LANG=vi python3 .work/build_master_t30.py

Thứ tự (đúng quy trình):
 1. `qc_pause_gate.py --pre`  — file diễn xuất + `_pause_after` TRƯỚC khi trộn (A13)
 2. `build_audio3.py`         — trộn: voice + nhạc + SFX, loudnorm 2 lượt −16 LUFS / TP −1,5 dBFS,
                                xuất master wav+mp3, timeline, stems 5 vai
 3. `subtitles.py`            — SRT theo timeline đo thật
 4. `qc_pause_gate.py`        — nhịp nghỉ sau trộn: trung vị ≥ 0,60 s, ≤ 25 % nghỉ < 0,40 s (A13)
 5. `qc_voice_gap.py`         — không mất giọng (A14)
 6. `qc_wave_gate.py`         — sóng badge phải lên xuống (H24)
 7. Đo EBU R128 master + viết báo cáo CanNghe.

Exit 1 nếu bất kỳ cổng nào TRƯỢT.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
WORK = HERE
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"
sys.path.insert(0, str(HERE))
import edition as ED   # noqa: E402

EP = os.environ.get("AE_EP", "30")
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
FFMPEG = "/opt/homebrew/bin/ffmpeg"


def run(cmd, label, env=None, check=False):
    print(f"\n=== {label} ===", flush=True)
    r = subprocess.run([str(c) for c in cmd], cwd=str(ROOT), env=env,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + (r.stderr or "")
    for line in out.splitlines()[-40:]:
        print("   " + line)
    if check and r.returncode != 0:
        print(f"!! {label} TRƯỢT (mã {r.returncode})")
    return r.returncode


def ebur128(path):
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", str(path),
                        "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    txt = r.stderr
    out = {}
    for key, pat in (("I", r"Integrated loudness:\s*I:\s*(-?[\d.]+) LUFS"),
                     ("LRA", r"Loudness range:\s*LRA:\s*(-?[\d.]+) LU"),
                     ("TP", r"True peak:\s*Peak:\s*(-?[\d.]+) dBFS")):
        m = re.findall(pat, txt)
        if m:
            out[key] = float(m[-1])
    return out


def main():
    env = dict(os.environ, AE_EP=EP, AE_LANG=LANG, AE_AUDIO_DIR="audio_s_higgs")
    print("=" * 78)
    print(f"TRỘN MASTER TẬP {EP} · {LANG.upper()} · nguồn audio: {ED.w('audio_s_higgs')}")
    print("=" * 78)

    gates = {}

    # 0. kiểm tra nguồn audio trước khi trộn: build_audio3.py ưu tiên thư mục
    #    .work/<AE_AUDIO_DIR> nếu nó tồn tại — thư mục tồn dư từ Tập 01 đã làm hỏng
    #    bước trộn của Tập 27 và Tập 30 (25/11/2026).
    src = WORK / os.environ.get("AE_AUDIO_DIR", "audio_s_higgs")
    if src.exists() and not list(src.glob("*.wav")):
        raise SystemExit(f"!! {src} tồn tại nhưng KHÔNG có file .wav ⇒ thư mục tồn dư, "
                         f"đổi tên nó (ví dụ sang .work/_cu/) rồi chạy lại.")
    n_src = len(list(src.glob("*.wav"))) if src.exists() else 0
    print(f"Nguồn audio: {src if src.exists() else ED.w('audio_s_higgs')} · {n_src} file câu", flush=True)

    # 1. A13 trước khi trộn
    gates["A13-pre"] = run([VENV_PY, HERE / "qc_pause_gate.py", "--pre"], "A13 (trước trộn)", env)

    # 2. trộn
    rc = run([VENV_PY, HERE / "build_audio3.py"], "build_audio3.py (trộn master)", env)
    gates["build"] = rc
    if rc != 0:
        print("\n!! build_audio3.py thất bại — DỪNG.")
        sys.exit(1)

    # 3. phụ đề theo timeline thật
    run([VENV_PY, HERE / "subtitles.py"], "subtitles.py (SRT)", env)

    # 4-6. các cổng QC sau trộn
    gates["A13"] = run([VENV_PY, HERE / "qc_pause_gate.py"], "A13 (sau trộn)", env)
    gates["A14"] = run([VENV_PY, HERE / "qc_voice_gap.py"], "A14 (không mất giọng)", env)
    gates["H24"] = run([VENV_PY, HERE / "qc_wave_gate.py"], "H24 (sóng badge)", env)
    # 6b. A4.4/A17 — nhạc intro kênh BẮT BUỘC có (thêm 09/12/2026)
    gates["A4.4"] = run([VENV_PY, HERE / "qc_intro_gate.py"], "A4.4 (nhạc intro kênh)", env)

    # 7. đo master
    mp3 = ED.OUT_DIR / (ED.MASTER + ".mp3")
    wav = ED.OUT_DIR / (ED.MASTER + ".wav")
    src_wav = ED.w("audio_master.wav")
    if src_wav.exists() and not wav.exists():
        shutil.copy2(src_wav, wav)
        print(f"  Sao chép master WAV: {wav}")
    stats = {}
    for p in (mp3, wav):
        if p.exists():
            stats[p.suffix] = ebur128(p)
            print(f"\n{p.name}: {p.stat().st_size/1048576:.2f} MB · {stats[p.suffix]}")
    dur = None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(mp3)], capture_output=True, text=True)
    if r.stdout.strip():
        dur = float(r.stdout.strip())
        print(f"Thời lượng master: {dur:.2f} s ({dur/60:.2f} phút)")

    tl_p = ED.w("timeline_s.json")
    tl = json.loads(tl_p.read_text(encoding="utf-8")) if tl_p.exists() else {}
    n_cue = len(tl.get("items", []))

    # báo cáo CanNghe
    qc_q = HERE / f"quality_qc_utmos_ep{EP}_{LANG}.json"
    rows = json.loads(qc_q.read_text(encoding="utf-8")) if qc_q.exists() else []
    by_id = {r.get("id"): r for r in rows}
    time_map = {it["id"]: it["start"] for it in tl.get("items", [])}
    lines = [
        f"# Bảng nghe kiểm — Tập {EP} ({LANG.upper()}) — Higgs Audio v3",
        "",
        f"Master: `02_SAN_XUAT/Ho_So_Toi_Pham/{ED.EP['dir']}/xuat_ban/{ED.MASTER}.mp3`"
        + (f" · {dur:.1f} s" if dur else "") + f" · {n_cue} cue",
        "",
        "## Cổng đo tự động",
        "",
        "| Cổng | Kết quả |",
        "|---|---|",
    ]
    names = {"A13-pre": "A13 (file diễn xuất, trước trộn)", "A13": "A13 (nhịp nghỉ, sau trộn)",
             "A14": "A14 (không mất giọng)", "H24": "H24 (sóng badge)",
             "A4.4": "A4.4 (nhạc intro kênh bgm_music_box)"}
    for k, v in gates.items():
        if k == "build":
            continue
        lines.append(f"| {names.get(k, k)} | {'ĐẠT' if v == 0 else 'TRƯỢT'} |")
    if stats.get(".mp3"):
        s = stats[".mp3"]
        lines.append(f"| Loudness (EBU R128) | I = {s.get('I')} LUFS · TP = {s.get('TP')} dBFS · LRA = {s.get('LRA')} LU |")
    lines += ["", "## Câu cần nghe kiểm (CER > 2 % hoặc MOS < 3,0)", "",
              "| Thời gian | Câu | Vai | CER | MOS | Lời đọc gốc | Whisper nghe được | Ghi chú |",
              "|---|---|---|---:|---:|---|---|---|"]
    n_flag = 0
    for sid in sorted(time_map, key=lambda x: time_map[x]):
        r = by_id.get(sid)
        if not r:
            continue
        cer, mos = r.get("cer", 0.0), r.get("utmos", 0.0)
        if cer > 0.02 or mos < 3.0:
            n_flag += 1
            m, s = divmod(time_map[sid], 60)
            lines.append(f"| {int(m)}:{s:05.2f} | {sid} | {r.get('role','')} | {cer*100:.1f}% | {mos:.2f} | "
                         f"{r.get('orig_text','').replace('|', '/')} | {r.get('asr_text','').replace('|', '/')} | Nghe trong master |")
    if not n_flag:
        lines.append("| — | — | — | — | — | — | — | Không có câu nào vượt ngưỡng |")
    out = ED.OUT_DIR / f"CanNghe_Tap{EP}_{LANG.upper()}_higgs.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nBáo cáo nghe kiểm: {out}")

    bad = [k for k, v in gates.items() if v != 0]
    print("\n" + "=" * 78)
    print("KẾT LUẬN: " + ("ĐẠT toàn bộ cổng." if not bad else f"TRƯỢT: {', '.join(bad)}"))
    print("=" * 78)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
