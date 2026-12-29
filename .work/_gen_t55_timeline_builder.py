# -*- coding: utf-8 -*-
src = open(".work/_t53_build_timeline.py", encoding="utf-8").read()
src = src.replace("Tập 53 (25/12/2026)", "Tập 55 (28/12/2026)")
src = src.replace("_t53_build_timeline.py", "_t55_build_timeline.py")
src = src.replace("Tap53", "Tap55").replace("tap53", "tap55").replace("_t53", "_t55")
src = src.replace('N_ELEMENT = {"1.07": "N1", "4.05": "N2"}',
                  'N_ELEMENT = {"3.05": "N1", "4.05": "N2"}')
open(".work/_t55_build_timeline.py", "w", encoding="utf-8", newline="").write(src)
print("OK")
