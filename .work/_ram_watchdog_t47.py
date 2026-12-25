#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RAM watchdog Tập 47 — chủ động giải phóng RAM thay vì chờ sập đĩa.

Mỗi 30 s đo vm.swapusage + đĩa trống. Nếu swap dùng > NGƯỠNG (mặc định 9 GB)
hoặc đĩa trống < 9 GiB: SIGTERM tiến trình generate_higgs_prod_t47 (phase gen)
rồi chờ driver tự thử lại (run_audio_qc retry 1 lần, gen bỏ qua câu đã có).
Nếu driver chết hẳn vì bị dừng lần 2: tự khởi chạy lại run_audio_qc đúng
ngôn ngữ có trong cmdline của tiến trình vừa dừng.
Tự thoát khi cả _qc_summary_t47_en.json và _qc_summary_t47_ja.json tồn tại.
"""
import os, re, signal, subprocess, sys, time, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LOG = HERE / "logs" / "ram_watchdog_t47.log"
SWAP_LIMIT_MB = 9000
DISK_LIMIT_GIB = 9
COOLDOWN_S = 240
POLL_S = 30

def log(msg):
    line = f"[{time.strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    try:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass

def swap_used_mb():
    try:
        out = subprocess.run(["sysctl", "-n", "vm.swapusage"], capture_output=True, text=True).stdout
        m = re.search(r"used =\s*([\d.]+)M", out)
        return float(m.group(1)) if m else -1
    except Exception:
        return -1

def disk_avail_gib():
    try:
        out = subprocess.run(["df", "-g", str(ROOT)], capture_output=True, text=True).stdout.strip().splitlines()[-1]
        return int(out.split()[3])
    except Exception:
        return -1

def find_pids(pattern):
    try:
        out = subprocess.run(["pgrep", "-fl", pattern], capture_output=True, text=True).stdout
    except Exception:
        return []
    me = os.getpid()
    res = []
    for line in out.splitlines():
        parts = line.split(None, 1)
        try:
            pid = int(parts[0])
        except (ValueError, IndexError):
            continue
        if pid != me:
            res.append((pid, parts[1] if len(parts) > 1 else line))
    return res

def summaries_done():
    return (HERE / "_qc_summary_t47_en.json").exists() and (HERE / "_qc_summary_t47_ja.json").exists()

def main():
    log(f"watchdog start pid={os.getpid()} swap_limit={SWAP_LIMIT_MB}MB disk_limit={DISK_LIMIT_GIB}GiB cooldown={COOLDOWN_S}s")
    last_kill = 0
    pending_lang = None
    parent_gone_since = None
    while True:
        if summaries_done():
            log("EN+JA summaries đủ -> watchdog tự thoát")
            return 0
        swap = swap_used_mb()
        disk = disk_avail_gib()
        gens = [(p, c) for p, c in find_pids("generate_higgs_prod_t47") if "--phase gen" in c]
        parents = find_pids("run_audio_qc.py --ep 47")
        over = (swap > SWAP_LIMIT_MB) or (0 <= disk < DISK_LIMIT_GIB)
        if gens and over and time.time() - last_kill > COOLDOWN_S:
            pid, cmd = gens[0]
            m = re.search(r"--lang\s+(\w+)", cmd)
            pending_lang = m.group(1) if m else pending_lang
            log(f"VƯỢT NGƯỠNG swap={swap:.0f}MB disk={disk}GiB -> SIGTERM gen pid={pid} lang={pending_lang}")
            try:
                os.kill(pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
            last_kill = time.time()
            parent_gone_since = None
        elif pending_lang and not parents and not gens:
            # driver có thể đã chết vì bị dừng lần 2 -> khởi chạy lại đúng ngôn ngữ
            if parent_gone_since is None:
                parent_gone_since = time.time()
                log(f"driver không còn chạy (lang={pending_lang}) -> chờ 60s xác nhận trước khi khởi chạy lại")
            elif time.time() - parent_gone_since > 60 and time.time() - last_kill > COOLDOWN_S:
                if not (HERE / f"_qc_summary_t47_{pending_lang}.json").exists():
                    logtxt = HERE / "logs" / f"run_t47_{pending_lang}_resume_{time.strftime('%Y%m%d_%H%M%S')}.log"
                    log(f"khởi chạy lại run_audio_qc --ep 47 --lang {pending_lang} -> {logtxt.name}")
                    py = "/Users/duonganhhai/ai/.venv/bin/python3"
                    with open(logtxt, "ab") as lf:
                        subprocess.Popen([py, str(HERE / "run_audio_qc.py"), "--ep", "47", "--lang", pending_lang, "--notify"],
                                         cwd=str(ROOT), stdout=lf, stderr=lf, start_new_session=True,
                                         env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})
                pending_lang = None
                parent_gone_since = None
                last_kill = time.time()
        else:
            if parents:
                parent_gone_since = None
        time.sleep(POLL_S)

if __name__ == "__main__":
    sys.exit(main())
