#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Giám sát audio Tập 53 (L11): ghi snapshot 5 phút/lần, cảnh báo khi status đứng >35 phút.
Chỉ đọc + ghi log — không dừng/không sửa tiến trình đang chạy (T16)."""
import json, os, subprocess, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = HERE / "logs/monitor_t53.log"
ALL_LOG = HERE / "logs/run_t53_all.log"
TAGS = ["t53", "EN_t53", "JA_t53"]

def alive(pid):
    try:
        os.kill(pid, 0); return True
    except OSError:
        return False

def say(m):
    line = f"[{time.strftime('%d/%m %H:%M:%S')}] {m}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def pid_of(cmd_pat):
    out = subprocess.run(["pgrep", "-f", cmd_pat], capture_output=True, text=True).stdout
    pids = [int(x) for x in out.split() if x.isdigit()]
    return pids[0] if pids else None

def snapshot():
    parts = []
    for tag in TAGS:
        p = HERE / f"logs/run_audio_qc_{tag}.status.json"
        if not p.exists():
            parts.append(f"{tag}: chưa có status"); continue
        try:
            st = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:
            parts.append(f"{tag}: đọc status lỗi {e}"); continue
        parts.append(f"{tag}: step={st.get('step')} elapsed={st.get('elapsed_min')}ph "
                     f"updated={st.get('updated')} last={str(st.get('last_line'))[:70]!r}")
    for lang, d in [("vi", "audio_s_higgs_t53"), ("en", "audio_s_higgs_EN_t53"), ("ja", "audio_s_higgs_JA_t53")]:
        dd = HERE / d
        n = len(list(dd.glob("*.wav"))) if dd.exists() else 0
        parts.append(f"{lang} câu wav chính: {n}/242")
    return " | ".join(parts)

def main():
    LOG.parent.mkdir(parents=True, exist_ok=True)
    say("BẮT ĐẦU giám sát T53 (snapshot 5 phút/lần, cảnh báo đứng >35 phút)")
    last_snap = 0
    while True:
        pid_all = pid_of("run_audio_all.py --ep 53")
        now = time.time()
        if now - last_snap >= 300 or last_snap == 0:
            last_snap = now
            say(snapshot())
            # kiểm tra đứng: status VI/EN/JA mới nhất quá 35 phút mà tiến trình còn sống
            if pid_all:
                import datetime
                for tag in TAGS:
                    p = HERE / f"logs/run_audio_qc_{tag}.status.json"
                    if p.exists():
                        try:
                            stx = json.loads(p.read_text(encoding="utf-8"))
                        except Exception:
                            stx = {}
                        if stx.get("step") == "XONG":
                            continue  # status cũ của lần chạy thử đã kết thúc — không phải kẹt
                        age = now - p.stat().st_mtime
                        if age > 35 * 60:
                            say(f"CẢNH BÁO {tag}: status không cập nhật {age/60:.0f} phút — cần kiểm tra log/kẹt ngay")
        if not pid_all:
            txt = ALL_LOG.read_text(encoding="utf-8", errors="replace") if ALL_LOG.exists() else ""
            if "KẾT QUẢ" in txt:
                say("KẾT THÚC: run_audio_all đã xong. " + txt.strip().splitlines()[-1])
                for tag in TAGS:
                    k = HERE / f"logs/run_audio_qc_{tag}_ketqua.md"
                    if k.exists():
                        say(f"— ketqua {tag} —\n" + k.read_text(encoding="utf-8", errors="replace")[:2000])
                return 0
            # pid mất nhưng chưa có KẾT QUẢ (crash giữa chừng?) -> báo rồi chờ 10 phút xem có chạy lại không
            say("CẢNH BÁO: không thấy run_audio_all.py --ep 53 và log chưa có KẾT QUẢ — tiến trình có thể đã dừng bất thường")
            time.sleep(600)
            if not pid_of("run_audio_all.py --ep 53"):
                say("KẾT THÚC giám sát: pipeline không còn chạy, dừng monitor (cần người chạy lại: python3 .work/run_audio_all.py --ep 53)")
                return 1
        time.sleep(60)

if __name__ == "__main__":
    raise SystemExit(main())
