# -*- coding: utf-8 -*-
"""Doi token nen TikTok Tap 08: t8_* (anh 16:9 goc) -> tk08_* (anh doc 9:16).

Ly do: TikTok dung nhen DUNG 9:16 (1080x1920); `t8_*` la bo nen 16:9 cho video
YouTube Tap 08. Khong the de trung ten voi `t8_*` trong assets/bg/ (se ghi de
nen YouTube) => nen TikTok phai co tien to `tk08_` nhu tk01..tk07, tk54.

Ghi 6 file: 3 KE_HOACH_CLIP (md) + 3 SPEC_AUDIO_CLIP (json). Script chay lai duoc
(idempotent) — token da doi thi khong doi lai.

Backup ve .work/_cu/tk08_patch_<ngay>/ truoc khi ghi (L5).
"""
import json
import pathlib
import re
import shutil
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
sys.path.insert(0, str(HERE))
from _tk_src_t08 import PAIRS  # noqa: E402

# nen doc 9:16 <- token 16:9 goc
TOK = {n.replace("tk08_", "t8_"): n for n, _ in PAIRS}

TARGETS = [
    ("Tap08", "KE_HOACH_CLIP_TAP08.md", "md"),
    ("Tap08_EN", "KE_HOACH_CLIP_TAP08_EN.md", "md"),
    ("Tap08_JA", "KE_HOACH_CLIP_TAP08_JA.md", "md"),
    ("Tap08", "SPEC_AUDIO_CLIP_TAP08.json", "json"),
    ("Tap08_EN", "SPEC_AUDIO_CLIP_TAP08.json", "json"),
    ("Tap08_JA", "SPEC_AUDIO_CLIP_TAP08.json", "json"),
]


def patch_md(p):
    txt = p.read_text(encoding="utf-8-sig")
    out = []
    n = 0
    for line in txt.splitlines(keepends=True):
        for old, new in TOK.items():
            pat = re.compile(r"(?<![\w])" + re.escape(old) + r"\b")
            if pat.search(line):
                line = pat.sub(new, line)
                n += 1
        out.append(line)
    p.write_text("".join(out), encoding="utf-8")
    return n


def patch_json(p):
    spec = json.loads(p.read_text(encoding="utf-8-sig"))
    n = 0
    for c in spec["clips"].values():
        for ln in c["lines"]:
            new = TOK.get(ln["bg"], ln["bg"])
            if new != ln["bg"]:
                ln["bg"] = new
                n += 1
    p.write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
    return n


def main():
    bak = HERE / "_cu" / ("tk08_patch_%s" % time.strftime("%Y%m%d_%H%M"))
    bak.mkdir(parents=True, exist_ok=True)

    for d, fn, kind in TARGETS:
        p = TIK / d / fn
        if not p.exists():
            print("MISSING", p)
            continue
        shutil.copy2(p, bak / ("%s__%s" % (d, fn)))
        n = patch_md(p) if kind == "md" else patch_json(p)
        print("%-34s -> %d dong doi token" % (d + "/" + fn, n))

    print("\nbackup:", bak)

    left = 0
    for d, fn, _ in TARGETS:
        p = TIK / d / fn
        left += len(re.findall(r"(?<![\w])t8_[a-z0-9_]+", p.read_text(encoding="utf-8-sig")))
    print("token t8_* con lai:", left)

    # danh sach nen dung trong tung file sau khi doi
    for d, fn, kind in TARGETS:
        p = TIK / d / fn
        if kind == "json":
            spec = json.loads(p.read_text(encoding="utf-8-sig"))
            bgs = sorted({ln["bg"] for c in spec["clips"].values() for ln in c["lines"]})
        else:
            bgs = sorted(set(re.findall(r"(?<![\w])(tk08_[a-z0-9_]+)", p.read_text(encoding="utf-8-sig"))))
        miss = [b for b in bgs if not (ROOT / "assets" / "bg" / (b + ".png")).exists()]
        print("%-34s %2d nen · thieu file: %s" % (d + "/" + fn, len(bgs), miss if miss else "khong co"))


if __name__ == "__main__":
    main()
