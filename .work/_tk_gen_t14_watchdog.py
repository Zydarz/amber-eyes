# -*- coding: utf-8 -*-
r"""Wrapper chay _tk_gen_bg_t14.py trong MOT TIEN TRINH tach roi (Start-Process).

Y do: task nen cua runtime gioi han 3600 giay -> loop bi giet giua chung, phai
khoi dong lai moi gioi. Tien trinh detach nay chay lien tuc, ghi log ra file.

Launch (PowerShell):
  Start-Process -FilePath "py" -ArgumentList "-3",".work\_tk_gen_bg_t14.py","4","240","loop" `
      -WorkingDirectory "D:\TEST\Gax\amber-eyes" -WindowStyle Hidden `
      -RedirectStandardOutput "D:\TEST\Gax\amber-eyes\.work\_tk_gen_t14_loop.log" `
      -RedirectStandardError  "D:\TEST\Gax\amber-eyes\.work\_tk_gen_t14_loop.err"

Kiem tra:
  py -3 .work\_tk_gen_t14_watchdog.py status
"""
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LOG = HERE / "_tk_gen_t14_loop.log"
ERR = HERE / "_tk_gen_t14_loop.err"
PIDF = HERE / "_tk_gen_t14_loop.pid"
SCRIPT = HERE / "_tk_gen_bg_t14.py"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def _find_loop_pids():
    """Tim PID cua tien trinh python dang chay _tk_gen_bg_t14.py."""
    import subprocess
    out = subprocess.run(
        ["powershell", "-NoProfile", "-Command",
         "(Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | "
         "Where-Object { $_.CommandLine -like '*_tk_gen_bg_t14.py*' } | "
         "ForEach-Object { $_.ProcessId }) -join ' '"],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    pids = []
    for tok in (out.stdout or "").split():
        try:
            pids.append(int(tok))
        except ValueError:
            pass
    return pids


def status():
    pids = _find_loop_pids()
    if not pids:
        print("KHONG chay (khong tim thay tien trinh _tk_gen_bg_t14.py)")
        return 1
    print("tien trinh loop dang chay: pid=%s" % ", ".join(str(p) for p in pids))
    if LOG.exists():
        lines = LOG.read_text(encoding="utf-8", errors="replace").splitlines()
        print("--- %d dong log, 12 dong cuoi ---" % len(lines))
        for ln in lines[-12:]:
            print(" ", ln)
    return 0


def _alive_win(pid):
    import ctypes
    PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
    STILL_ACTIVE = 259
    h = ctypes.windll.kernel32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, False, pid)
    if not h:
        return False
    code = ctypes.c_ulong()
    ok = ctypes.windll.kernel32.GetExitCodeProcess(h, ctypes.byref(code))
    ctypes.windll.kernel32.CloseHandle(h)
    return bool(ok) and code.value == STILL_ACTIVE


def start():
    if _find_loop_pids():
        print("da chay roi")
        return status()
    cmd = [
        "powershell", "-NoProfile", "-Command",
        "Start-Process -FilePath 'py' "
        "-ArgumentList '-3','.work\\_tk_gen_bg_t14.py','4','240','loop' "
        "-WorkingDirectory '%s' -WindowStyle Hidden "
        "-RedirectStandardOutput '%s' -RedirectStandardError '%s'"
        % (ROOT, LOG, ERR),
    ]
    import subprocess
    subprocess.run(cmd, check=False)
    import time
    time.sleep(5)
    return status()


if __name__ == "__main__":
    act = sys.argv[1] if len(sys.argv) > 1 else "status"
    if act == "start":
        sys.exit(start())
    sys.exit(status())
