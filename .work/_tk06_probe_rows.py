# -*- coding: utf-8 -*-
"""Probe parse bang md Tap06 v2 — tim loi 'khong co duong nao'."""
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "02_SAN_XUAT" / "TIKTOK" / "Tap06" / "KE_HOACH_CLIP_TAP06.md"

ROW_RE = re.compile(r"^\|\s*`(TK\d)\.01#(\d+)`\s*\|")
HEAD_RE = re.compile(r"^###\s*(TK\d)\s*[—–-]\s*(.+?)\s*(?:\(Part\s*\d+\))?\s*$")
CLIP_SUMMARY_RE = re.compile(r"^\|\s*\*\*(TK\d)\*\*\s*\|")

lines = P.read_text(encoding="utf-8-sig").splitlines()
n_head = n_row = n_sum = 0
for i, ln in enumerate(lines, start=1):
    if HEAD_RE.match(ln):
        n_head += 1
        print("HEAD line %d -> %s | title=%r" % (i, HEAD_RE.match(ln).group(1), HEAD_RE.match(ln).group(2)))
    if ROW_RE.match(ln):
        n_row += 1
    if CLIP_SUMMARY_RE.match(ln):
        n_sum += 1
print("head=%d row=%d summary=%d" % (n_head, n_row, n_sum))

# dong dau tien co backtick
for i, ln in enumerate(lines, start=1):
    if "TK1.01#1" in ln:
        print("first row line %d repr:" % i, repr(ln[:60]))
        print("   ROW_RE match?", bool(ROW_RE.match(ln)))
        break
