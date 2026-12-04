import importlib.util,json,re,glob,sys
spec=importlib.util.spec_from_file_location("pk",".work/parse_kichban.py");pk=importlib.util.module_from_spec(spec);spec.loader.exec_module(pk)
def sf(n): return sorted(f for f in glob.glob(f"01_KICH_BAN/Ho_So_Toi_Pham/Tap{n:02d}/kichban_tap{n:02d}_*.md") if not re.search(r"_cu|_EN|_JA|_KO|backup",f))[-1]
n=int(sys.argv[1]); only=sys.argv[2:] 
els=pk.parse_file(sf(n))
j=json.load(open(f".work/bg_jobs_tap{n}.json",encoding="utf-8"))
sent={}
for e in els:
    for s in (e.get("sentences") or []): sent[s["id"]]=(e["id"],s.get("text") or s.get("vi") or str(s))
codes=list(sent)
cover={}
for x in j:
    for c in re.split(r"[,;\s]+",str(x["sentences"])):
        if c: cover.setdefault(c,[]).append(x["name"])
for e in els:
    if only and e["id"] not in only: continue
    print("=== ELEMENT",e["id"])
    for s in (e.get("sentences") or []):
        print(f'  S {s["id"]}: {(sent[s["id"]][1])[:110]} -> {cover.get(s["id"],"CHUA PHU")}')
    for x in j:
        ids=[c for c in re.split(r"[,;\s]+",str(x["sentences"])) if c]
        if any(c.split("#")[0]==e["id"] or c==e["id"] for c in ids):
            print(f'  J {x["name"]} [{x["sentences"]}] {x["desc"][:70]}')
