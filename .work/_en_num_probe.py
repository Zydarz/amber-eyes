# -*- coding: utf-8 -*-
"""Xem cach Whisper ghi so/ngay o EN (TK15/TK16) + so sanh CER kieu kernel voi CER kieu moi.

Muc dich: du bao rui ro T18 EN (co ngay viet bang chu sau khi chuan hoa: "June ninth",
"twenty twenty three") — Whisper co the ghi "June 9th" / "2023" => CER lech o ca hai ve.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "kaggle_voxcpm" / "tk"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from cer_norm import cer, norm  # noqa: E402

TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"

# NUMW dung y het kernel (voxcpm_tk08_robust.py)
KERNEL_NUMW = set("""zero one two three four five six seven eight nine ten eleven twelve thirteen
fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty
ninety hundred thousand million billion first second third fourth fifth sixth seventh eighth ninth
tenth""".split())

ORDINAL_SUFFIX = re.compile(r"\d+(st|nd|rd|th)")
FULL_ORDINALS = """eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth
nineteenth twentieth thirtieth fortieth fiftieth sixtieth seventieth eightieth ninetieth
twenty first twenty second twenty third twenty fourth twenty fifth twenty sixth twenty seventh
twenty eighth twenty ninth thirty first thirty second thirty third thirtieth fortieth
first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth
fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth""".split()


def kernel_nonum(t):
    t = re.sub(r"\d+", " ", norm(t).replace("-", " "))
    return " ".join(w for w in t.split() if w not in KERNEL_NUMW)


def new_nonum(t):
    t = norm(t)
    t = ORDINAL_SUFFIX.sub(" ", t)
    t = re.sub(r"\b(st|nd|rd|th)\b", " ", t)
    ws = KERNEL_NUMW | set(FULL_ORDINALS)
    return " ".join(w for w in t.split() if w not in ws)


def cer_pair(lang, ref, hyp):
    """(raw, kernel_style, new_style)"""
    raw = cer(lang, ref, hyp)
    k = min(cer(lang, ref, hyp), cer(lang, kernel_nonum(ref), kernel_nonum(hyp)))
    n = min(cer(lang, ref, hyp), cer(lang, new_nonum(ref), new_nonum(hyp)))
    return raw, k, n


def main():
    for ep in ("15", "16"):
        f = TIK / f"BaoCao_QC_TK{ep}_3NN.json"
        rep = json.loads(f.read_text(encoding="utf-8"))
        rows = rep["langs"]["en"]["rows"]
        print(f"########## TK{ep} EN — 51 cau")
        shown = 0
        for r in rows:
            ref, hyp = r.get("text") or "", r.get("asr") or ""
            if not ref or not hyp:
                continue
            if not re.search(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|"
                             r"thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|"
                             r"thirty|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|"
                             r"eleventh|twelfth|thirteenth|fourteenth|fifteenth|sixteenth|seventeenth|"
                             r"eighteenth|nineteenth|twentieth)\b", ref.lower()):
                continue
            raw, k, n = cer_pair("en", ref, hyp)
            shown += 1
            print(f"--- {r['id']}  kernel_cer={r.get('cer')}  raw={raw:.3f} kernel_style={k:.3f} new_style={n:.3f}")
            print(f"    REF: {ref}")
            print(f"    HYP: {hyp}")
            if shown >= 12:
                break
        # thong ke tong
        worst_k = max((cer_pair('en', r['text'], r['asr'])[1] for r in rows
                       if r.get('text') and r.get('asr')), default=0)
        worst_n = max((cer_pair('en', r['text'], r['asr'])[2] for r in rows
                       if r.get('text') and r.get('asr')), default=0)
        print(f"    >> TK{ep} EN: max kernel_style={worst_k:.3f}  max new_style={worst_n:.3f} "
              f"(ngoi 12% la nguong kernel)")


if __name__ == "__main__":
    main()
