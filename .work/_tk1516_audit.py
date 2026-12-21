# -*- coding: utf-8 -*-
"""Kiem tra dac ta SPEC TikTok Tap15/Tap16 cho 3 ngon ngu (VI/EN/JA)."""
import json
import pathlib
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(__file__).resolve().parents[1]
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"


def main():
    for ep in ["15", "16"]:
        print("=" * 74)
        print("TAP", ep)
        sets = {}
        order = {}
        for lang, folder in [("vi", "Tap" + ep), ("en", "Tap" + ep + "_EN"), ("ja", "Tap" + ep + "_JA")]:
            p = TIK / folder / ("SPEC_AUDIO_CLIP_TAP" + ep + ".json")
            if not p.exists():
                print("  MISSING", p)
                continue
            d = json.loads(p.read_text(encoding="utf-8"))
            clips = sorted(d["clips"], key=lambda x: int(x[2:]))
            items = []
            roles = Counter()
            keys = set()
            for cid in clips:
                for ln in d["clips"][cid]["lines"]:
                    code = ln.get("id") or ln.get("code")
                    items.append(code)
                    roles[ln["role"]] += 1
                    keys.update(ln.keys())
            sets[lang] = set(items)
            order[lang] = items
            print("  %s: %d cau, clips=%s" % (lang.upper(), len(items), clips))
            print("      vai:", dict(roles))
            print("      khoa duoc dung:", sorted(keys))
            print("      bgm:", {c: d["clips"][c].get("bgm") for c in clips})
        if "vi" in sets:
            for lang in ("en", "ja"):
                if lang in sets:
                    same = sets["vi"] == sets[lang]
                    print("  ma cau VI vs %s: %s" % (lang.upper(), "KHOP" if same else "KHONG KHOP"))
                    if not same:
                        print("    chi VI:", sorted(sets["vi"] - sets[lang])[:25])
                        print("    chi %s:" % lang.upper(), sorted(sets[lang] - sets["vi"])[:25])
                    else:
                        # thu tu cau co giong nhau khong?
                        print("    thu tu giong nhau:", order["vi"] == order[lang])
        # vai theo clip (cho G14: canh vai lien nhau)
        print("  --- vai lien nhau theo clip ---")
        for lang, folder in [("vi", "Tap" + ep), ("en", "Tap" + ep + "_EN"), ("ja", "Tap" + ep + "_JA")]:
            p = TIK / folder / ("SPEC_AUDIO_CLIP_TAP" + ep + ".json")
            if not p.exists():
                continue
            d = json.loads(p.read_text(encoding="utf-8"))
            for cid in sorted(d["clips"], key=lambda x: int(x[2:])):
                seq = [ln["role"] for ln in d["clips"][cid]["lines"]]
                pairs = [(seq[i], seq[i + 1]) for i in range(len(seq) - 1) if seq[i] != seq[i + 1]]
                print("   %s %s: %s | doi vai lien nhau: %s" % (lang.upper(), cid, seq, pairs))


if __name__ == "__main__":
    main()
