# -*- coding: utf-8 -*-
"""Sinh 44 nen DOC 9:16 Tap 18 TikTok bang MiniMax image-generation (text-to-image thuan).

KHONG co anh tham chieu 16:9 (assets/bg/t18_*.png khong ton tai tren dia) => moi nen sinh thuan
theo prompt 4 tang trong _tk_src_t18.py (H21 + H26 §6.1 + H19 + V5 + V9).

MiniMax tra loi 402 khi het plan allowance:
  "the plan allowance cannot cover this image generation and credit auto-consumption
   is turned off on this account; tell the user to turn on credit auto-consumption in
   Settings > Usage & model > Credits, or wait for the plan allowance to reset"

=> Vong lap: thu -> gap 402 -> nghi -> thu lai. KHONG chuyen sang engine khac
   (memory: user chi dung MiniMax cho TikTok; Cloudflare/Kaggle theo lo rieng).
   Allowance MiniMax mo theo tung dot (~17 anh/dot) => can vong nen tu thu lai.

usage: py -3 .work/_tk_gen_bg_t18.py [batch_size] [wait_sec] [run_tag] [once]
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
from _tk_src_t18 import PAIRS, prompt_for  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t18")
MT = shutil.which("mcode-tools") or "mcode-tools"
AREA = os.environ.get("TK_AREA", "2K")
RUN = sys.argv[3] if len(sys.argv) > 3 else "a"
ONCE = len(sys.argv) > 4 and sys.argv[4].lower() == "once"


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
    af = os.path.join(HERE, "_tk_img_req_t18_%s.json" % tag)
    rf = os.path.join(HERE, "_tk_img_receipt_t18_%s.json" % tag)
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
    """Tai anh tu node_id. Retry nhieu lan + kiem tra file doc duoc truoc khi giu."""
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
        tmp = dst + ".part"
        for attempt in range(1, 4):
            try:
                d = get_asset_url(node)
                url = d.get("download_url") or d.get("url")
                if not url:
                    raise RuntimeError("khong co download_url")
                with urllib.request.urlopen(url, timeout=600) as r, open(tmp, "wb") as f:
                    shutil.copyfileobj(r, f)
                with Image.open(tmp) as im:
                    im.load()
                os.replace(tmp, dst)
                print("     tai xong %-62s %7.0f KB" % (fname, os.path.getsize(dst) / 1024), flush=True)
                ok += 1
                break
            except Exception as e:  # noqa: BLE001
                try:
                    if os.path.exists(tmp):
                        os.remove(tmp)
                except Exception:  # noqa: BLE001
                    pass
                print("     FAIL %-56s (lan %d) %s" % (fname, attempt, str(e)[:110]), flush=True)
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


def todo_list():
    """Chi nhung nen CHUA co file doc duoc trong OUT."""
    out = []
    for n, _ in PAIRS:
        for ext in (".jpg", ".png"):
            p = os.path.join(OUT, n + ext)
            if os.path.exists(p) and _valid_image(p):
                break
        else:
            out.append((n, _))
    return out


def have_count():
    c = 0
    for n, _ in PAIRS:
        for ext in (".jpg", ".png"):
            p = os.path.join(OUT, n + ext)
            if os.path.exists(p) and _valid_image(p):
                c += 1
                break
    return c


def is_transport_error(j, rc=0):
    """Loi MANG (timeout/reset) — KHONG phai loi allowance.

    Phan biet bat buoc: `generate()` tra ve {"_raw": "error: ... UND_ERR_CONNECT_TIMEOUT"}
    khi CLI fail. Neu nham loi nay thanh "allowance ok" se reset batch va bam lien tuc
    vao API -> ton mat thoi gian cua so allowance.
    """
    if isinstance(j, dict) and j.get("_raw"):
        low = str(j["_raw"]).lower()
        if any(t in low for t in ("network request failed", "und_err", "fetch failed",
                                  "econnreset", "etimedout", "socket hang up",
                                  "timeout", "timed out", "network")):
            return True
        return False
    if rc != 0 and not (j.get("success_items") or j.get("failed_items")):
        return True
    return False


def main():
    os.makedirs(OUT, exist_ok=True)
    batch_max = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    batch = batch_max
    wait = int(sys.argv[2]) if len(sys.argv) > 2 else 600
    total = len(PAIRS)
    round_no = 0
    blocked_streak = 0
    net_streak = 0

    while True:
        todo = todo_list()
        if not todo:
            print("\n=== DA DU %d/%d nen ===" % (total, total), flush=True)
            return
        round_no += 1
        print("\n########## VONG %d | con thieu %d nen (da co %d) | batch=%d | %s ##########"
              % (round_no, len(todo), have_count(), batch, time.strftime("%H:%M:%S")), flush=True)

        blocked = False
        net_err = False
        i = 0
        while i < len(todo):
            chunk = todo[i:i + batch]
            reqs = [build(n) for n, _ in chunk]
            rc, j = generate(reqs, "%s_r%02d_c%02d" % (RUN, round_no, i // max(1, batch)))
            print("--- goi MiniMax (n=%d) rc=%d [%s]" % (len(reqs), rc, time.strftime("%H:%M:%S")), flush=True)
            if is_transport_error(j, rc):
                net_err = True
                print("!! LOI MANG (khong phai allowance): %s" % str(j.get("_raw", ""))[:220], flush=True)
                break
            if is_allowance_error(j):
                blocked = True
                print("!! 402 ALLOWANCE (batch %d): %s" % (batch, json.dumps(j, ensure_ascii=False)[:260]), flush=True)
                if batch > 1:
                    batch = max(1, batch // 2)
                    print("   giam batch xuong %d de dung het credit du" % batch, flush=True)
                break
            items = j.get("success_items") or []
            fail = j.get("failed_items") or []
            print("  thanh cong %d / that bai %d" % (len(items), len(fail)), flush=True)
            for it in fail[:6]:
                print("    FAIL %s" % str(it.get("error_msg", it))[:250], flush=True)
            if items or fail:
                download(items)
                blocked_streak = 0
                if items and not fail and batch < batch_max:
                    batch = batch_max
                    print("   allowance ok -> khoi phuc batch %d" % batch, flush=True)
            else:
                # khong co item nao va khong phai loi mang -> coi nhu loi tam thoi
                net_err = True
            i += batch
            time.sleep(2)
            if ONCE:
                print("   (che do once: dung sau 1 lo) con %d nen" % len(todo_list()), flush=True)
                return

        if not blocked and not net_err and not todo_list():
            print("\n=== DA DU %d/%d nen ===" % (total, total), flush=True)
            return

        left = len(todo_list())
        if blocked:
            blocked_streak += 1
            # Probe 402 khong ton credit -> thu lai som de bat duoc cua so allowance ngay
            # khi no mo (loi ~3-15 phut). Dan duong lui dan khi bi chan lau.
            step = min(wait, 180 * (2 ** min(blocked_streak - 1, 3)))
        elif net_err:
            net_streak += 1
            step = min(wait, 30 * (2 ** min(net_streak - 1, 4)))
        else:
            step = 30
        print(">>> con %d nen. CHO %d giay de allowance reset roi thu lai." % (left, step), flush=True)
        time.sleep(step)


if __name__ == "__main__":
    main()
