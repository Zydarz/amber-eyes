# Tập 54 (26/12/2026): 195 -> 301 câu. Chép giọng cũ sang mã câu mới theo (vai, lời, giọng mẫu).
import json, shutil, sys
from pathlib import Path
W=Path(__file__).resolve().parent; OLD=W/'_cu/t54_195cau_20261226'
sys.argv=[sys.argv[0],'--lang',sys.argv[1],'--phase','gen']
import generate_higgs_prod_t54 as G
new=G.build_payload_and_manifest(); src=OLD/G.AUDIO_OUT.name
man=json.loads((src/'higgs_manifest.json').read_text()); role=json.loads(G.ROLE_MAP_PATH.read_text())
idx={(m['role'],m['text']):m for m in man.values()}
G.AUDIO_OUT.mkdir(exist_ok=False); out={}
for it in new:
    m=idx.get((it['role'],it['text']))
    if m and Path(m['ref_wav']).name==Path(role[m['role']]).name:
        shutil.copyfile(src/m['file'],G.AUDIO_OUT/G.fname(it['id'])); out[it['id']]={**m,'id':it['id'],'file':G.fname(it['id']),'id_cu':m['id']}
(G.AUDIO_OUT/'higgs_manifest.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
(W/(G.AUDIO_OUT.name+'_var3')).mkdir()   # để vòng sinh lại bắt đầu từ var4 (seed mới)
print(G.LANG,'dung lai',len(out),'· sinh moi',len(new)-len(out),'· cu khong dung',len(man)-len(out))
