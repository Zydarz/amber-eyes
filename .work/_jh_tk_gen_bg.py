# -*- coding: utf-8 -*-
"""Sinh 64 nen DOC 9:16 cho 8 clip TikTok "Tin Nong Jensen Huang" bang MiniMax image-generation.

Input : .work/bg_jobs_jh_tk.json  (64 job, moi job 1 prompt_full 4 tang + ratio 9:16)
Output: .work/tk_img_raw_jh_tk/<name>.jpg  (2K -> 1080x1920)

Prompt: dung nguyen `prompt_full` trong job file (da kiem soat H22: khong chu, khong nguoi that,
        khong logo, 9:16 full-bleed).

MiniMax tra loi 402 khi het plan allowance:
  "the plan allowance cannot cover this image generation and credit auto-consumption
   is turned off on this account; tell the user to turn on credit auto-consumption in
   Settings > Usage & model > Credits, or wait for the plan allowance to reset"

=> Vong lap: thu -> gap 402 -> nghi -> thu lai. KHONG chuyen sang engine khac
   (memory: user chi dung Cloudflare/MiniMax, khong tu doi engine).
   => neu user lam noi "dung", script dung ngay.

usage: py -3 .work/_jh_tk_gen_bg.py [batch_size] [wait_sec] [max_rounds]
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

ROOT = r"D:/TEST/Gax/amber-eyes"
HERE = os.path.join(ROOT, ".work")
JOBS = os.path.join(HERE, "bg_jobs_jh_tk.json")
OUT = os.path.join(HERE, "tk_img_raw_jh_tk")
MANIFEST = os.path.join(HERE, "_jh_tk_bg_manifest.json")
MT = shutil.which("mcode-tools") or "mcode-tools"
AREA = os.environ.get("JH_AREA", "2K")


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


def load_jobs():
    with io.open(JOBS, "r", encoding="utf-8") as f:
        return json.load(f)


def _valid_image(path):
    """File JPG doc duoc (PIL load) — file 0 byte / truncated loai ngay."""
    try:
        from PIL import Image
        with Image.open(path) as im:
            im.load()
        return True
    except Exception:  # noqa: BLE001
        return False


def local_path(name):
    for ext in (".jpg", ".png"):
        p = os.path.join(OUT, name + ext)
        if os.path.exists(p) and _valid_image(p):
            return p
    return None


def todo_list(jobs):
    out = []
    for j in jobs:
        if local_path(j["name"]) is None:
            out.append(j)
    return out


def have_count(jobs):
    return sum(1 for j in jobs if local_path(j["name"]) is not None)


def build(job):
    return {
        "prompt": job["prompt_full"],
        "aspect_ratio": "9:16",
        "area": AREA,
        "n": 1,
        "output_format": "jpeg",
        "output_file": job["name"],
    }


def generate(reqs, tag):
    af = os.path.join(HERE, "_jh_tk_img_req_%s.json" % tag)
    rf = os.path.join(HERE, "_jh_tk_img_receipt_%s.json" % tag)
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
    """Tai anh tu node_id. Retry + verify PIL.load() truoc khi giu.
    File truncated -> tai lai tu CUNG node_id (khong sinh lai anh)."""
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


def save_manifest(jobs):
    man = {}
    if os.path.exists(MANIFEST):
        try:
            with io.open(MANIFEST, "r", encoding="utf-8") as f:
                man = json.load(f)
        except Exception:  # noqa: BLE001
            man = {}
    for j in jobs:
        p = local_path(j["name"])
        if p:
            man[j["name"]] = {
                "path": p.replace("\\", "/"),
                "shots": j.get("shots"),
                "sentences": j.get("sentences"),
                "desc": j.get("desc"),
                "prompt_full": j.get("prompt_full"),
            }
    with io.open(MANIFEST, "w", encoding="utf-8", newline="\n") as f:
        json.dump(man, f, ensure_ascii=False, indent=1)
    return man


def main():
    os.makedirs(OUT, exist_ok=True)
    batch = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    wait = int(sys.argv[2]) if len(sys.argv) > 2 else 600
    max_rounds = int(sys.argv[3]) if len(sys.argv) > 3 else 20

    jobs = load_jobs()
    total = len(jobs)
    print("Tong %d nen 9:16 can sinh (da co: %d)" % (total, have_count(jobs)), flush=True)

    round_no = 0
    while round_no < max_rounds:
        todo = todo_list(jobs)
        if not todo:
            print("\n=== DA DU %d/%d nen ===" % (total, total), flush=True)
            save_manifest(jobs)
            return
        round_no += 1
        print("\n########## VONG %d | con thieu %d nen (da co %d) | %s ##########"
              % (round_no, len(todo), have_count(jobs), time.strftime("%H:%M:%S")), flush=True)

        blocked = False
        for i in range(0, len(todo), batch):
            chunk = todo[i:i + batch]
            reqs = [build(j) for j in chunk]
            rc, j = generate(reqs, "r%02d_c%02d" % (round_no, i // batch))
            print("--- goi MiniMax (n=%d) rc=%d [%s]" % (len(reqs), rc, time.strftime("%H:%M:%S")), flush=True)
            # PHẢI tai success_items TRƯỚC khi check 402: batch có thể thành công một phần
            # (vd 3/5 ok, 2/5 gap allowance) — bo qua se mat anh da sinh tren Drive.
            items = j.get("success_items") or []
            fail = j.get("failed_items") or []
            print("  thanh cong %d / that bai %d" % (len(items), len(fail)), flush=True)
            for it in fail[:8]:
                print("    FAIL %s" % str(it.get("error_msg", it))[:200], flush=True)
            if items:
                download(items)
                save_manifest(jobs)
            if is_allowance_error(j):
                blocked = True
                print("!! 402 ALLOWANCE: %s" % json.dumps(j, ensure_ascii=False)[:400], flush=True)
                break
            time.sleep(2)

        if blocked:
            left = len(todo_list(jobs))
            print(">>> gap 402 allowance. Con %d nen. CHO %d giay de allowance reset roi thu lai." % (left, wait), flush=True)
            save_manifest(jobs)
            time.sleep(wait)
            continue

        if not todo_list(jobs):
            print("\n=== DA DU %d/%d nen ===" % (total, total), flush=True)
            save_manifest(jobs)
            return

    print("\n=== het so vong, con %d nen ===" % len(todo_list(jobs)), flush=True)
    save_manifest(jobs)


if __name__ == "__main__":
    main()
