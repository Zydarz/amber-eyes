# -*- coding: utf-8 -*-
"""Tai anh MiniMax da sinh tu receipt (node_id) — dung khi batch bi ngat giua chung.

usage: py -3 .work/_tk_dl_receipt_t08.py b3 [b4 ...]
"""
import io
import json
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t08")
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


def main():
    os.makedirs(OUT, exist_ok=True)
    for tag in sys.argv[1:]:
        p = os.path.join(HERE, "_tk_img_receipt_t08_%s.json" % tag)
        if not os.path.exists(p):
            print("MISSING receipt:", p)
            continue
        j = json.loads(io.open(p, encoding="utf-8").read())
        items = j.get("success_items") or []
        print("== %s: %d success_items" % (tag, len(items)))
        for it in items:
            node = it.get("node_id")
            fname = it.get("file_name")
            if not node or not fname:
                continue
            dst = os.path.join(OUT, fname)
            if os.path.exists(dst):
                print("   da co: %s" % fname)
                continue
            try:
                d = get_asset_url(node)
                url = d.get("download_url") or d.get("url")
                if not url:
                    raise RuntimeError("khong co download_url")
                import urllib.request
                with urllib.request.urlopen(url, timeout=300) as r, open(dst, "wb") as f:
                    shutil.copyfileobj(r, f)
                print("   tai xong %-42s %7.0f KB" % (fname, os.path.getsize(dst) / 1024))
            except Exception as e:  # noqa: BLE001
                print("   FAIL %-38s %s" % (fname, str(e)[:120]))


if __name__ == "__main__":
    main()
