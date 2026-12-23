# -*- coding: utf-8 -*-
"""Kiem tra: cer_norm chua chuan hoa SO tieng Anh -> cau co ngay/so bi flag oan.

So sanh 2 phien ban tren BAO CAO DA CONG BO (TK15/TK16):
  - ban cu (cer_norm.py hien tai): EN chi bo digit, KHONG bo chu so (nine/ninth/twenty...)
  - ban moi: bo ca digit+ordinal suffix (9th) VA chu so (nine/ninth/twenty/...) o ca hai ve
    => doi chieu "ASR viet khac" (artifact) dung nhu kernel (kernel bo ca chu so NUMW).

Tien de: chay tu .work/
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE / "kaggle_voxcpm" / "tk"))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from cer_norm import cer, cer_norm, norm  # noqa: E402

TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"

# --- chu so tieng Anh (dong bo voi NUMW cua kernel) + ordinal ---
NUMW = set("""zero one two three four five six seven eight nine ten eleven twelve thirteen
fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty
ninety hundred thousand million billion first second third fourth fifth sixth seventh eighth ninth
tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth
twentieth thirtieth fortieth fiftieth sixtieth seventieth eightieth ninetieth hundredth thousandth
twenty first twenty second twenty third twenty fourth twenty fifth twenty sixth twenty seventh
twenty eighth twenty ninth thirtieth fortieth fiftieth sixtieth seventieth eightieth ninetieth
one two three four five six seven eight nine ten""".split())


def en_nonum(t):
    """Bo digit (+ ordinal suffix) va chu so o ca hai ve."""
    t = norm(t)
    t = re.sub(r"\d+(st|nd|rd|th)?", " ", t)
    t = re.sub(r"\b(st|nd|rd|th)\b", " ", t)
    return " ".join(w for w in t.split() if w not in NUMW)


def cer_norm_new_en(lang, ref, hyp):
    if lang != "en":
        return cer_norm(lang, ref, hyp)
    return min(cer(lang, ref, hyp), cer(lang, en_nonum(ref), en_nonum(hyp)))


def classify(lang, ref, hyp, raw):
    """(artifact, can_nghe) theo logic qc.py."""
    cn = cer_norm_new_en(lang, ref, hyp)
    artifact = bool(raw is not None and raw > 0.12 and cn <= 0.12)
    return cn, artifact


def main():
    for ep in ("15", "16"):
        f = TIK / f"BaoCao_QC_TK{ep}_3NN.json"
        if not f.exists():
            print(f"[TK{ep}] thieu {f}")
            continue
        rep = json.loads(f.read_text(encoding="utf-8"))
        d = rep["langs"].get("en")
        if not d:
            continue
        rows = d["rows"]
        changed = []
        for r in rows:
            ref, hyp, raw = r.get("text"), r.get("asr"), r.get("cer")
            if not ref or not hyp:
                continue
            old_cn = r.get("cer_norm")
            new_cn, art = classify("en", ref, hyp, raw)
            old_art = bool(r.get("asr_artifact"))
            old_real = (r.get("status") in ("FLAG", "FAIL")) and not old_art
            new_real = (r.get("status") in ("FLAG", "FAIL")) and not art
            if old_real != new_real or (old_cn is not None and abs(old_cn - new_cn) > 1e-9):
                changed.append((r["id"], r.get("status"), raw, old_cn, new_cn, old_real, new_real))
        print(f"=== TK{ep} EN: {len(rows)} cau, {d['flag']} FLAG, {d.get('flag_real')} that, "
              f"{d.get('asr_artifact')} artifact, {d.get('cer_over_th')} CER>12%")
        print(f"    thay doi (cer_norm/phan loai): {len(changed)}")
        for c in changed[:25]:
            print("      %-12s %-5s cer=%-8s old_cn=%-8s new_cn=%-8s old_real=%-5s new_real=%-5s" % (
                c[0], c[1], c[2], c[3], round(c[4], 4) if c[4] is not None else None, c[5], c[6]))
        # dong thoi kiem doan so: bao cao co bao nhieu cau EN co chu so
        n_num = sum(1 for r in rows if re.search(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|"
                                                 r"eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|"
                                                 r"eighteen|nineteen|twenty|thirty|first|second|third)\b",
                                                 (r.get("text") or "").lower()))
        print(f"    cau EN co chu so trong loi doc: {n_num}")


if __name__ == "__main__":
    main()
