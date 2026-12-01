# -*- coding: utf-8 -*-
"""Sinh 27 nen DOC 9:16 cho clip TikTok Tap 08 bang MiniMax image-generation.

Buoc: upload anh nen 16:9 goc (assets/bg/_raw/t8_*) -> temp_url -> generate_image
(9:16, area 2K, co anh tham chieu) -> tai anh ngay -> giu node_id trong receipt.

Luu y (memory): het allowance MiniMax => loi 402. Lo 402 thi DUNG va BAO NGUOI DUNG
(khong tu chuyen sang khoa gac).

usage: py -3 .work/_tk_gen_bg_t08.py [batch_size]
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
from _tk_src_t08 import MIME, PAIRS, prompt_for  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t08")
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
    mime = MIME[os.path.splitext(ref)[1].lower().lstrip(".")]
    return {
        "prompt": prompt_for(name),
        "reference_images": [{"url": url, "mime_type": mime}],
        "aspect_ratio": "9:16",
        "area": AREA,
        "n": 1,
        "output_format": "jpeg",
        "output_file": name,
    }


def generate(reqs, tag):
    af = os.path.join(HERE, "_tk_img_req_t08_%s.json" % tag)
    rf = os.path.join(HERE, "_tk_img_receipt_t08_%s.json" % tag)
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
    ok, fail = 0, []
    for it in items:
        node = it.get("node_id")
        fname = it.get("file_name")
        if not node or not fname:
            continue
        base = os.path.splitext(fname)[0]
        base = re.sub(r"\s\(\d+\)$", "", base)
        ext = os.path.splitext(fname)[1] or ".jpg"
        fname = base + ext
        dst = os.path.join(OUT, fname)
        if os.path.exists(dst):
            print("     da co, bo qua: %s" % fname)
            continue
        try:
            d = get_asset_url(node)
            url = d.get("download_url") or d.get("url")
            if not url:
                raise RuntimeError("khong co download_url")
            with urllib.request.urlopen(url, timeout=300) as r, open(dst, "wb") as f:
                shutil.copyfileobj(r, f)
            print("     tai xong %-42s %7.0f KB" % (fname, os.path.getsize(dst) / 1024))
            ok += 1
        except Exception as e:  # noqa: BLE001
            fail.append((fname, str(e)[:120]))
            print("     FAIL %-38s %s" % (fname, str(e)[:120]))
    return ok, fail


def is_allowance_error(j):
    """Phat hien loi het allowance MiniMax (402) — KHONG quet chuoi trong toan bo JSON.

    Sai so cua ban dau: quet '402' trong json.dumps() bat duoc node_id
    (vd '...504026') => false positive. Chi xet:
      · code / status / error_code bang 402
      · message / error chua 'allowance' | 'insufficient' | 'quota' | 'credit'
      · failed_items co code 402
    """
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
            if any(t in low for t in ("allowance", "insufficient", "quota", "not enough", "402")):
                return True
    for it in (j.get("failed_items") or []):
        if isinstance(it, dict):
            for k in ("code", "status", "error_code"):
                if str(it.get(k, "")).strip() == "402":
                    return True
            low = json.dumps(it, ensure_ascii=False).lower()
            if any(t in low for t in ("allowance", "insufficient", "quota")):
                return True
    return False


def summarize(j):
    if not isinstance(j, dict):
        return str(j)[:400]
    out = []
    for k in ("code", "message", "status", "error"):
        if k in j:
            out.append("%s=%s" % (k, str(j[k])[:300]))
    si = j.get("success_items")
    if si is not None:
        out.append("success_items=%d" % len(si))
        for it in si[:12]:
            out.append("   %s -> %s" % (it.get("file_name"), it.get("node_id")))
    fi = j.get("failed_items")
    if fi is not None:
        out.append("failed_items=%d" % len(fi))
        for it in fi[:12]:
            out.append("   %s" % str(it)[:300])
    if not out:
        out.append(json.dumps(j, ensure_ascii=False)[:900])
    return "\n".join(out)


def main():
    os.makedirs(OUT, exist_ok=True)
    batch = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    only = sys.argv[2].split(",") if len(sys.argv) > 2 else None

    todo = [(n, r) for n, r in PAIRS
            if not os.path.exists(os.path.join(OUT, n + ".jpg"))
            and not os.path.exists(os.path.join(OUT, n + ".png"))]
    if only:
        todo = [(n, r) for n, r in todo if n in only]
    print("con %d nen can sinh (da co: %d)" % (len(todo), len(PAIRS) - len(todo)))

    total_ok = 0
    blocked = False
    tag = 1
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        reqs = []
        for name, ref in chunk:
            p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "bg", "_raw", ref)
            p = os.path.normpath(p)
            if not os.path.exists(p):
                print("  THIEU ANH THAM CHIEU", ref)
                continue
            u = upload(p)
            if not u:
                print("  UPLOAD FAIL", ref)
                continue
            reqs.append(build(name, ref, u))
            print("  upload ok: %-36s <- %s" % (name, ref), flush=True)
        if not reqs:
            continue
        rc, j = generate(reqs, "b%d" % tag)
        print("--- lot %d (n=%d) rc=%d  [%s]" % (tag, len(reqs), rc, time.strftime("%H:%M:%S")))
        print(summarize(j), flush=True)
        if is_allowance_error(j):
            blocked = True
            print("!! CHAN ALLOWANCE (402) - DUNG, bao nguoi dung. KHONG tu chuyen sang khoa gac.")
            break
        items = j.get("success_items") or []
        total_ok += len(items)
        download(items)
        tag += 1
        time.sleep(2)

    print("\nTONG THANH CONG AI: %d" % total_ok)
    have = sum(1 for n, _ in PAIRS
               if os.path.exists(os.path.join(OUT, n + ".jpg"))
               or os.path.exists(os.path.join(OUT, n + ".png")))
    print("co file tho: %d/%d" % (have, len(PAIRS)))
    if blocked:
        print("=> BAO NGUOI DUNG: het allowance MiniMax, can mo credit auto-consumption / nap credit.")


if __name__ == "__main__":
    main()
