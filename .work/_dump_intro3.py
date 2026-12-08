import re, sys
sys.stdout.reconfigure(encoding="utf-8")
src = open("D:/TEST/Gax/amber-eyes/.work/edition.py", encoding="utf-8").read()
# find each episode block and whether it declares "intro"
for m in re.finditer(r'\n    "(\d+)": \{', src):
    ep = m.group(1)
    start = m.end()
    nxt = src.find('\n    "', start)
    block = src[start: nxt if nxt != -1 else start + 4000]
    has_intro = re.search(r'"intro":\s*([^,\n]+)', block)
    if ep in {f"{i:02d}" for i in range(26, 40)}:
        print(f"ep{ep}: intro = {has_intro.group(1).strip() if has_intro else 'NONE -> default intro_kenh.mov'}")
print()
# global EN override?
for m in re.finditer(r'intro_kenh_EN', src):
    line_no = src[: m.start()].count("\n") + 1
    print("intro_kenh_EN at line", line_no, ":", src[m.start() - 60: m.start() + 50].replace("\n", " | "))
