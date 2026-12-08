import re, sys
sys.stdout.reconfigure(encoding="utf-8")
src = open("D:/TEST/Gax/amber-eyes/.work/edition.py", encoding="utf-8").read()
# locate any global EN override after the EPISODES dict
i = src.find('if EPN not in EPISODES')
print("=== region after EPISODES dict ===")
print(src[i - 100:i + 2600])
