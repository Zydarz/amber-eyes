# Kiem tra codepoint cua tieu de vai: parser (.work/parse_kichban.py) so voi file kichban.
# usage: py -3 .work/_check_hdr.py [tap ...]
import sys, os, re, unicodedata
REPO = 'D:/TEST/Gax/amber-eyes'
BASE = '01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu'

py_src = open(os.path.join(REPO, '.work/parse_kichban.py'), encoding='utf-8').read()
m = re.search(r"'NGƯỜI BÌNH THƯỜNG'", py_src)
if m:
    lit = m.group(0)[1:-1]
    print('PARSER literal codepoints:', [f'U+{ord(c):04X}' for c in lit])
else:
    lit = None
    print('!! khong tim thay literal trong parser')

eps = [int(a) for a in sys.argv[1:]] or list(range(121, 131))
for ep in eps:
    p = os.path.join(REPO, BASE, f'Tap{ep}', f'kichban_tap{ep}.md')
    lines = open(p, encoding='utf-8').read().splitlines()
    forms = {}
    for i, l in enumerate(lines, 1):
        s = l.strip()
        if s.startswith('**') and 'BÌNH THƯ' in s:
            key = tuple(f'U+{ord(c):04X}' for c in s[:s.index('**', 2) + 2])
            forms.setdefault(key, []).append(i)
    print(f'--- Tap{ep}')
    for k, v in forms.items():
        print('   ', k, '->', len(v), 'dong', v[:8])
    if lit is not None:
        target = tuple(f'U+{ord(c):04X}' for c in lit)
        print('    khop parser:', 'YES' if target in forms else 'NO  <-- CAN SUA')
