# -*- coding: utf-8 -*-
"""Vong lap cho MiniMax: sinh 29 nen DUNG 9:16 Tap 09 TikTok, cho phep cho allowance reset.

MiniMax tra loi 402 khi het plan allowance:
  "the plan allowance cannot cover this image generation and credit auto-consumption
   is turned off on this account; tell the user to turn on credit auto-consumption in
   Settings > Usage & model > Credits, or wait for the plan allowance to reset;
   at least 100 credits of balance are required"

=> Vong lap: thu -> gap 402 -> nghi -> thu lai. KHONG chuyen sang engine khac.
   Script dung duoc nhieu lan: bo qua anh tho da co trong OUT.

usage: py -3 .work/_tk_gen_bg_t09_loop.py [batch_size] [wait_sec]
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
from _tk_src_t09 import MIME, NO_REFERENCE, PAIRS, prompt_for, ref_path  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t09")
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


def upload(path):
    rc, j = run_json([MT, "upload_temp_url", path], timeout=600)
    if rc != 0 or not isinstance(j, dict):
        return None
    return j.get("temp_url") or j.get("url")


def build(name, ref, url):
    """url = None => sinh KHONG dung anh tham chieu (text-to-image thuan)."""
    mime = MIME[os.path.splitext(ref)[1].lower().lstrip(".")]
    req = {
        "prompt": prompt_for(name),
        "aspect_ratio": "9:16",
        "area": AREA,
        "n": 1,
        "output_format": "jpeg",
        "output_file": name,
    }
    if url:
        req["reference_images"] = [{"url": url, "mime_type": mime}]
    return req


def generate(reqs, tag):
    af = os.path.join(HERE, "_tk_img_req_t09_loop_%s.json" % tag)
    rf = os.path.join(HERE, "_tk_img_receipt_t09_loop_%s.json" % tag)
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


def download(items):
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
        if os.path.exists(dst):
            continue
        try:
            d = get_asset_url(node)
            url = d.get("download_url") or d.get("url")
            if not url:
                raise RuntimeError("khong co download_url")
            with urllib.request.urlopen(url, timeout=300) as r, open(dst, "wb") as f:
                shutil.copyfileobj(r, f)
            print("     tai xong %-42s %7.0f KB" % (fname, os.path.getsize(dst) / 1024), flush=True)
            ok += 1
        except Exception as e:  # noqa: BLE001
            print("     FAIL %-38s %s" % (fname, str(e)[:120]), flush=True)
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
    return sum(1 for n, _ in PAIRS
               if os.path.exists(os.path.join(OUT, n + ".jpg"))
               or os.path.exists(os.path.join(OUT, n + ".png")))


def todo_list():
    return [(n, r) for n, r in PAIRS
            if not os.path.exists(os.path.join(OUT, n + ".jpg"))
            and not os.path.exists(os.path.join(OUT, n + ".png"))]


def main():
    os.makedirs(OUT, exist_ok=True)
    batch = int(sys.argv[1]) if len(sys.argv) > 1 else 3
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
            reqs = []
            for name, ref in chunk:
                if name in NO_REFERENCE:
                    # sinh thuan: KHONG upload anh tham chieu (anh goc co chu AI)
                    reqs.append(build(name, ref, None))
                    print("  [text-to-image] %s" % name, flush=True)
                    continue
                p = ref_path(name)
                if not os.path.exists(p):
                    # chua chuan bi => dung anh goc
                    p = os.path.normpath(os.path.join(HERE, "..", "assets", "bg", "_raw", ref))
                if not os.path.exists(p):
                    print("  THIEU NGUON", ref, flush=True)
                    continue
                u = upload(p)
                if not u:
                    print("  UPLOAD FAIL", ref, flush=True)
                    continue
                reqs.append(build(name, ref, u))
                print("  upload ok: %-38s <- %s" % (name, os.path.basename(p)), flush=True)
            if not reqs:
                continue
            rc, j = generate(reqs, "r%02d" % round_no)
            print("--- goi MiniMax (n=%d) rc=%d [%s]" % (len(reqs), rc, time.strftime("%H:%M:%S")), flush=True)
            if is_allowance_error(j):
                blocked = True
                err = json.dumps(j, ensure_ascii=False)[:300]
                print("!! 402 ALLOWANCE: %s" % err, flush=True)
                break
            items = j.get("success_items") or []
            fail = j.get("failed_items") or []
            print("  thanh cong %d / that bai %d" % (len(items), len(fail)), flush=True)
            for it in fail[:5]:
                print("    FAIL %s" % str(it.get("error_msg", it))[:180], flush=True)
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
