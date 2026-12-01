# -*- coding: utf-8 -*-
"""Sinh LAI 1 nen: tk06_gas_station_neon_midnight — cho khop loi TK3.01#2.

Ly do: script v2 gan nen nay cho cau "Hai xe canh sat dan su lien tuc bam sat
xe Oldsmobile cua Gacy tu sang som den nua dem" — ban sinh truoc khong co XE nao
=> H3/H19 (nen phai phan anh dung noi dung cau).
Ban moi: xe sedan 1970 cua Gacy + hai xe canh sat o dua, xe Gacy la noi bat mau.

Van giu: khong bien so, khong hieu xe, khong chu (H26).

usage: py -3 .work/_tk_regen_gas_station.py
"""
import io
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tk_src_t06_v2 import STYLE, FRAME, NEG  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_img_raw_t06_v2")
MT = shutil.which("mcode-tools") or "mcode-tools"
NAME = "tk06_gas_station_neon_midnight"
REF = os.path.join(HERE, "tk06_refs", "t6_gas_station_neon_midnight.jpg")

PROMPT = STYLE + (
    "Recompose the SAME scene of Picture 1 from a DIFFERENT camera angle: a LOW camera position on the "
    "wet empty forecourt looking up along the underside of the fuel canopy, the cold fluorescent tubes and "
    "the bare support columns in frame, the wet asphalt with sharp reflections in the foreground, thick fog "
    "and dead trees around. "
    "A single dark 1970s American sedan of the period is stopped at one of the fuel pumps, seen from the "
    "SIDE and slightly BEHIND so that its license plate, its door panel, its grille and any badge or emblem "
    "are completely out of view and cannot be seen; the car body is plain dark paint with no markings of any "
    "kind. "
    "Farther back along the road, a second vehicle is barely visible in the fog, reduced to a faint pair of "
    "red tail-light glows with no detail, no plate and no lettering. "
    "The camera must be framed so that the roof fascia of the canopy is completely out of view and no "
    "overhead sign or lettering can appear anywhere in the image. "
    "Keep the same ink linework, palette, lighting direction and level of detail as Picture 1. "
    "Build a full-bleed vertical 9:16 composition, no letterboxing, no black bars, no borders, no frame. "
    "Keep the upper third and the lower third as quiet, dark, low-contrast shadow areas where captions "
    "can be overlaid. "
) + NEG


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


def main():
    rc, j = run_json([MT, "upload_temp_url", REF], timeout=600)
    url = j.get("temp_url") or j.get("url")
    if not url:
        raise SystemExit("upload fail: %s" % json.dumps(j, ensure_ascii=False)[:300])
    print("upload ok")

    req = {"requests": [{
        "prompt": PROMPT,
        "reference_images": [{"url": url, "mime_type": "image/jpeg"}],
        "aspect_ratio": "9:16",
        "area": "2K",
        "n": 1,
        "output_format": "jpeg",
        "output_file": NAME,
    }]}
    af = os.path.join(HERE, "_tk_img_req_t06_v2_gas.json")
    rf = os.path.join(HERE, "_tk_img_receipt_t06_v2_gas.json")
    with io.open(af, "w", encoding="utf-8", newline="\n") as f:
        json.dump(req, f, ensure_ascii=False, indent=1)
    rc, j = run_json([MT, "connector", "call", "connector__matrix__generate_image",
                      "--args-file", af], timeout=1800)
    with io.open(rf, "w", encoding="utf-8", newline="\n") as f:
        json.dump(j, f, ensure_ascii=False, indent=1)
    print(json.dumps(j, ensure_ascii=False)[:600])
    items = j.get("success_items") or []
    if not items:
        raise SystemExit("sinh that bai")

    dst = os.path.join(OUT, NAME + ".jpg")
    if os.path.exists(dst):
        os.remove(dst)
    for it in items:
        node = it.get("node_id")
        rc2, out, err = sh([MT, "get_asset_url", node], timeout=300)
        txt = (out or "").strip() or (err or "").strip()
        i = txt.find("{")
        d = json.loads(txt[i:]) if i >= 0 else {}
        dl = d.get("download_url") or d.get("url")
        with urllib.request.urlopen(dl, timeout=300) as r, open(dst, "wb") as f:
            shutil.copyfileobj(r, f)
        print("tai xong %s  %d bytes  node=%s" % (dst, os.path.getsize(dst), node))


if __name__ == "__main__":
    main()
