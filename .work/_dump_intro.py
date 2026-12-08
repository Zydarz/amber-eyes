import sys, os
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "D:/TEST/Gax/amber-eyes/.work")
os.environ["AE_EP"] = "34"
import edition as ED
print("t34 intro key:", ED.EPISODES["34"].get("intro"))
print("t33 intro key:", ED.EPISODES["33"].get("intro"))
print("t35 intro key:", ED.EPISODES["35"].get("intro"))
print("t32 intro key:", ED.EPISODES["32"].get("intro"))
print("t31 intro key:", ED.EPISODES["31"].get("intro"))
print()
print("brand assets present for t31..t35:")
for n in (31, 32, 33, 34, 35):
    for suf in ("", "_EN", "_JA"):
        name = f"intro_kenh{suf}_t{n}.mov"
        p = os.path.join("D:/TEST/Gax/amber-eyes/assets/brand", name)
        print(f"  {name:28} {'OK' if os.path.exists(p) else 'MISSING'}")
