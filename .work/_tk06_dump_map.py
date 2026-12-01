# -*- coding: utf-8 -*-
"""In bang shot -> nen -> loi thoai cho kich ban v2 Tap 06 (de soi mat khop loi H3/H19)."""
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
B = HERE.parent / "02_SAN_XUAT" / "TIKTOK"

FILES = [
    ("VI", "Tap06", "KE_HOACH_CLIP_TAP06.md"),
    ("EN", "Tap06_EN", "KE_HOACH_CLIP_TAP06_EN.md"),
    ("JA", "Tap06_JA", "KE_HOACH_CLIP_TAP06_JA.md"),
]

ROW = re.compile(r"^\|\s*`(TK\d)\.01#(\d+)`\s*\|(.*)\|\s*$")
BG = re.compile(r"`(tk06_[a-z0-9_]+)`")


def main():
    for lang, d, fn in FILES:
        t = (B / d / fn).read_text(encoding="utf-8-sig")
        print("=" * 20, lang, fn)
        for ln in t.splitlines():
            m = ROW.match(ln)
            if not m:
                continue
            rest = m.group(3)
            cells = [c.strip() for c in rest.split("|")]
            b = BG.search(rest)
            # format v2: Role | Emotion | Speed | Pause | BG | Motion | Dialogue | Source
            dial = cells[6] if len(cells) > 6 else ""
            mot = cells[5] if len(cells) > 5 else ""
            print("  %-10s %-42s %-6s %s"
                  % ("%s.01#%s" % (m.group(1), m.group(2)),
                     b.group(1) if b else "?",
                     mot,
                     dial[:90]))


if __name__ == "__main__":
    main()
