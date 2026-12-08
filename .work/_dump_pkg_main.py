import re, sys
sys.stdout.reconfigure(encoding="utf-8")
src = open("D:/TEST/Gax/amber-eyes/.work/package.py", encoding="utf-8").read()
i = src.find("def main")
if i == -1:
    i = src.rfind('if __name__')
print(src[i - 200:i + 2200])
