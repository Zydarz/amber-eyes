import json
from pathlib import Path

P = Path(r"D:/TEST/Gax/amber-eyes/provenance.json")
txt = P.read_text(encoding="utf-8")
data = json.loads(txt)
rb = json.dumps(data, indent=1, ensure_ascii=False)
orig = txt.rstrip("\n")
print("len orig", len(orig), "len rebuilt", len(rb))
for i in range(min(len(orig), len(rb))):
    if orig[i] != rb[i]:
        print("khác nhau tại", i)
        print("ORIG :", repr(orig[max(0, i - 120):i + 120]))
        print("NEW  :", repr(rb[max(0, i - 120):i + 120]))
        break
else:
    print("tiền tố giống nhau; độ dài khác")
    print("ORIG tail:", repr(orig[-200:]))
    print("NEW  tail:", repr(rb[-200:]))
