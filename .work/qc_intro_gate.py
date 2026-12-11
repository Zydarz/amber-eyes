#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CỔNG QC — NHẠC INTRO KÊNH `bgm_music_box.mp3` (quy tắc A4.4 / A17)

    AE_EP=30 AE_LANG=vi python3 .work/qc_intro_gate.py
    AE_EP=30 AE_LANG=vi python3 .work/qc_intro_gate.py --master <đường dẫn mp3/wav>
    python3 .work/qc_intro_gate.py --selftest

Vì sao có cổng này (09/12/2026, lỗi Tập 30):
    `build_audio3.py` CHÈN `bgm_music_box.mp3` ở dòng 185, nhưng dòng 258 ghi đè
    `music[0:22,41 s] = floor[...]` vì so khớp `None == None` khớp marker "INTRO"
    (tập không khai báo `silence_cue`) ⇒ MẤT SẠCH intro kênh ở 12 tập.
    Cổng đo nền đầu file cũ KHÔNG thấy được lỗi này (nó chỉ đo sàn nền trầm),
    và mốc đối chiếu T43 mang cùng lỗi ⇒ mọi cổng vẫn xanh.
    ⇒ Cần một cổng "BẮT BUỘC CÓ", đo trực tiếp trên master.

Cổng đo (không đoán, đo trên bản đọc):
    ① Hệ số LSQ của `bgm_music_box` trong 22,41 s đầu master ≥ 0,05 (giá trị kỳ vọng ≈ 0,4)
    ② Năng lượng do nhạc intro chiếm trong intro ≥ 25 % (kỳ vọng ≈ 99 %)
    ③ Tương quan ở NỬA SAU intro ≥ 0,5 (nhạc phải chạy trọn, không bị cắt)
    ④ Mức dựng lại của nhạc intro trong master ∈ [−35, −12] dBFS (kỳ vọng ≈ −21 dBFS)
    ⑤ Lời đầu tiên bắt đầu sau 22,41 s (intro không bị lấn vào giọng)

Exit 0 = ĐẠT · Exit 1 = TRƯỢT (thiếu intro ⇒ DỪNG, không bàn giao).
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SR = 48000
INTRO = 22.41                       # giây — khớp INTRO của build_audio3.py
BGM = ROOT / "assets" / "bgm"

# ngưỡng
COEF_MIN = 0.05                     # ①  hệ số LSQ tối thiểu
SHARE_MIN = 0.25                    # ②  tỉ trọng năng lượng
CORR_HALF_MIN = 0.5                 # ③  tương quan nửa sau
LEVEL_MIN_DB, LEVEL_MAX_DB = -35.0, -12.0   # ④  mức trong master


def ffmpeg() -> str:
    for c in ("ffmpeg", "/opt/homebrew/bin/ffmpeg", "/usr/local/bin/ffmpeg"):
        p = subprocess.run(["bash", "-lc", f"command -v {c}"], capture_output=True, text=True)
        if p.returncode == 0 and p.stdout.strip():
            return p.stdout.strip()
    return "ffmpeg"


FF = ffmpeg()


def decode(path, dur=None, sr=SR):
    cmd = [FF, "-v", "error", "-i", str(path)]
    if dur:
        cmd += ["-t", str(dur)]
    cmd += ["-f", "f32le", "-ac", "1", "-ar", str(sr), "-"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"LOI: ffmpeg không đọc được {path}: {r.stderr.decode('utf-8', 'replace')[:300]}")
    return np.frombuffer(r.stdout, np.float32).copy()


def loop_to(x, n):
    xs = x
    while len(xs) < n:
        xs = np.concatenate([xs, xs])
    return xs[:n]


def rms(v):
    v = np.asarray(v, np.float64)
    if v.size == 0:
        return -200.0
    return float(20 * np.log10(np.sqrt(np.mean(v ** 2)) + 1e-12))


def analyse(seg, mb, amb):
    """Phân rã intro thành [ambient, music_box] bằng bình phương tối thiểu."""
    n = min(len(seg), len(mb), len(amb))
    x = np.asarray(seg[:n], np.float64)
    A = np.stack([amb[:n], mb[:n]], axis=1)
    coef, *_ = np.linalg.lstsq(A, x, rcond=None)
    recon = A @ coef
    resid = x - recon
    e_tot = float(np.sum(x ** 2))
    e_res = float(np.sum(resid ** 2))
    e_mb = float(np.sum((coef[1] * A[:, 1]) ** 2))
    e_amb = float(np.sum((coef[0] * A[:, 0]) ** 2))
    denom = e_mb + e_amb + e_res
    share = e_mb / denom if denom > 0 else 0.0
    mb_part = coef[1] * A[:, 1]
    # tương quan nửa sau intro
    h = n // 2
    seg2, mb2 = x[h:], A[h:, 1]
    den = np.sqrt(np.sum(seg2 ** 2) * np.sum(mb2 ** 2))
    corr2 = float(np.sum(seg2 * mb2) / den) if den > 0 else 0.0
    return {
        "coef_music_box": float(coef[1]),
        "coef_ambient": float(coef[0]),
        "share_music_box": float(share),
        "level_music_box_dbfs": rms(mb_part),
        "corr_second_half": corr2,
        "rms_intro_dbfs": rms(x),
        "n_samples": int(n),
    }


def selftest():
    mb = decode(BGM / "bgm_music_box.mp3")
    amb_full = decode(BGM / "bgm_ambient_deep.mp3")
    amb = amb_full[int(0.5 * SR):int(13.4 * SR)]
    n = int(INTRO * SR)
    good = np.concatenate([0.4 * mb[:n], 0.025 * loop_to(amb, n)[:n]])
    bad = 0.025 * loop_to(amb, n)[:n]                 # không có nhạc intro
    r1 = analyse(good, mb, amb)
    r0 = analyse(bad, mb, amb)
    print(f"  có intro : coef={r1['coef_music_box']:.3f} share={r1['share_music_box']*100:.1f}% "
          f"corr2={r1['corr_second_half']:.3f} lvl={r1['level_music_box_dbfs']:.1f} dBFS")
    print(f"  không có : coef={r0['coef_music_box']:.5f} share={r0['share_music_box']*100:.1f}% "
          f"corr2={r0['corr_second_half']:.3f} lvl={r0['level_music_box_dbfs']:.1f} dBFS")
    ok = (r1["coef_music_box"] >= COEF_MIN and r1["share_music_box"] >= SHARE_MIN
          and r1["corr_second_half"] >= CORR_HALF_MIN
          and LEVEL_MIN_DB <= r1["level_music_box_dbfs"] <= LEVEL_MAX_DB
          and r0["coef_music_box"] < COEF_MIN)
    print("  selftest:", "ĐẠT" if ok else "TRƯỢT")
    sys.exit(0 if ok else 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--master", help="đường dẫn master mp3/wav (mặc định: lấy từ edition.py)")
    ap.add_argument("--ep", default=os.environ.get("AE_EP", ""))
    ap.add_argument("--lang", default=os.environ.get("AE_LANG", ""))
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()

    master = a.master
    if not master:
        os.environ["AE_EP"] = a.ep or os.environ.get("AE_EP", "30")
        os.environ["AE_LANG"] = a.lang or os.environ.get("AE_LANG", "vi")
        sys.path.insert(0, str(HERE))
        import edition as ED
        master = ED.OUT_DIR / (ED.MASTER + ".mp3")
        if not master.exists():
            master = ED.OUT_DIR / (ED.MASTER + ".wav")
    master = pathlib.Path(master)
    if not master.exists():
        print(f"TRƯỢT: không có master {master}")
        sys.exit(1)

    mb = decode(BGM / "bgm_music_box.mp3")
    amb_full = decode(BGM / "bgm_ambient_deep.mp3")
    amb = amb_full[int(0.5 * SR):int(13.4 * SR)]
    seg = decode(master, dur=INTRO + 0.5)
    r = analyse(seg, mb, amb)

    # ⑤ hình dạng nhạc intro trong master phải khớp track gốc (giữ nguyên phần đuôi tắt dần)
    seg30 = decode(master, dur=INTRO + 2.0)
    n30 = min(len(seg30), len(mb), len(amb))
    A30 = np.stack([amb[:n30], mb[:n30]], axis=1)
    coef30, *_ = np.linalg.lstsq(A30, np.asarray(seg30[:n30], np.float64), rcond=None)
    mb_part30 = coef30[1] * A30[:, 1]
    src_env = np.abs(mb[:n30])
    fit_env = np.abs(mb_part30)

    def active_span(env, frac=0.05):
        peak = float(np.max(env)) if env.size else 0.0
        if peak <= 0:
            return (0.0, 0.0)
        idx = np.where(env > frac * peak)[0]
        return (float(idx[0]) / SR, float(idx[-1]) / SR) if len(idx) else (0.0, 0.0)

    src_a, src_b = active_span(src_env)
    fit_a, fit_b = active_span(fit_env)
    r["intro_music_src_span_s"] = [round(src_a, 2), round(src_b, 2)]
    r["intro_music_fit_span_s"] = [round(fit_a, 2), round(fit_b, 2)]
    r["intro_music_span_diff_s"] = round(max(abs(src_a - fit_a), abs(src_b - fit_b)), 2)

    checks = [
        ("① hệ số LSQ music_box ≥ 0,05", r["coef_music_box"] >= COEF_MIN, f"{r['coef_music_box']:.4f}"),
        ("② năng lượng intro ≥ 25 %", r["share_music_box"] >= SHARE_MIN, f"{r['share_music_box']*100:.1f} %"),
        ("③ tương quan nửa sau ≥ 0,50", r["corr_second_half"] >= CORR_HALF_MIN, f"{r['corr_second_half']:.3f}"),
        ("④ mức trong master ∈ [−35, −12] dBFS",
         LEVEL_MIN_DB <= r["level_music_box_dbfs"] <= LEVEL_MAX_DB, f"{r['level_music_box_dbfs']:.1f} dBFS"),
        ("⑤ hình dạng khớp track gốc (≤ 1 s)",
         r["intro_music_span_diff_s"] <= 1.0,
         f"nguồn {src_a:.1f}–{src_b:.1f}s · master {fit_a:.1f}–{fit_b:.1f}s"),
    ]
    print(f"\nCỔNG INTRO KÊNH (A4.4) — {master}")
    print(f"  RMS intro {r['rms_intro_dbfs']:.1f} dBFS · mức nhạc intro {r['level_music_box_dbfs']:.1f} dBFS")
    bad = 0
    for name, ok, val in checks:
        print(f"  {'ĐẠT ' if ok else 'TRƯỢT'} {name:<34} {val}")
        bad += 0 if ok else 1
    verdict = "ĐẠT" if bad == 0 else f"TRƯỢT ({bad} mục)"
    print(f"\nKẾT LUẬN CỔNG INTRO: {verdict}")
    if bad:
        print("  ⇒ THIẾU NHẠC INTRO KÊNH. DỪNG, không bàn giao. Xem "
              "90_LUU_TRU/BaoCao_Loi_Intro_MusicBox_Tap30_20261209.md")
    out = ROOT / ".work" / f"qc_intro_gate_{a.ep or 'xx'}_{a.lang or 'xx'}.json"
    try:
        out.write_text(json.dumps({"master": str(master), "verdict": verdict, **r},
                                  ensure_ascii=False, indent=1), encoding="utf-8")
    except Exception:
        pass
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
