# -*- coding: utf-8 -*-
"""Dựng timeline_s[_EN|_JA]_t26.json từ ASR cửa sổ (asr_words_<lang>.json) + kịch bản. --write để ghi."""
import sys, json, re, unicodedata, difflib, argparse
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; W = ROOT/".work"
ap = argparse.ArgumentParser(); ap.add_argument("--lang",default="vi"); ap.add_argument("--write",action="store_true"); A=ap.parse_args()
lang=A.lang; JA = lang=="ja"
spath = {"vi":"script_tap26.json","en":"script_tap26_EN.json","ja":"script_tap26_JA.json"}[lang]
outn = {"vi":"timeline_s_t26.json","en":"timeline_s_EN_t26.json","ja":"timeline_s_JA_t26.json"}[lang]
NMAP={"1.07":"N1","4.09":"N2"}
script=json.load(open(W/spath,encoding="utf-8"))
asr=json.load(open(W/f"_t26/asr_words_{lang}.json",encoding="utf-8")); total=asr["dur"]
def norm(s): return re.sub(r"[\W_]+","",unicodedata.normalize("NFKC",s).lower())
# --- khử trùng cửa sổ chồng
ws=asr["words"]; nwin=max(w["win"] for w in ws)+1
st={}
for w in ws: st.setdefault(w["win"],[]).append(w)
first={i:min(x["s"] for x in st[i]) for i in st}
OV=4.0; WIN=20.5
starts=[]; t=20.0
while t+WIN<total: starts.append(t); t+=WIN-OV
starts.append(max(0.0,total-WIN))
words=[]
for w in ws:
    i=w["win"]; lo=0 if i==0 else starts[i]+OV/2; hi=1e9 if i==len(starts)-1 else starts[i+1]+OV/2
    mid=(w["s"]+w["e"])/2
    if lo<=mid<hi: words.append(w)
words.sort(key=lambda x:x["s"])
# --- token ASR
btok=[];btime=[]
for w in words:
    n=norm(w["w"])
    if not n: continue
    if JA:
        for k,ch in enumerate(n):
            f0=k/len(n);f1=(k+1)/len(n); btok.append(ch); btime.append((w["s"]+f0*(w["e"]-w["s"]),w["s"]+f1*(w["e"]-w["s"])))
    else:
        btok.append(n); btime.append((w["s"],w["e"]))
# --- token kịch bản
sents=[]
for e in script:
    for s in e.get("sentences") or []:
        role = NMAP.get(e["id"],e["role"]) if e["role"]=="N" else e["role"]
        sents.append((s["id"],e["id"],e["act"],role,s["text"]))
atok=[];owner=[]
for k,(sid,eid,act,role,text) in enumerate(sents):
    if JA: toks=list(norm(text))
    else: toks=[norm(x) for x in re.split(r"\s+",unicodedata.normalize("NFKC",text)) if norm(x)]
    for x in toks: atok.append(x); owner.append(k)
print(lang,"câu",len(sents),"token kịch bản",len(atok),"token ASR",len(btok),flush=True)
sm=difflib.SequenceMatcher(None,atok,btok,autojunk=False)
tm=[None]*len(atok)
for a,b,n in sm.get_matching_blocks():
    for j in range(n): tm[a+j]=btime[b+j]
# nội suy token chưa khớp
idx=[i for i,x in enumerate(tm) if x]
print("token khớp",len(idx),f"{100*len(idx)/len(atok):.1f}%")
import bisect
def tt(i,which):
    if tm[i]: return tm[i][which]
    p=bisect.bisect_left(idx,i); lo=idx[p-1] if p>0 else None; hi=idx[p] if p<len(idx) else None
    if lo is None: return tm[hi][0]-(hi-i)*0.3
    if hi is None: return tm[lo][1]+(i-lo)*0.3
    f=(i-lo)/(hi-lo); return tm[lo][1]+f*(tm[hi][0]-tm[lo][1])
items=[];pos=0;cnt={}
for k in range(len(sents)):
    rng=[i for i,o in enumerate(owner) if o==k] if False else None
for k,o in enumerate(owner): cnt.setdefault(o,[]).append(k)
prev=22.41
for k,(sid,eid,act,role,text) in enumerate(sents):
    r=cnt[k]; s0=tt(r[0],0); e0=tt(r[-1],1); cov=sum(1 for i in r if tm[i])/len(r)
    items.append({"id":sid,"element":eid,"act":act,"role":role,"start":round(s0,3),"end":round(e0,3),"text":text,"cov":round(cov,2)})
if items[0]["start"]<22.8: items[0]["start"]=23.0
# làm mượt: tăng dần, không chồng
for i,it in enumerate(items):
    lo=items[i-1]["end"]+0.05 if i else 22.41
    if it["start"]<lo: it["start"]=round(lo,3)
    if it["end"]<it["start"]+0.5: it["end"]=round(it["start"]+0.5,3)
low=[(it["id"],it["cov"]) for it in items if it["cov"]<0.6]
print("câu cov<0.6:",len(low),low[:30]); 
gaps=[b["start"]-a["end"] for a,b in zip(items,items[1:])]
print("câu đầu",items[0]["start"],"câu cuối end",items[-1]["end"],"total",round(total,3),"gap min/med/max",round(min(gaps),2),round(sorted(gaps)[len(gaps)//2],2),round(max(gaps),2))
acts={};markers=[{"type":"INTRO","start":0.0,"end":22.41}]
for it in items: acts.setdefault(str(it["act"]),[it["start"],it["end"]])[1]=it["end"]
for a,(s,e) in acts.items():
    if a!="1": markers.append({"type":"ACT","act":int(a),"start":round(s-2.0,3),"end":round(s,3)})
tl={"total":round(total,3),"intro":22.41,"items":[{k:v for k,v in it.items() if k!="cov"} for it in items],"markers":markers,"acts":list(acts.items())}
json.dump(tl,open(W/f"_t26/{outn}.cand","w",encoding="utf-8"),ensure_ascii=False,indent=1)
if A.write:
    dst=W/outn
    if dst.exists(): sys.exit("đã tồn tại")
    json.dump(tl,open(dst,"w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1); print("ghi",dst)
