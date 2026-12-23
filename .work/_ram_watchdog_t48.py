#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""RAM watchdog Tập 48 (bản 2, 22/12/2026) — chủ động giải phóng RAM thay vì chờ sập.

Bài học lượt 1: ngưỡng swap TUYỆT ĐỐI 9 GB giết mọi gen ngay khi khởi động,
vì máy chạy nhiều ngày đã có swap nền ~11,5 GB (trang inactive của các tiến
trình lâu đời, không tự xả). Lượt 1 vì vậy chết cả 3 ngôn ngữ (exit=-15).

Bản 2 đo theo MỨC TĂNG: ghi swap_used tại lúc 1 tiến trình gen (mới) xuất
hiện làm baseline; chỉ SIGTERM gen khi swap tăng > NGƯỠNG (+4,5 GB, dấu hiệu
rò bộ nhớ MLX sau hàng chục phút sinh) hoặc > trần cứng 17 GB, hoặc đĩa trống
< 9 GiB. Mỗi lần gen khởi động lại (do driver retry hoặc watchdog khởi chạy
lại toàn bộ driver) baseline được đặt lại, gen có đủ khoảng trống để sinh.
Driver chết hẳn mà chưa đủ 3 summaries -> watchdog khởi chạy lại
_run_t48_all.py (tự chạy tiếp từ bước chưa xong). Tự thoát khi đủ 3 summaries.
"""
import os, re, signal, subprocess, sys, time, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LOG = HERE / "logs" / "ram_watchdog_t48.log"
SWAP_DELTA_MB = 4500
SWAP_HARD_MB = 32000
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
    return all((HERE / f"_qc_summary_t48_{l}.json").exists() for l in ("vi", "en", "ja"))

def main():
    log(f"watchdog v2 start pid={os.getpid()} swap_delta={SWAP_DELTA_MB}MB hard={SWAP_HARD_MB}MB disk_limit={DISK_LIMIT_GIB}GiB cooldown={COOLDOWN_S}s")
    last_kill = 0
    baseline = {}  # gen pid -> swap used lúc gen xuất hiện
    saw_driver = False
    idle_since = None
    while True:
        if summaries_done():
            log("VI+EN+JA summaries đủ -> watchdog tự thoát")
            return 0
        swap = swap_used_mb()
        disk = disk_avail_gib()
        gens = [(p, c) for p, c in find_pids("generate_higgs_prod_t48") if "--phase gen" in c]
        drivers = find_pids("_run_t48_all.py") + find_pids("run_audio_qc.py --ep 48")
        if drivers:
            saw_driver = True
            idle_since = None
        # đặt baseline cho gen mới xuất hiện
        live = {p for p, _ in gens}
        for p in list(baseline):
            if p not in live:
                del baseline[p]
        for p, c in gens:
            if p not in baseline:
                baseline[p] = swap
                log(f"gen pid={p} bắt đầu | baseline swap={swap:.0f}MB")
        over_disk = (0 <= disk < DISK_LIMIT_GIB)
        killed = False
        if gens and time.time() - last_kill > COOLDOWN_S:
            for p, c in gens:
                base = baseline.get(p, swap)
                if swap > SWAP_HARD_MB or swap > base + SWAP_DELTA_MB or over_disk:
                    m = re.search(r"--lang\s+(\w+)", c)
                    lang = m.group(1) if m else "?"
                    log(f"VƯỢT NGƯỠNG swap={swap:.0f}MB (baseline {base:.0f}MB, +{swap-base:.0f}) disk={disk}GiB -> SIGTERM gen pid={p} lang={lang}")
                    try:
                        os.kill(p, signal.SIGTERM)
                    except ProcessLookupError:
                        pass
                    last_kill = time.time()
                    killed = True
                    break
        if not drivers and not gens and saw_driver and time.time() - last_kill > COOLDOWN_S:
            # driver có thể đã chết vì bị dừng lần 2 -> khởi chạy lại toàn bộ (tự chạy tiếp)
            if idle_since is None:
                idle_since = time.time()
                log("không còn driver/gen -> chờ 90s xác nhận trước khi khởi chạy lại _run_t48_all.py")
            elif time.time() - idle_since > 90:
                logtxt = HERE / "logs" / f"run_t48_watchdog_resume_{time.strftime('%Y%m%d_%H%M%S')}.log"
                log(f"khởi chạy lại _run_t48_all.py -> {logtxt.name}")
                py = "/Users/duonganhhai/ai/.venv/bin/python3"
                with open(logtxt, "ab") as lf:
                    subprocess.Popen([py, str(HERE / "_run_t48_all.py")],
                                     cwd=str(ROOT), stdout=lf, stderr=lf, start_new_session=True,
                                     env={**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUNBUFFERED": "1"})
                idle_since = None
        elif drivers or gens:
            idle_since = None
        time.sleep(POLL_S)

if __name__ == "__main__":
    sys.exit(main())
