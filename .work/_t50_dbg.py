from pathlib import Path
import json
exec(Path(__file__).with_name('_t50_align.py').read_text(encoding='utf-8'))
els=json.loads((W/'script_tap50.json').read_text(encoding='utf-8'))
n=lambda x:re.sub(r"\W","",x).lower()
old=[s['text'] for e in els for s in e.get('sentences',[])]
S=[re.sub(r'^\[[^\]]+\]\s*','',x) for x in srt_sents('Tap50',0)]
for k,(a,b) in enumerate(zip(old,S)):
    if n(a)[:12]!=n(b)[:12]: print(k,repr(S[k-1]),repr(a),'\n',repr(b)); break
