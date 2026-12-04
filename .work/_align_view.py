import importlib.util,json,re,glob,sys
spec=importlib.util.spec_from_file_location("pk",".work/parse_kichban.py");pk=importlib.util.module_from_spec(spec);spec.loader.exec_module(pk)
def sf(n): return sorted(f for f in glob.glob(f"01_KICH_BAN/Ho_So_Toi_Pham/Tap{n:02d}/kichban_tap{n:02d}_*.md") if not re.search(r"_cu|_EN|_JA|_KO|backup",f))[-1]
n=int(sys.argv[1]); src=sys.argv[2] if len(sys.argv)>2 else f".work/bg_jobs_tap{n}.json"
els=pk.parse_file(sf(n))
S=[(s["id"],(s.get("text") or s.get("vi") or "")) for e in els for s in (e.get("sentences") or [])]
J=json.load(open(src,encoding="utf-8"))
cnt=[len([c for c in re.split(r"[,;\s]+",str(x["sentences"])) if c]) for x in J]
print("sentences",len(S),"jobs",len(J),"sum n",sum(cnt))
i=0
for k,x in enumerate(J):
    c=cnt[k]
    first=S[i][0] if i<len(S) else "-"
    txt=S[i][1][:64] if i<len(S) else ""
    print(f"{k:3d} n={c} {first:8s} | {x['name'][4:40]:36s} | {x['desc'][:42]:42s} | {txt}")
    i+=c
