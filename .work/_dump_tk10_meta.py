import json, io, os, re

root = r"D:/TEST/Gax/amber-eyes"
data = json.load(io.open(os.path.join(root, "provenance.json"), encoding="utf-8"))

tk = [e for e in data if "tk10_" in str(e.get("file", ""))]
print("### FULL ENTRY 1 (blue_dodge_van_approaching)")
for e in tk:
    if "blue_dodge" in e.get("file", ""):
        for k, v in e.items():
            if k == "prompt":
                print(f"  {k}: <{len(v)} chars>")
            else:
                print(f"  {k}: {v!r}")

print("\n### 4 prompts with different sentence shape")
for key in ("church_pastor_confession_shadow", "janice_hooker_moral_turmoil",
            "the_company_shadow_syndicate", "window_sniper_paranoia_shadow"):
    for e in tk:
        if key in str(e.get("file", "")):
            p = e["prompt"]
            i = p.find("Scene content")
            print("\n----", key)
            print(p[i:i + 700] if i >= 0 else p[:700])

print("\n### tail of every prompt: check vertical clause + negatives + blank clause presence")
for e in sorted(tk, key=lambda x: x.get("file", "")):
    p = e["prompt"]
    has_blank = "completely blank and unmarked with no writing at all" in p or "completely blank" in p
    has_vert = "vertical 9:16" in p
    has_neg = "no watermark" in p and "no facial features" in p
    has_sil = "silhouette" in p or "no visible eyes" in p
    print(f"{os.path.basename(e['file']):55s} blank={has_blank} vert={has_vert} neg={has_neg} sil={has_sil} len={len(p)}")

print("\n### duplicates check: any file appearing >1 time with tk10 prefix?")
from collections import Counter
c = Counter(e.get("file") for e in tk)
print([k for k, v in c.items() if v > 1])
print("sample file value:", tk[0].get("file"))

# how many entries share the same 'file' across whole provenance (example of re-generation pattern)
print("\n### entries whose file startswith assets/bg/t10_ (16:9 originals, deleted)")
n = len([e for e in data if "t10_" in str(e.get("file", ""))])
print("count:", n)
print("example:", [e.get("file") for e in data if "t10_" in str(e.get("file", ""))][:5])
