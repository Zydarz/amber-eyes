# -*- coding: utf-8 -*-
"""Cong sau khi SUA kich ban da co mapping anh (H27/H28): ma cau phai giu nguyen so voi ban sao luu.
python .work/qc_sua_kichban.py <thu_muc_ban_luu> 53 54 ... [--diff]   (exit 1 = TRUOT)
--diff: in tung cau da doi (cu -> moi) kem ten anh dang gan cho cau do."""
import glob, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
W = Path(__file__).resolve().parent; sys.path.insert(0, str(W))
import parse_kichban as P
K = W.parent / '01_KICH_BAN' / 'Ho_So_Toi_Pham'
diff = '--diff' in sys.argv
B, *eps = [a for a in sys.argv[1:] if a != '--diff']
def load(p):
    r = {}
    for e in P.parse_file(str(p)):
        for s in e.get('sentences') or []: r[s['id']] = (e.get('role') or e.get('type'), s['text'])
    return r
bad = 0
for ep in eps:
    jobs = {}
    jp = W / f'bg_jobs_tap{ep}.json'
    if jp.exists():
        for j in json.load(open(jp, encoding='utf-8')):
            for c in re.split(r'[,;\s]+', str(j.get('sentences', ''))): jobs.setdefault(c, j.get('desc') or j['name'])
    ids = {}
    for L in ('', '_EN', '_JA'):
        for f in sorted(glob.glob(str(K / f'Tap{ep}{L}' / 'kichban*.md'))):
            if re.search('_cu|backup', f): continue
            o = Path(B) / f'Tap{ep}{L}' / Path(f).name
            a, b = load(o), load(f); ids[L or '_VI'] = set(b)
            ch = [k for k in b if k in a and a[k][1] != b[k][1]]
            err = []
            if list(a) != list(b): err.append(f'ma cau doi: mat {sorted(set(a)-set(b))[:8]} them {sorted(set(b)-set(a))[:8]}')
            if any(a[k][0] != b[k][0] for k in b if k in a): err.append('vai cua cau bi doi')
            lg = [k for k in ch if len(b[k][1]) > 1.6 * max(len(a[k][1]), 60)]
            print(f'Tap{ep}{L or "_VI"}: {len(b)} cau, sua {len(ch)}', 'TRUOT ' + '; '.join(err) if err else 'DAT', f'| cau dai hon 1,6 lan: {lg}' if lg else '')
            bad += bool(err)
            if diff:
                for k in ch: print(f'  {k} [{jobs.get(k, "-")[:90]}]\n    - {a[k][1]}\n    + {b[k][1]}')
    for L in ('_EN', '_JA'):
        if L in ids and ids[L] != ids['_VI']: print(f'  (canh bao) Tap{ep}{L} lech ma cau voi VI: {len(ids[L]^ids["_VI"])}')
sys.exit(1 if bad else 0)
