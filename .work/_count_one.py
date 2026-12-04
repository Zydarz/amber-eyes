# Đếm câu thoại thực tế của 1 kịch bản (dùng đúng parser chuẩn của dự án).
# usage: py -3 .work/_count_one.py <duong_dan_kichban.md>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse_kichban as pk

p = sys.argv[1]
els = pk.parse_lines(open(p, encoding='utf-8').read().splitlines())
sents = [s for e in els if e['kind'] == 'LOI' for s in e['sentences']]
roles, acts = {}, {}
for e in els:
    if e['kind'] == 'LOI':
        roles[e['role']] = roles.get(e['role'], 0) + len(e['sentences'])
for s in sents:
    a = s['id'].split('.')[0]
    acts[a] = acts.get(a, 0) + 1
print('FILE:', p)
print('TONG SO CAU:', len(sents))
print('TONG SO TU:', sum(s['words'] for s in sents))
print('THEO VAI:', roles)
print('THEO HOI:', acts)
print('SO LUOT NOI (element LOI):', sum(1 for e in els if e['kind'] == 'LOI'))
# cảnh báo câu quá dài / quá ngắn để soát chất lượng
long_s = [s for s in sents if s['words'] > 45]
if long_s:
    print('CANH BAO cau > 45 tu:', [(s['id'], s['words']) for s in long_s[:10]])
