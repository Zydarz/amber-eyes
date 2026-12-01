# -*- coding: utf-8 -*-
import re

p = r"D:\TEST\Gax\amber-eyes\02_SAN_XUAT\TIKTOK\Tap08\KE_HOACH_CLIP_TAP08.md"
txt = open(p, encoding="utf-8").read()
print("len", len(txt), "| tk08 count", txt.count("tk08_"))

BG_RE = re.compile(r"`(tk\d+_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}\s*(TK[1-5])\b", re.M)

heads = [(m.start(), m.group(1)) for m in CLIP_RE.finditer(txt)]
print("heads:", heads)
for i, (pos, clip) in enumerate(heads):
    end = heads[i + 1][0] if i + 1 < len(heads) else len(txt)
    block = txt[pos:end]
    print(clip, "pos", pos, "len", len(block), "bgs", len(BG_RE.findall(block)),
          "shots", len(SHOT_RE.findall(block)))
    print("   head of block:", repr(block[:70]))

print("all bgs in file:", len(BG_RE.findall(txt)))
print("all shots in file:", len(SHOT_RE.findall(txt)))
