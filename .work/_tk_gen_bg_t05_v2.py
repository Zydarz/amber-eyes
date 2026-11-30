# -*- coding: utf-8 -*-
"""Sinh 35 nen DOC 9:16 cho clip TikTok Tap 05 (ban 2) bang MiniMax image-generation.

Buoc: upload anh nen 16:9 goc (assets/bg/_raw/t5_*) -> temp_url -> generate_image
(9:16, area 2K, co anh tham chieu) -> tai anh ngay -> giu node_id trong receipt.

Luu y (memory): allowance MiniMax het sau ~13-18 anh => loi 402. Lo 402 thi DUNG va
BAO NGUOI DUNG (khong tu chuyen sang engine khac).

usage: py -3 .work/_tk_gen_bg_t05_v2.py [batch_size]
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
from _tk_src_t05_v2 import MIME, SCENES, prompt_for  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = r"D:/TEST/Gax/amber-eyes"
HERE = os.path.join(ROOT, ".work")
RAW = os.path.join(HERE, "tk_img_raw_t05_v2")
MT = shutil.which("mcode-tools") or "mcode-tools"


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


def upload_many(items, workers=6):
    """Tai nhieu anh tham chieu song song (upload la buc chai). items = [(name, ref)]."""
    from concurrent.futures import ThreadPoolExecutor

    def one(item):
        name, ref = item
        p = os.path.join(ROOT, "assets", "bg", "_raw", ref)
        if not os.path.exists(p):
            return name, ref, None, "THIEU NGUON"
        u = upload(p)
        return name, ref, u, "" if u else "UPLOAD FAIL"

    out = []
    with ThreadPoolExecutor(max_workers=workers) as ex:
        for name, ref, u, err in ex.map(one, items):
            out.append((name, ref, u, err))
            print("  upload %-38s -> %s" % (ref, (u[:58] if u else err)), flush=True)
    return out


def build(name, ref, url):
    mime = MIME[os.path.splitext(ref)[1].lower().lstrip(".")]
    clause = next(c for n, r, c in SCENES if n == name)
    return {
        "prompt": prompt_for(clause),
        "reference_images": [{"url": url, "mime_type": mime}],
        "aspect_ratio": "9:16",
        "area": "2K",
        "n": 1,
        "output_format": "jpeg",
        "output_file": name,
    }


def generate(reqs, tag):
    af = os.path.join(HERE, "_tk_img_req_t05v2_%s.json" % tag)
    rf = os.path.join(HERE, "_tk_img_receipt_t05v2_%s.json" % tag)
    with io.open(af, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"requests": reqs}, f, ensure_ascii=False, indent=1)
    rc, j = run_json([MT, "connector", "call", "connector__matrix__generate_image",
                      "--args-file", af], timeout=1800)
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
    os.makedirs(RAW, exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor

    def one(it):
        node = it.get("node_id")
        fname = it.get("file_name")
        if not node or not fname:
            return None
        # MiniMax them " (1)" vao ten khi ten da ton tai tren Drive -> chuan hoa ve ten can dung
        base = os.path.splitext(fname)[0]
        base = re.sub(r"\s\(\d+\)$", "", base)
        ext = os.path.splitext(fname)[1] or ".jpg"
        fname = base + ext
        dst = os.path.join(RAW, fname)
        if os.path.exists(dst):
            return (fname, True, "da co")
        try:
            d = get_asset_url(node)
            url = d.get("download_url") or d.get("url")
            if not url:
                raise RuntimeError("khong co download_url")
            with urllib.request.urlopen(url, timeout=300) as r, open(dst, "wb") as f:
                shutil.copyfileobj(r, f)
            return (fname, True, "%7.0f KB" % (os.path.getsize(dst) / 1024))
        except Exception as e:  # noqa: BLE001
            return (fname, False, str(e)[:120])

    ok, fail = 0, []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for res in ex.map(one, items):
            if not res:
                continue
            fname, good, msg = res
            if good:
                print("     tai xong %-42s %s" % (fname, msg), flush=True)
                ok += 1
            else:
                fail.append((fname, msg))
                print("     FAIL %-38s %s" % (fname, msg), flush=True)
    return ok, fail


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
    os.makedirs(RAW, exist_ok=True)
    batch = int(sys.argv[1]) if len(sys.argv) > 1 else 5

    todo = []
    for name, ref, _ in SCENES:
        if os.path.exists(os.path.join(RAW, name + ".jpg")) or os.path.exists(os.path.join(RAW, name + ".png")):
            continue
        todo.append((name, ref))
    print("con %d nen can sinh (da co: %d)" % (len(todo), len(SCENES) - len(todo)))

    total_ok = 0
    blocked = False
    # so receipt da co => tiep tuc so lot truoc do (khong ghi de receipt cu)
    existing_tags = [int(m.group(1)) for m in
                     (re.match(r"_tk_img_receipt_t05v2_b(\d+)\.json$", f)
                      for f in os.listdir(HERE)) if m]
    tag = (max(existing_tags) + 1) if existing_tags else 1
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        reqs = []
        for name, ref, u, err in upload_many(chunk):
            if not u:
                print("  BO QUA", name, err, flush=True)
                continue
            reqs.append(build(name, ref, u))
        if not reqs:
            continue
        rc, j = generate(reqs, "b%d" % tag)
        print("--- lot %d (n=%d) rc=%d  [%s]" % (tag, len(reqs), rc, time.strftime("%H:%M:%S")), flush=True)
        print(summarize(j), flush=True)
        txt = json.dumps(j, ensure_ascii=False).lower()
        if "402" in txt or "allowance" in txt or "insufficient" in txt:
            blocked = True
            print("!! CHAN ALLOWANCE (402) - DUNG, bao nguoi dung.", flush=True)
            break
        items = j.get("success_items") or []
        total_ok += len(items)
        download(items)
        tag += 1
        time.sleep(2)

    print("\nTONG THANH CONG AI: %d" % total_ok)
    have = sum(1 for n, _, _ in SCENES
               if os.path.exists(os.path.join(RAW, n + ".jpg"))
               or os.path.exists(os.path.join(RAW, n + ".png")))
    print("co file tho: %d/%d" % (have, len(SCENES)))
    if blocked:
        print("=> DUNG: bao nguoi dung. Khong tu chuyen engine.")


if __name__ == "__main__":
    main()
