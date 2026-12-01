# -*- coding: utf-8 -*-
"""Audit ngon ngu + quy tac cho spec Tap06 v2 (VI/EN/JA).

Kiem tra:
  G1  cam dau ba cham (...)
  G3  cam xuc chi trong {neutral, sad, fearful, surprising}
  G4  speed_offset trong -0.06 .. +0.02
  G6  do lech voi master (v2 viet lai luat => BAO CAO, khong phai loi)
  V9  tu cam bao luc (VI)
  K7  so viet bang chu
  Quotes  nhay thang VI
  JA   rò chu Trung/Han
  K1/K2 khong co "can nguon"
  Text  rong / khoang trang thua / dau cau sai

usage: py -3 .work/_tk_qc_lang_t06_v2.py
"""
import json
import pathlib
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"

FILES = {
    "VI": ("Tap06", "SPEC_AUDIO_CLIP_TAP06.json", "timeline_s_t06.json"),
    "EN": ("Tap06_EN", "SPEC_AUDIO_CLIP_TAP06.json", "timeline_s_EN_t06.json"),
    "JA": ("Tap06_JA", "SPEC_AUDIO_CLIP_TAP06.json", "timeline_s_JA_t06.json"),
}

V9_VI = ["chặt xác", "phanh thây", "máu me be bét", "moi ruột", "cắt cổ", "chém chết",
         "hiếp dâm", "ấu dâm", "lột da", "rạch bụng", "siết cổ", "đâm chết"]
CONFUSING_VI = [(r"\bchuẩn đoán\b", "chẩn đoán"), (r"\bsơ xuất\b", "sơ suất"),
                (r"\bxuất sứ\b", "xuất xứ"), (r"\bvô hình chung\b", "vô hình trung"),
                (r"\btựu chung\b", "tựu trung"), (r"\bsáng lạng\b", "xán lạn"),
                (r"\bdấm lếch\b", "dấm lều"), (r"\btrắc chẳng\b", "trắc chẳng")]
# Ký tự Trung/Hán thường rò sang JA
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
KANA = re.compile(r"[\u3040-\u309f\u30a0-\u30ff]")
HANGUL = re.compile(r"[\u3131-\u318e\uac00-\ud7a3]")
# Blocklist chu Trung lay tu corpus THAT cua du an (make_ja_scripts.CN_ONLY_CHARS)
try:
    from make_ja_scripts import CN_ONLY_CHARS
except Exception:  # pragma: no cover
    CN_ONLY_CHARS = set("严乐亏仓们伟伪兽变响圆处审对导带应弃强态恶惧护样污沟现监码种级结联肃胜脏节觉议设词话语谎财质辩这针门风马驱骤鲜")
CN_WORDS = ["氛围", "气氛", "同步", "特意", "素质", "内在", "外在", "心灵", "情绪",
            "媳妇", "里面", "层面", "结局", "精髓", "束缚", "尴尬", "煎熬", "龟裂",
            "挑逗", "绽放", "狂喜", "沮丧", "体贴", "笼罩", "弥漫", "洋溢", "流淌",
            "闪烁", "苏醒", "抽搐", "狰狞", "凝重", "飘逸", "诡异", "凄凉", "悲壮",
            "豪迈", "澎湃", "压抑", "沉闷", "悦耳", "清脆", "浑厚", "沙哑", "恍惚",
            "迟疑", "狠心", "狡猾", "贪婪", "慷慨", "冷漠"]

ISSUES = []
NOTE = []


def master_map(fn):
    p = HERE / fn
    if not p.exists():
        return {}
    d = json.loads(p.read_text(encoding="utf-8-sig"))
    return {i["id"]: i["text"] for i in d["items"]}


def audit(lang):
    d, spec_fn, tl_fn = FILES[lang]
    spec = json.loads((TIK / d / spec_fn).read_text(encoding="utf-8-sig"))
    mm = master_map(tl_fn)
    print("\n=== %s (%s) ===" % (lang, d))
    n = 0
    g6_diff = []
    src_missing = []
    roles = Counter()
    for cid, c in spec["clips"].items():
        for l in c["lines"]:
            n += 1
            t = l["text"]
            lid = l["id"]
            roles[l["role"]] += 1
            if "..." in t or "…" in t:
                ISSUES.append("%s %s: G1 dau ba cham" % (lang, lid))
            if l["emotion"] not in ("neutral", "sad", "fearful", "surprising"):
                ISSUES.append("%s %s: G3 cam xuc %r" % (lang, lid, l["emotion"]))
            if not (-0.06 <= float(l["speed"]) <= 0.02):
                ISSUES.append("%s %s: G4 speed %s ngoai -0.06..+0.02" % (lang, lid, l["speed"]))
            if not t.strip():
                ISSUES.append("%s %s: text rong" % lang)
            if "  " in t:
                ISSUES.append("%s %s: co khoang trang thua" % (lang, lid))
            if re.search(r"\s[,.;:!?]", t):
                ISSUES.append("%s %s: dau cau co khoang trang truoc" % (lang, lid))
            # thieu khoang trang sau dau cau — chi flag khi ngay sau la chu/digit
            # (bo qua ".\"" / ".)" — dau nhay dong dung sau dau cham)
            if re.search(r"[,.!?;:](\w)", t):
                ISSUES.append("%s %s: thieu khoang trang sau dau cau" % (lang, lid))
            src = l["source"]
            if src in ("hook", "CTA"):
                continue
            if src not in mm:
                src_missing.append((lid, src))
            elif mm[src].strip() != t.strip():
                g6_diff.append((lid, src))
    # G6 (v2 viet lai luat) — BAO CAO
    print("  cau=%d · vai=%s" % (n, dict(roles)))
    print("  G6 viet lai (khac master): %d/%d cau" % (len(g6_diff), n))
    if g6_diff:
        print("     %s" % ", ".join("%s<-%s" % (a, b) for a, b in g6_diff[:12])
              + (" ..." if len(g6_diff) > 12 else ""))
    if src_missing:
        print("  MA NGUON KHONG TON TAI trong master: %s" % src_missing)
        NOTE.append("%s: %d ma nguon khong ton tai trong master" % (lang, len(src_missing)))
    # VI
    if lang == "VI":
        for cid, c in spec["clips"].items():
            for l in c["lines"]:
                t = l["text"]
                if t.count("“") != t.count("”"):
                    ISSUES.append("%s %s: nhay thang VI khong can bang" % (lang, l["id"]))
                low = t.lower()
                for w in V9_VI:
                    if w in low:
                        ISSUES.append("%s %s: V9 %r" % (lang, l["id"], w))
                for pat, corr in CONFUSING_VI:
                    if re.search(pat, t, re.IGNORECASE):
                        ISSUES.append("%s %s: tu de nham %r -> %r" % (lang, l["id"], pat, corr))
                # K7: so con nguyen chu
                if re.search(r"(?<![A-Za-zÀ-ỹ])\d+(?:[.,]\d+)?(?![A-Za-zÀ-ỹ])", t):
                    NOTE.append("%s %s: con so trong text (%s)" % (lang, l["id"], t))
    if lang == "JA":
        # Kanji la tu Nhat binh thuong. Blocklist chu Trung lay tu corpus THAT
        # cua du an (make_ja_scripts.CN_ONLY_CHARS) + tu khoa Trung + Hangul.
        for cid, c in spec["clips"].items():
            for l in c["lines"]:
                t = l["text"]
                la = CJK.findall(t)
                cn = sorted({ch for ch in la if ch in CN_ONLY_CHARS})
                if cn:
                    ISSUES.append("%s %s: CHU TRUNG giam thay (CN-only): %s"
                                  % (lang, l["id"], "".join(cn)))
                for w in CN_WORDS:
                    if w in t:
                        ISSUES.append("%s %s: TU TRUNG '%s' (%s)" % (lang, l["id"], w, l["source"]))
                if HANGUL.search(t):
                    ISSUES.append("%s %s: CHU HAN" % (lang, l["id"]))
                if not KANA.search(t) and not re.search(r"[A-Za-z0-9]", t):
                    ISSUES.append("%s %s: JA khong co kana hay latin" % (lang, l["id"]))
        print("  blocklist: %d chu Trung-only · %d tu Trung · kiem tra Hangul" % (len(CN_ONLY_CHARS), len(CN_WORDS)))
    return n


def main():
    print("=== AUDIT NGON NGU SPEC TAP06 v2 ===")
    total = 0
    for lang in ("VI", "EN", "JA"):
        total += audit(lang)
    print("\n" + "=" * 60)
    print("Tong cau kiem: %d" % total)
    print("LOI VI PHAM: %d" % len(ISSUES))
    for i in ISSUES:
        print("  - " + i)
    if NOTE:
        print("\nGHI CHU (%d):" % len(NOTE))
        for i in NOTE:
            print("  * " + i)
    sys.exit(1 if ISSUES else 0)


if __name__ == "__main__":
    main()
