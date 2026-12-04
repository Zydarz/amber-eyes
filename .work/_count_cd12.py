import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import parse_kichban as pk

base = '01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu'
tot = 0
for ep in range(121, 131):
    p = os.path.join(base, f'Tap{ep}', f'kichban_tap{ep}.md')
    els = pk.parse_lines(open(p, encoding='utf-8').read().splitlines())
    sents = [s for e in els if e['kind'] == 'LOI' for s in e['sentences']]
    roles = {}
    for e in els:
        if e['kind'] == 'LOI':
            roles[e['role']] = roles.get(e['role'], 0) + len(e['sentences'])
    words = sum(s['words'] for s in sents)
    acts = {}
    for s in sents:
        a = s['id'].split('.')[0]
        acts[a] = acts.get(a, 0) + 1
    tot += len(sents)
    print(f"Tap{ep}: {len(sents)} cau | {words} tu | vai {roles} | hoi {acts}")
print('TONG:', tot)
