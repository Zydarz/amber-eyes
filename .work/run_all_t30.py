#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chuỗi sản xuất audio Tập 30 (3 ngôn ngữ) — Higgs Audio v3 trên Mac Apple Silicon.

    nohup python3 .work/run_all_t30.py --langs vi en ja > .work/run_all_t30.log 2>&1 &

Mỗi ngôn ngữ chạy đúng chuỗi quy trình (QUY_TAC_HIGGS_MAC.md §7):

  1. SINH  : supervisor_t30.py --lang X            (M1 pre-encode · M3 cắt đuôi câm ·
             M4 cấm thẻ emotion · seed tiền định · giám sát kẹt 15 phút)
  2. QC    : qc_t30.py  → M3b (qc_voice_sentence --fix --asr) + Whisper CER + UTMOSv2 MOS
             + đo F0 G9.  Còn câu REGEN ⇒ sinh lại variant 1, 2… (tối đa 3 vòng).
  3. MASTER: build_master_t30.py → A13 (nhịp nghỉ) · A14 (không mất giọng) ·
             H24 (sóng badge) · loudnorm −16 LUFS / TP −1,5 dBFS.

LƯU Ý M2: pha sinh TTS và pha QC chạy ở TIẾN TRÌNH RIÊNG (xong pha sinh mới nạp
Whisper + UTMOS) — tránh tranh tài nguyên trên 16 GB Unified Memory.

Giám sát: log `.work/prod_t30<lang>.log` (sinh) · `.work/qc_t30<lang>.log` (QC) ·
`.work/master_t30<lang>.log` (trộn). L11/M6: supervisor dừng tiến trình nếu
15 phút không sinh câu mới.
"""
import argparse
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VENV_PY = "/Users/duonganhhai/ai/.venv/bin/python"
MAX_REGEN_ROUNDS = 3


def run(cmd, env=None):
    env = env or {}
    print(f"[{time.strftime('%H:%M:%S')}] $ {' '.join(str(c) for c in cmd)}", flush=True)
    return subprocess.run([str(c) for c in cmd], cwd=str(ROOT), env=env).returncode


def audio_dir(lang, ep):
    return HERE / (f"audio_s_higgs_{lang.upper()}_t{ep}" if lang != "vi" else f"audio_s_higgs_t{ep}")


def produce(lang, ep):
    env = {"AE_EP": ep, "AE_LANG": lang, "PATH": "/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin",
           "HOME": str(pathlib.Path.home())}
    regen_p = audio_dir(lang, ep) / "regen_ids.txt"

    # ---- 1. SINH (variant 0) ----
    rc = run([VENV_PY, HERE / "supervisor_t30.py", "--lang", lang, "--ep", ep], env)
    if rc != 0:
        print(f"!! SINH {lang.upper()} thất bại (mã {rc}) — bỏ qua ngôn ngữ này.", flush=True)
        return rc

    # ---- 2. QC + vòng sinh lại (M3b) ----
    for rnd in range(1, MAX_REGEN_ROUNDS + 1):
        rc = run([VENV_PY, HERE / "qc_t30.py"], env)
        ids = []
        if regen_p.exists():
            ids = [l.strip() for l in regen_p.read_text(encoding="utf-8").splitlines() if l.strip()]
        if not ids:
            print(f"[{time.strftime('%H:%M:%S')}] QC {lang.upper()} vòng {rnd}: 0 REGEN/TRIM ⇒ ĐẠT.", flush=True)
            break
        print(f"[{time.strftime('%H:%M:%S')}] QC {lang.upper()} vòng {rnd}: còn {len(ids)} câu REGEN "
              f"⇒ sinh lại variant {rnd}.", flush=True)
        run([VENV_PY, HERE / "supervisor_t30.py", "--lang", lang, "--ep", ep,
             "--regen", str(regen_p), "--variant", str(rnd)], env)
    else:
        print(f"!! {lang.upper()}: vẫn còn câu REGEN sau {MAX_REGEN_ROUNDS} vòng — xem log QC.", flush=True)

    # ---- 3. MASTER + cổng QC ----
    rc = run([VENV_PY, HERE / "build_master_t30.py"], env)
    print(f"[{time.strftime('%H:%M:%S')}] master {lang.upper()}: mã {rc}", flush=True)
    return rc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", nargs="+", default=["vi", "en", "ja"], choices=["vi", "en", "ja"])
    ap.add_argument("--ep", default="30")
    args = ap.parse_args()

    print(f"=== CHUỖI SẢN XUẤT TẬP {args.ep} · {' '.join(args.langs).upper()} ===", flush=True)
    rc_all = {}
    for lang in args.langs:
        print(f"\n{'='*78}\n=== NGÔN NGỮ {lang.upper()}\n{'='*78}", flush=True)
        rc_all[lang] = produce(lang, args.ep)

    print(f"\n{'='*78}\n=== TỔNG KẾT TẬP {args.ep} ===\n{'='*78}", flush=True)
    for lang, rc in rc_all.items():
        print(f"  {lang.upper():3s}: {'ĐẠT' if rc == 0 else 'TRƯỢT (mã ' + str(rc) + ')'}")
    sys.exit(0 if all(rc == 0 for rc in rc_all.values()) else 1)


if __name__ == "__main__":
    main()
