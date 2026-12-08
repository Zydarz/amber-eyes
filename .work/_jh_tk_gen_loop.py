# -*- coding: utf-8 -*-
"""Wrapper: chay vong lap sinh anh MiniMax lien tuc, KHONG dung giới hạn 3600s của bash task.

Tự ghi log vao .work/_jh_gen_loop.log. Script cha (_jh_tk_gen_bg.py) tu:
  - bo qua anh da co
  - gap 402 => nghi roi thu lai
  - het 64 anh => tho

Dung khi chay nền:  Start-Process -FilePath py -ArgumentList '-3', <file nay> ...
"""
import os
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
CHILD = os.path.join(HERE, "_jh_tk_gen_bg.py")
POST = os.path.join(HERE, "_jh_tk_postprocess.py")
RECOVER = os.path.join(HERE, "_jh_tk_recover.py")
LOG = os.path.join(HERE, "_jh_gen_loop.log")

BATCH = int(os.environ.get("JH_BATCH", "5"))
WAIT = int(os.environ.get("JH_WAIT", "300"))
ROUNDS = int(os.environ.get("JH_ROUNDS", "10000"))


def main():
    with open(LOG, "a", encoding="utf-8") as f:
        f.write("\n=== LOOP START %s (batch=%d wait=%d) ===\n"
                % (time.strftime("%Y-%m-%d %H:%M:%S"), BATCH, WAIT))
        f.flush()
        p = subprocess.Popen(
            [sys.executable, CHILD, str(BATCH), str(WAIT), str(ROUNDS)],
            stdout=f, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace",
            cwd=HERE,
        )
        rc = p.wait()
        f.write("=== LOOP END %s rc=%s ===\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), rc))
        f.flush()

        # Gom anh da sinh tren Drive nhung chua tai ve (batch bi 402 lam mat success_items)
        f.write("--- recover ---\n")
        f.flush()
        subprocess.run([sys.executable, RECOVER], stdout=f, stderr=subprocess.STDOUT,
                       encoding="utf-8", errors="replace", cwd=HERE)
        f.flush()

        # Hau ky -> assets/bg/tkjh_*.png 1080x1920 + provenance.json
        f.write("--- postprocess ---\n")
        f.flush()
        subprocess.run([sys.executable, POST], stdout=f, stderr=subprocess.STDOUT,
                       encoding="utf-8", errors="replace", cwd=HERE)
        f.write("=== ALL DONE %s ===\n" % time.strftime("%Y-%m-%d %H:%M:%S"))
        f.flush()
    print("loop xong rc=%s" % rc)


if __name__ == "__main__":
    main()
