import sys, os, json
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "D:/TEST/Gax/amber-eyes"
W = os.path.join(ROOT, ".work")

# EPISODES["35"] missing keys that package.py needs:
#   thumb, thumb_bg, title, act_titles, need, hashtags (optional)
# Compare with t34/t33 to see what shape they have
import importlib
for ep in ("33", "34", "35"):
    os.environ["AE_EP"] = ep
    os.environ["AE_LANG"] = "vi"
    for m in list(sys.modules):
        if m == "edition":
            del sys.modules[m]
    import edition as ED
    e = ED.EPISODES[ep]
    print(f"=== ep{ep} ===")
    for k in ("thumb", "thumb_bg", "title", "act_titles", "need", "hashtags", "summary", "summary_vn"):
        v = e.get(k, "<THIẾU>")
        print(f"  {k:12} = {repr(v)[:150]}")
    print()
