# -*- coding: utf-8 -*-
"""Vong lap sinh nen TikTok Tap 05 — MiniMax, lot NHO + tu retry khi cham allowance.

Ly do doi batch 7 -> 2: allowance MiniMax het giua chung lot (3/7 thanh cong roi 402),
nhung lot 1 anh van chay duoc => dung lot nho + backoff de dot han duoc nhieu anh nhat.

Buoc 0: quet tat ca receipt => tai lai anh da sinh nhung chua tai ve.
Buoc 1: vong lap cac canh con thieu, moi vong thu 2 anh, neu 402/allowance -> nghi 45s thu lai.

usage: py -3 .work/_tk_gen_loop_t05.py [batch] [max_lan]
"""
import glob
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _tk_gen_bg_t05_v2 as G  # noqa: E402
from _tk_src_t05_v2 import SCENES  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = G.HERE
RAW = G.RAW


def have(name):
    return (os.path.exists(os.path.join(RAW, name + ".jpg"))
            or os.path.exists(os.path.join(RAW, name + ".png")))


def download_all_receipts():
    n = 0
    for rp in sorted(glob.glob(os.path.join(HERE, "_tk_img_receipt_t05v2_*.json"))):
        try:
            j = json.load(open(rp, encoding="utf-8"))
        except Exception:  # noqa: BLE001
            continue
        items = j.get("success_items") or []
        if not items:
            continue
        ok, fail = G.download(items)
        n += ok
    return n


def main():
    batch = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    max_rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 12

    print("=== BUOC 0: tai lai anh da sinh ===", flush=True)
    print("tai xong:", download_all_receipts(), flush=True)

    todo = [(n, r) for n, r, _ in SCENES if not have(n)]
    print("con thieu: %d/%d" % (len(todo), len(SCENES)), flush=True)
    tag = 100
    for rnd in range(1, max_rounds + 1):
        if not todo:
            break
        print("\n=== VONG %d — con %d nen ===" % (rnd, len(todo)), flush=True)
        got, blocked_items = [], []
        for i in range(0, len(todo), batch):
            chunk = todo[i:i + batch]
            reqs = []
            for name, ref, u, err in G.upload_many(chunk):
                if not u:
                    print("  BO QUA", name, err, flush=True)
                    continue
                reqs.append(G.build(name, ref, u))
            if not reqs:
                continue
            rc, j = G.generate(reqs, "r%02d_%d" % (rnd, i))
            txt = json.dumps(j, ensure_ascii=False).lower()
            items = j.get("success_items") or []
            print("  lot(%d) rc=%d ok=%d fail=%d" % (len(reqs), rc, len(items),
                                                     len(j.get("failed_items") or [])), flush=True)
            if items:
                G.download(items)
                got.extend(items)
            if "allowance" in txt or "402" in txt or "insufficient" in txt:
                print("  !! CHAN ALLOWANCE lot nay — nghi 45s roi thu lot moi", flush=True)
                blocked_items.append(chunk)
                time.sleep(45)
            else:
                time.sleep(2)
        # cap nhat todo: nhung cai da co file thi bo khoi danh sach
        todo = [(n, r) for n, r in todo if not have(n)]
        print("  vong %d xong · da co %d/35 · con thieu %d"
              % (rnd, sum(1 for n, _, _ in SCENES if have(n)), len(todo)), flush=True)
        if todo and not blocked_items:
            time.sleep(10)

    print("\nKET QUA: co %d/35 anh tho" % sum(1 for n, _, _ in SCENES if have(n)))
    miss = [n for n, _, _ in SCENES if not have(n)]
    print("con thieu:", miss if miss else "khong con")


if __name__ == "__main__":
    main()
