# -*- coding: utf-8 -*-
"""Sinh nen DOC 9:16 Tap 18 con thieu bang Cloudflare Workers AI FLUX.2.

Tap 18 chi co 8/44 nen MiniMax (het credit 402 ngay 11/12) — nguoi dung chot
20/12/2026 dung Cloudflare FLUX 2 thay the. Prompt lay nguyen tu _tk_src_t18
(4 tang H21 + chong chu H26), KHONG dung anh tham chieu.

Raw: .work/tk_img_raw_t18_cf2/tk18_<ten>.jpg (CF tra co the doc hoac vuong)
Hau ky: .work/_tk_postprocess_t18_cf2.py -> assets/bg/tk18_*.png 1080x1920

usage: py -3 .work/_tk_gen_bg_t18_cf2.py [--limit N] [--only name1,name2] [--model M]
"""
import argparse
import base64
import io
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from PIL import Image  # noqa: E402

import flux_client as fc  # noqa: E402
from _tk_src_t18 import PAIRS, prompt_for  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
RAW_CF = HERE / "tk_img_raw_t18_cf2"
RAW_MM = HERE / "tk_img_raw_t18"
DST = ROOT / "assets" / "bg"

MODELS = [
    "@cf/black-forest-labs/flux-2-klein-4b",
    "@cf/black-forest-labs/flux-2-klein-9b",
]


def multipart_body(fields):
    """Dung body multipart/form-data thu cong (prompt/width/height) — API FLUX.2 bat buoc."""
    import uuid
    boundary = "----amber" + uuid.uuid4().hex
    out = b""
    for name, val in fields.items():
        out += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n"
                % (boundary, name, val)).encode("utf-8")
    out += ("--%s--\r\n" % boundary).encode("utf-8")
    return out, "multipart/form-data; boundary=%s" % boundary


def call_cf(acc, model, prompt, width=768, height=1365, timeout=300):
    url = "https://api.cloudflare.com/client/v4/accounts/%s/ai/run/%s" % (acc["id"], model)
    body, ctype = multipart_body({"prompt": prompt, "width": str(width), "height": str(height)})
    req = urllib.request.Request(
        url, data=body,
        headers={"Authorization": "Bearer %s" % acc["token"], "Content-Type": ctype}, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def generate(prompt, models):
    """Thu lan luot model, doi account khi het quota 429. FLUX.2 Klein: steps co dinh 4, multipart."""
    pool = fc.get_account_pool()
    if not pool:
        raise RuntimeError("khong co Cloudflare account nao trong pool")
    last_err = None
    for model in models:
        for att in range(len(pool)):
            acc_idx = (fc._ACTIVE_ACCOUNT_INDEX + att) % len(pool)
            acc = pool[acc_idx]
            try:
                data = call_cf(acc, model, prompt)
            except urllib.error.HTTPError as e:
                err = e.read().decode("utf-8", "replace")
                last_err = "HTTP %s %s: %s" % (e.code, model, err[:250])
                if e.code == 429 or "used up your daily" in err or "neurons" in err.lower():
                    print("  [quota] acc %d het (429) -> acc ke" % (acc_idx + 1), flush=True)
                    continue
                print("  [HTTP %s] %s: %s" % (e.code, model, err[:200]), flush=True)
                break
            except Exception as e:  # noqa: BLE001
                last_err = "ERR %s: %s" % (model, e)
                time.sleep(2)
                break
            if data.get("success") and "image" in (data.get("result") or {}):
                raw = base64.b64decode(data["result"]["image"])
                im = Image.open(io.BytesIO(raw)).convert("RGB")
                fc._ACTIVE_ACCOUNT_INDEX = acc_idx
                print("  -> OK model=%s acc=%d size=%s" % (model, acc_idx + 1, im.size), flush=True)
                return im, model
            last_err = "resp loi %s: %s" % (model, str(data)[:250])
            print("  [resp loi] %s: %s" % (model, str(data)[:200]), flush=True)
            break
    raise RuntimeError("sinh that bai moi model: %s" % last_err)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only", default="")
    ap.add_argument("--model", default="")
    args = ap.parse_args()
    models = [args.model] if args.model else MODELS
    RAW_CF.mkdir(parents=True, exist_ok=True)

    only = set(args.only.split(",")) if args.only else None
    todo = []
    for name, _ref in PAIRS:
        if only and name not in only:
            continue
        if (DST / (name + ".png")).exists():
            continue
        if (RAW_MM / (name + ".jpg")).exists():
            continue  # da co JPG MiniMax tho — hau ky, khong sinh CF
        if (RAW_CF / (name + ".jpg")).exists():
            continue
        todo.append(name)
    if args.limit:
        todo = todo[: args.limit]
    print("can sinh CF2: %d nen (model thu tu: %s)" % (len(todo), models), flush=True)

    ok = fail = 0
    for name in todo:
        print("[%d/%d] %s" % (ok + fail + 1, len(todo), name), flush=True)
        dst = RAW_CF / (name + ".jpg")
        try:
            im, model_used = generate(prompt_for(name), models)
            im.save(dst, "JPEG", quality=95)
            print("  OK %s (%s, %d KB) model=%s" % (name, im.size, os.path.getsize(dst) // 1024, model_used), flush=True)
            ok += 1
        except Exception as e:  # noqa: BLE001
            print("  FAIL %s: %s" % (name, str(e)[:300]), flush=True)
            fail += 1
            if "Quota Exhausted" in str(e) or "het" in str(e).lower():
                break
        time.sleep(1)
    print("\nXONG CF2: OK %d · FAIL %d · con thieu %d" % (ok, fail, len(todo) - ok - fail), flush=True)


if __name__ == "__main__":
    main()
