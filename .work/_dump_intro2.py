import os, sys, subprocess
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "D:/TEST/Gax/amber-eyes/.work")

ROOT = "D:/TEST/Gax/amber-eyes"
for ep in ("26", "28", "29", "33", "34", "35"):
    for lang in ("vi", "en", "ja"):
        os.environ["AE_EP"] = ep
        os.environ["AE_LANG"] = lang
        for m in list(sys.modules):
            if m == "edition":
                del sys.modules[m]
        import edition as ED
        intro = ED.INTRO_MOV
        print(f"ep{ep} {lang}: intro={intro.name} exists={intro.exists()}  cardA_lang_hint={ED.CARD_A[0][:40] if isinstance(ED.CARD_A,(list,tuple)) else str(ED.CARD_A)[:40]!r}")
    print()
