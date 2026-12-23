# -*- coding: utf-8 -*-
"""Kiem tra dac ta SPEC TikTok Tap17/Tap18 cho 3 ngon ngu (VI/EN/JA).

Doi chieu: ma cau + thu tu + vai + pause_after + doi vai lien nhau (G14).
"""
import json
import pathlib
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(__file__).resolve().parents[1]
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"


def main():
    for ep in ["17", "18"]:
        print("=" * 78)
        print("TAP", ep)
        sets, order, pause = {}, {}, {}
        for lang, folder in [("vi", "Tap" + ep), ("en", "Tap" + ep + "_EN"), ("ja", "Tap" + ep + "_JA")]:
            p = TIK / folder / ("SPEC_AUDIO_CLIP_TAP" + ep + ".json")
            if not p.exists():
                print("  MISSING", p)
                continue
            d = json.loads(p.read_text(encoding="utf-8"))
            clips = sorted(d["clips"], key=lambda x: int(x[2:]))
            items, roles, keys = [], Counter(), set()
            for cid in clips:
                for ln in d["clips"][cid]["lines"]:
                    code = ln.get("id") or ln.get("code")
                    items.append(code)
                    roles[ln["role"]] += 1
                    keys.update(ln.keys())
            sets[lang] = set(items)
            order[lang] = items
            pause[lang] = {c: [l.get("pause_after", l.get("pause_after_s")) for l in d["clips"][c]["lines"]]
                           for c in clips}
            print("  %s: %d cau, clips=%s" % (lang.upper(), len(items), clips))
            print("      vai:", dict(roles))
            print("      khoa duoc dung:", sorted(keys))
            print("      bgm:", {c: d["clips"][c].get("bgm") for c in clips})
            print("      emotion:", dict(Counter(l.get("emotion") for c in clips
                                                 for l in d["clips"][c]["lines"])))
        for lang in ("en", "ja"):
            if lang not in sets:
                continue
            same = sets["vi"] == sets[lang]
            print("  ma cau VI vs %s: %s" % (lang.upper(), "KHOP" if same else "KHONG KHOP"))
            if not same:
                print("    chi VI:", sorted(sets["vi"] - sets[lang])[:25])
                print("    chi %s:" % lang.upper(), sorted(sets[lang] - sets["vi"])[:25])
            else:
                print("    thu tu giong nhau:", order["vi"] == order[lang])
                print("    pause_after giong nhau:", pause["vi"] == pause[lang])
                if pause["vi"] != pause[lang]:
                    for c in pause["vi"]:
                        if pause["vi"][c] != pause[lang][c]:
                            print("      %s: VI=%s  %s=%s" % (c, pause["vi"][c], lang.upper(), pause[lang][c]))
        # --- doi vai lien nhau theo clip (G14) ---
        print("  --- vai lien nhau theo clip ---")
        for lang, folder in [("vi", "Tap" + ep), ("en", "Tap" + ep + "_EN"), ("ja", "Tap" + ep + "_JA")]:
            p = TIK / folder / ("SPEC_AUDIO_CLIP_TAP" + ep + ".json")
            if not p.exists():
                continue
            d = json.loads(p.read_text(encoding="utf-8"))
            for cid in sorted(d["clips"], key=lambda x: int(x[2:])):
                seq = [ln["role"] for ln in d["clips"][cid]["lines"]]
                pairs = [(seq[i], seq[i + 1]) for i in range(len(seq) - 1) if seq[i] != seq[i + 1]]
                print("   %s %s: %s | doi vai lien nhau: %s" % (lang.upper(), cid, "".join(seq), pairs))


if __name__ == "__main__":
    main()
