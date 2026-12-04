import importlib.util,json,glob,re,sys
spec=importlib.util.spec_from_file_location("pk",".work/parse_kichban.py");pk=importlib.util.module_from_spec(spec);spec.loader.exec_module(pk)
f=sorted(g for g in glob.glob("01_KICH_BAN/Ho_So_Toi_Pham/Tap64/kichban_tap64_*.md") if not re.search(r"_cu|_EN|_JA|_KO|backup",g))[-1]
act=sys.argv[1]
els=[e for e in pk.parse_file(f) if e["id"].startswith(act+".")]
J=json.load(open(".work/_cu/bg_jobs_old_20261204/bg_jobs_tap64.json",encoding="utf-8"))
print("JOBS")
for k,x in enumerate([x for x in J if str(x["sentences"]).startswith(act+".")]):
    print(f' J{k:02d} {x["name"][4:]:62s} | {x["desc"][:75]}')
print("SENTENCES")
for e in els:
    for s in (e.get("sentences") or []):
        print(f' {s["id"]:8s} {(s.get("text") or s.get("vi") or "")[:105]}')
