import json, io, os, re, glob

root = r"D:/TEST/Gax/amber-eyes"
pj = os.path.join(root, "provenance.json")
data = json.load(io.open(pj, encoding="utf-8"))

if isinstance(data, dict):
    # maybe {"entries":[...]} or {"files":[...]}
    for k in ("entries", "files", "items", "provenance", "records"):
        if k in data and isinstance(data[k], list):
            data = data[k]
            break
    else:
        # dict of filename -> entry
        data = [dict(v, file=k) if isinstance(v, dict) else {"file": k, "prompt": v} for k, v in data.items()]

tk = [e for e in data if "tk10_" in str(e.get("file", ""))]
print("total entries:", len(data), "| tk10 entries:", len(tk))

out = {}
for e in tk:
    f = str(e.get("file", ""))
    name = os.path.basename(f)
    key = re.sub(r"^tk10_", "", os.path.splitext(name)[0])
    p = e.get("prompt") or e.get("prompt_en") or e.get("prompt_used") or ""
    out[key] = {
        "file": f,
        "date": e.get("date") or e.get("created") or e.get("timestamp"),
        "tool": e.get("tool") or e.get("model") or e.get("engine"),
        "prompt": p,
        "keys": sorted(e.keys()),
    }

io.open(os.path.join(root, ".work/tk10_prompts.json"), "w", encoding="utf-8").write(
    json.dumps(out, ensure_ascii=False, indent=1))

# report
for k in sorted(out):
    v = out[k]
    sc = ""
    m = re.search(r"Scene content:\s*(.*?)\.\s*The ", v["prompt"], re.S)
    if m:
        sc = " ".join(m.group(1).split())
    print("\n==", k, "| len(prompt)=", len(v["prompt"]), "| date=", v["date"], "| tool=", v["tool"])
    print("   scene:", sc[:260])
    print("   keys:", v["keys"])

# mtimes of local files
print("\n--- local files ---")
bgdir = os.path.join(root, "assets/bg")
for p in sorted(glob.glob(os.path.join(bgdir, "tk10_*.png"))):
    st = os.stat(p)
    print(os.path.basename(p), "size=", st.st_size, "mtime=", __import__("time").strftime("%Y-%m-%d %H:%M", __import__("time").localtime(st.st_mtime)))
