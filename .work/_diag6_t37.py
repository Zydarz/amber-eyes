import json, sys, os
sys.stdout.reconfigure(encoding='utf-8')
def load(n):
    return json.load(open(f'.work/{n}',encoding='utf-8'))
vi=load('script_tap37.json'); en=load('script_tap37_EN.json'); ja=load('script_tap37_JA.json')
def by_id(d):
    return {e['id']:e for e in d}
V,E,J=by_id(vi),by_id(en),by_id(ja)
print("element | VI | EN | JA   (only differing)")
for eid in V:
    c=(len(V[eid].get('sentences',[])), len(E.get(eid,{}).get('sentences',[])), len(J.get(eid,{}).get('sentences',[])))
    if len(set(c))>1:
        print(eid, c, "role", V[eid].get('role'))
print("\n--- differing elements detail ---")
for eid in V:
    cv=len(V[eid].get('sentences',[])); ce=len(E.get(eid,{}).get('sentences',[])); cj=len(J.get(eid,{}).get('sentences',[]))
    if cv!=ce or cv!=cj:
        print(f"\n### {eid} VI={cv} EN={ce} JA={cj} role={V[eid].get('role')}")
        for i,s in enumerate(V[eid]['sentences'],1):
            print(f" VI#{i} ({s['words']}w): {s['text'][:160]}")
        for i,s in enumerate(E[eid]['sentences'],1):
            print(f" EN#{i} ({s['words']}w): {s['text'][:160]}")
        for i,s in enumerate(J[eid]['sentences'],1):
            print(f" JA#{i}: {s['text'][:120]}")

print("\n--- stale EN timeline texts for differing elements ---")
tl=json.load(open('.work/timeline_s_EN_t37.json',encoding='utf-8'))
for eid in ['1.05','3.02','3.04','3.05','5.05']:
    items=[i for i in tl['items'] if i['element']==eid]
    print(eid, len(items))
    for i in items:
        print(f"  {i['id']} [{i['start']}-{i['end']}] {i['text'][:130]}")

print("\n--- edition ep26 vs ep37 JA keys ---")
for ep in ['26','37']:
    pass
