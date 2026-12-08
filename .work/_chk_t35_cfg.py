import os, sys, json
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "D:/TEST/Gax/amber-eyes/.work")
for lang in ("vi", "en", "ja"):
    os.environ["AE_EP"] = "35"
    os.environ["AE_LANG"] = lang
    sys.modules.pop("edition", None)
    import edition as ED
    print(f"=== AE_LANG={lang} ===")
    print("  EP['intro']      =", repr(ED.EP.get("intro")))
    print("  ED.INTRO_MOV     =", ED.INTRO_MOV.name, "| exists:", ED.INTRO_MOV.exists())
    print("  EP_DIR           =", ED.EP_DIR)
    print("  PLAN             =", ED.PLAN.name, "| exists:", ED.PLAN.exists())
    print("  SCRIPT_JSON      =", ED.SCRIPT_JSON.name, "| exists:", ED.SCRIPT_JSON.exists())
    print("  MASTER           =", ED.MASTER, "| OUT_DIR:", ED.OUT_DIR)
    print("  ACTING           =", ED.ACTING.name if ED.ACTING else None, "| exists:", ED.ACTING.exists() if ED.ACTING else None)
    print("  ROLE_NAME H      =", ED.ROLE_NAME["H"])
    print("  SUB_TAG H        =", ED.SUB_TAG["H"])
    print()
