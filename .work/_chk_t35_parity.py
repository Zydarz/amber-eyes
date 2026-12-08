import json, sys, os
sys.stdout.reconfigure(encoding="utf-8")
W = "D:/TEST/Gax/amber-eyes/.work"
ids = {}
for lang, f in [("vi", "timeline_s_t35.json"), ("en", "timeline_s_EN_t35.json"), ("ja", "timeline_s_JA_t35.json")]:
    d = json.load(open(os.path.join(W, f), encoding="utf-8"))
    ids[lang] = [i["id"] for i in d["items"]]
    print(f"{lang}: {len(ids[lang])} items | first={ids[lang][0]} last={ids[lang][-1]}")
print("vi==en order:", ids["vi"] == ids["en"])
print("vi==ja order:", ids["vi"] == ids["ja"])
if ids["vi"] != ids["en"]:
    diff = [(a, b) for a, b in zip(ids["vi"], ids["en"]) if a != b][:10]
    print("  first diffs:", diff)
if ids["vi"] != ids["ja"]:
    diff = [(a, b) for a, b in zip(ids["vi"], ids["ja"]) if a != b][:10]
    print("  first diffs:", diff)

# script JSON ids per language
for lang, f in [("vi", "script_tap35.json"), ("en", "script_tap35_EN.json"), ("ja", "script_tap35_JA.json")]:
    d = json.load(open(os.path.join(W, f), encoding="utf-8"))
    sids = [s["id"] for el in d for s in (el.get("sentences") or [])]
    print(f"script {lang}: {len(sids)} sentences | matches timeline: {sids == ids[lang]}")
