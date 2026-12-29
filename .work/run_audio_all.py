#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chạy audio 1 tập cho nhiều ngôn ngữ, LẦN LƯỢT (M7), mỗi ngôn ngữ xong thì chạy 4 cổng master.

    nohup caffeinate -i python3 .work/run_audio_all.py --ep 53 > .work/logs/run_t53_all.log 2>&1 &
    python3 .work/run_audio_all.py --ep 53 --langs ja

Chạy lại = chạy tiếp. Một ngôn ngữ trượt không chặn ngôn ngữ sau. Exit 0 chỉ khi mọi ngôn ngữ ĐẠT cả câu lẫn master."""
import argparse, os, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
GATES = ("qc_pause_gate", "qc_voice_gap", "qc_wave_gate", "qc_intro_gate")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ep", required=True)
    ap.add_argument("--langs", default="vi,en,ja")
    a = ap.parse_args()
    ep = "%02d" % int(a.ep) if a.ep.isdigit() else a.ep.upper()
    langs = a.langs.split(",")
    if set(langs) - {"vi", "en", "ja"}:
        ap.error("--langs chỉ nhận vi, en, ja")
    say = lambda m: print(f"[{time.strftime('%d/%m %H:%M:%S')}] {m}", flush=True)
    # log ổ cứng/swap suốt lượt chạy (xem lại: python3 .work/giam_sat_o_cung.py --tom-tat)
    subprocess.Popen([sys.executable, str(HERE / "giam_sat_o_cung.py"), "--theo-pid", str(os.getpid())],
                     cwd=HERE.parent, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    res = {}
    for lang in langs:
        suf = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
        env = {**os.environ, "AE_EP": ep, "AE_LANG": lang, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"}
        say(f"=== BẮT ĐẦU {lang}")
        t0 = time.time()
        rc = subprocess.run([sys.executable, str(HERE / "run_audio_qc.py"), "--ep", ep, "--lang", lang, "--notify"],
                            cwd=HERE.parent, env=env, stdout=subprocess.DEVNULL).returncode
        m = HERE.parent / f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{ep}{suf}/xuat_ban/Tap{ep}{suf}_master.mp3"
        bad = []
        if rc == 2 or not m.exists():
            bad = ["chưa có master"] if not m.exists() else ["không kiểm master vì lỗi vận hành"]
        else:
            for g in GATES:
                r = subprocess.run([sys.executable, str(HERE / f"{g}.py")], cwd=HERE.parent, env=env,
                                   capture_output=True, text=True, encoding="utf-8", errors="replace")
                if r.returncode:
                    bad.append(g)
                    say(f"{g} TRƯỢT:\n{(r.stdout + r.stderr)[-1500:]}")
        res[lang] = rc == 0 and not bad
        say(f"=== XONG {lang}: câu {['ĐẠT', 'CẦN NGƯỜI QUYẾT', 'LỖI VẬN HÀNH'][min(rc, 2)]} · "
            f"master {'ĐẠT 4 cổng' if not bad else ', '.join(bad)} · {(time.time() - t0) / 60:.0f} phút")
    say("KẾT QUẢ: " + " · ".join(f"{k} {'ĐẠT' if v else 'CHƯA ĐẠT'}" for k, v in res.items()))
    return 0 if all(res.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
