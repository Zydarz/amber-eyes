import sys
sys.stdout.reconfigure(encoding="utf-8")
src = open("D:/TEST/Gax/amber-eyes/.work/edition.py", encoding="utf-8").read()
i = src.find('"35": {')
print(src[i:i + 3200])
