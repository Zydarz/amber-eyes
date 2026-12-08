import os, sys
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "D:/TEST/Gax/amber-eyes/.work")
for ep in ("33", "34", "35", "36"):
    os.environ["AE_EP"] = ep
    os.environ["AE_LANG"] = "en"
    sys.modules.pop("edition", None)
    import edition as ED
    print(f"ep{ep}: EP['intro'] = {ED.EP.get('intro')!r}  -> INTRO_MOV = {ED.INTRO_MOV.name} exists={ED.INTRO_MOV.exists()}")
