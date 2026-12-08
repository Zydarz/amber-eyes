# -*- coding: utf-8 -*-
"""Sinh 28 nen DOC 9:16 Tap 10 TikTok bang MiniMax image-generation (text-to-image thuan).

KHONG co anh tham chieu 16:9 (da bi xoa khoi dia) => moi nen sinh thuan theo prompt
4 tang trong _tk_src_t10.py (H21 + H26 §6.1 + H19 + V5 + V9).

MiniMax tra loi 402 khi het plan allowance:
  "the plan allowance cannot cover this image generation and credit auto-consumption
   is turned off on this account; tell the user to turn on credit auto-consumption in
   Settings > Usage & model > Credits, or wait for the plan allowance to reset"

=> Vong lap: thu -> gap 402 -> nghi -> thu lai. KHONG chuyen sang engine khac
   (memory: "Chỉ chạy cloudflare không dùng kaggle" / dung y cua user).

usage: py -3 .work/_tk_gen_bg_t10.py [batch_size] [wait_sec]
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tk_src_t10 import PAIRS, prompt_for  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t10")
MT = shutil.which("mcode-tools") or "mcode-tools"
AREA = os.environ.get("TK_AREA", "2K")


def sh(args, timeout=900):
    p = subprocess.run(args, shell=True, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def run_json(args, timeout=900):
    rc, out, err = sh(args, timeout)
    txt = (out or "").strip() or (err or "").strip()
    try:
        return rc, json.loads(txt)
    except Exception:  # noqa: BLE001
        i = txt.find("{")
        if i >= 0:
            try:
                return rc, json.loads(txt[i:])
            except Exception:  # noqa: BLE001
                pass
        return rc, {"_raw": txt[:2000]}


def build(name):
    return {
        "prompt": prompt_for(name),
        "aspect_ratio": "9:16",
        "area": AREA,
        "n": 1,
        "output_format": "jpeg",
        "output_file": name,
    }


def generate(reqs, tag):
    af = os.path.join(HERE, "_tk_img_req_t10_%s.json" % tag)
    rf = os.path.join(HERE, "_tk_img_receipt_t10_%s.json" % tag)
    with io.open(af, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"requests": reqs}, f, ensure_ascii=False, indent=1)
    rc, j = run_json([MT, "connector", "call", "connector__matrix__generate_image",
                      "--args-file", af], timeout=2400)
    with io.open(rf, "w", encoding="utf-8", newline="\n") as f:
        json.dump(j, f, ensure_ascii=False, indent=1)
    return rc, j


def get_asset_url(node):
    rc, out, err = sh([MT, "get_asset_url", node], timeout=300)
    txt = (out or "").strip() or (err or "").strip()
    try:
        return json.loads(txt)
    except Exception:  # noqa: BLE001
        i = txt.find("{")
        return json.loads(txt[i:]) if i >= 0 else {}


def _valid_image(path):
    """Kiem tra file JPG doc duoc (PIL load) — file 0 byte / truncated loai ngay."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            im.load()
        return True
    except Exception:  # noqa: BLE001
        return False


def download(items):
    """Tai anh tu node_id. Retry nhieu lan + kiem tra file doc duoc truoc khi giu.
    04/12/2026: mot lan tai bi 'read operation timed out' tao file 1 MB bi cat
    => phai verify PIL.load() va tai lai tu CUNG node_id (khong sinh lai anh).
    """
    from PIL import Image
    ok = 0
    for it in items:
        node = it.get("node_id")
        fname = it.get("file_name")
        if not node or not fname:
            continue
        base = re.sub(r"\s\(\d+\)$", "", os.path.splitext(fname)[0])
        ext = os.path.splitext(fname)[1] or ".jpg"
        fname = base + ext
        dst = os.path.join(OUT, fname)
        if os.path.exists(dst) and _valid_image(dst):
            continue
        for attempt in range(1, 4):
            try:
                d = get_asset_url(node)
                url = d.get("download_url") or d.get("url")
                if not url:
                    raise RuntimeError("khong co download_url")
                tmp = dst + ".part"
                with urllib.request.urlopen(url, timeout=600) as r, open(tmp, "wb") as f:
                    shutil.copyfileobj(r, f)
                with Image.open(tmp) as im:
                    im.load()
                os.replace(tmp, dst)
                print("     tai xong %-42s %7.0f KB" % (fname, os.path.getsize(dst) / 1024), flush=True)
                ok += 1
                break
            except Exception as e:  # noqa: BLE001
                try:
                    if os.path.exists(tmp):
                        os.remove(tmp)
                except Exception:  # noqa: BLE001
                    pass
                print("     FAIL %-38s (lan %d) %s" % (fname, attempt, str(e)[:110]), flush=True)
                time.sleep(5)
    return ok


def is_allowance_error(j):
    """Chi bat loi 402 that — KHONG quet chuoi trong toan bo JSON (node_id chua '402')."""
    if not isinstance(j, dict):
        return False
    for k in ("code", "status", "status_code", "error_code"):
        v = j.get(k)
        if v is not None and str(v).strip() == "402":
            return True
    for k in ("message", "error", "msg", "detail"):
        v = j.get(k)
        if isinstance(v, str):
            low = v.lower()
            if any(t in low for t in ("allowance", "insufficient", "quota", "not enough")):
                return True
    for it in (j.get("failed_items") or []):
        if isinstance(it, dict):
            low = json.dumps(it, ensure_ascii=False).lower()
            if "allowance" in low or "insufficient" in low or "not enough" in low:
                return True
    return False


def have_count():
    return sum(1 for n, _ in todo_list_all()
               if (os.path.exists(os.path.join(OUT, n + ".jpg"))
                   and _valid_image(os.path.join(OUT, n + ".jpg")))
               or (os.path.exists(os.path.join(OUT, n + ".png"))
                   and _valid_image(os.path.join(OUT, n + ".png"))))


def todo_list_all():
    return [(n, r) for n, r in PAIRS]


def todo_list():
    """Chi nhung nen CHUA co file doc duoc trong OUT (file 0 byte / truncated
    phai sinh lai, khong co se bi bo qua sai)."""
    out = []
    for n, r in PAIRS:
        p_jpg = os.path.join(OUT, n + ".jpg")
        p_png = os.path.join(OUT, n + ".png")
        if os.path.exists(p_jpg) and _valid_image(p_jpg):
            continue
        if os.path.exists(p_png) and _valid_image(p_png):
            continue
        out.append((n, r))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    batch = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    wait = int(sys.argv[2]) if len(sys.argv) > 2 else 600
    total = len(PAIRS)
    round_no = 0

    while True:
        todo = todo_list()
        if not todo:
            print("\n=== DA DU %d/%d nen ===" % (total, total), flush=True)
            return
        round_no += 1
        print("\n########## VONG %d | con thieu %d nen (da co %d) | %s ##########"
              % (round_no, len(todo), have_count(), time.strftime("%H:%M:%S")), flush=True)

        blocked = False
        for i in range(0, len(todo), batch):
            chunk = todo[i:i + batch]
            reqs = [build(n) for n, _ in chunk]
            # ten receipt UNIQUE theo chunk — tranh ghi de node_id cua chunk truoc
            rc, j = generate(reqs, "r%02d_c%02d" % (round_no, i // batch))
            print("--- goi MiniMax (n=%d) rc=%d [%s]" % (len(reqs), rc, time.strftime("%H:%M:%S")), flush=True)
            if is_allowance_error(j):
                blocked = True
                print("!! 402 ALLOWANCE: %s" % json.dumps(j, ensure_ascii=False)[:300], flush=True)
                break
            items = j.get("success_items") or []
            fail = j.get("failed_items") or []
            print("  thanh cong %d / that bai %d" % (len(items), len(fail)), flush=True)
            for it in fail[:6]:
                print("    FAIL %s" % str(it.get("error_msg", it))[:200], flush=True)
            download(items)
            time.sleep(2)

        if not blocked:
            if not todo_list():
                print("\n=== DA DU %d/%d nen ===" % (total, total), flush=True)
                return
            print("  het lo trong vong nay, con %d" % len(todo_list()), flush=True)

        left = len(todo_list())
        print(">>> con %d nen. CHO %d giay de allowance reset roi thu lai." % (left, wait), flush=True)
        time.sleep(wait)


if __name__ == "__main__":
    main()
