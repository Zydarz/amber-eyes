# -*- coding: utf-8 -*-
"""Khoi phuc anh da sinh tren Drive nhung CHUA tai ve (batch bi 402 lam mat success_items).

Quet moi receipt _jh_tk_img_receipt_*.json, lay success_items, tai ve nhung file
chua co trong .work/tk_img_raw_jh_tk/ (dung node_id cu, KHONG sinh lai anh).

usage: py -3 .work/_jh_tk_recover.py
"""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_jh_tk")
MT = shutil.which("mcode-tools") or "mcode-tools"


def sh(args, timeout=900):
    p = subprocess.run(args, shell=True, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def get_asset_url(node):
    rc, out, err = sh([MT, "get_asset_url", node], timeout=300)
    txt = (out or "").strip() or (err or "").strip()
    try:
        return json.loads(txt)
    except Exception:  # noqa: BLE001
        i = txt.find("{")
        return json.loads(txt[i:]) if i >= 0 else {}


def valid(p):
    try:
        from PIL import Image
        with Image.open(p) as im:
            im.load()
        return True
    except Exception:  # noqa: BLE001
        return False


def main():
    os.makedirs(OUT, exist_ok=True)
    # node_id -> file_name (uu tien ban moi nhat)
    wanted = {}
    for f in sorted(os.listdir(HERE)):
        if not (f.startswith("_jh_tk_img_receipt_") and f.endswith(".json")):
            continue
        rp = os.path.join(HERE, f)
        try:
            with io.open(rp, "r", encoding="utf-8") as fh:
                j = json.load(fh)
        except Exception:  # noqa: BLE001
            continue
        for it in (j.get("success_items") or []):
            node, fn = it.get("node_id"), it.get("file_name")
            if node and fn:
                wanted[node] = fn

    ok = skipped = fail = 0
    for node, fn in wanted.items():
        base = re.sub(r"\s\(\d+\)$", "", os.path.splitext(fn)[0])
        ext = os.path.splitext(fn)[1] or ".jpg"
        dst = os.path.join(OUT, base + ext)
        if os.path.exists(dst) and valid(dst):
            skipped += 1
            continue
        tmp = dst + ".part"
        for attempt in range(1, 4):
            try:
                d = get_asset_url(node)
                url = d.get("download_url") or d.get("url")
                if not url:
                    raise RuntimeError("khong co download_url")
                with urllib.request.urlopen(url, timeout=600) as r, open(tmp, "wb") as fo:
                    shutil.copyfileobj(r, fo)
                if not valid(tmp):
                    raise RuntimeError("file khong doc duoc")
                os.replace(tmp, dst)
                print("  tai xong %-42s %7.0f KB" % (base + ext, os.path.getsize(dst) / 1024), flush=True)
                ok += 1
                break
            except Exception as e:  # noqa: BLE001
                if os.path.exists(tmp):
                    try:
                        os.remove(tmp)
                    except Exception:  # noqa: BLE001
                        pass
                print("  FAIL %-38s (lan %d) %s" % (base, attempt, str(e)[:110]), flush=True)
                time.sleep(5)
        else:
            fail += 1

    print("\nKhoi phuc: %d tai moi | %d da co | %d that bai" % (ok, skipped, fail))
    print("tong file raw: %d" % len([f for f in os.listdir(OUT)
                                    if not f.startswith("_")]))


if __name__ == "__main__":
    main()
