# KIEM TRA CUOI (chuyen de 12): moi tieu de vai trong 10 tap deu phai duoc parser nhan dien
# + moi tieu de vai deu co it nhat 1 cau thoai + co du N1 va N2.
import sys, os, re, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse_kichban as pk

REPO = 'D:/TEST/Gax/amber-eyes'
BASE = '01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu'
ROLES = ('HOST', 'NGƯỜI BÌNH THƯỜNG', 'ĐIỀU TRA VIÊN', 'CHUYÊN GIA TÂM LÝ')
bad = 0
for ep in range(121, 131):
    p = os.path.join(REPO, BASE, f'Tap{ep}', f'kichban_tap{ep}.md')
    lines = open(p, encoding='utf-8').read().splitlines()
    els = pk.parse_lines(lines)
    recognized = []
    act = 0
    for i, l in enumerate(lines, 1):
        s = l.strip()
        m = re.match(r'^## (?:HỒI|ACT)\s*(\d)', s)
        if m:
            act = int(m[1]); continue
        if act == 0 or not s or s == '---':
            continue
        if s.startswith('**') and 'BÌNH THƯ' in unicodedata.normalize('NFD', s).upper():
            mm = re.match(r'^\*\*(' + '|'.join(ROLES) + r')\*\*\s*(?:\*\((.*?)\)\*)?\s*:', s)
            if not mm:
                print(f'  ! Tap{ep} dong {i}: tieu de vai KHONG duoc parser nhan -> "{s[:70]}"')
                bad += 1
            else:
                recognized.append((i, mm.group(1)))
    for i, role in recognized:
        j = i
        has = False
        while j < len(lines):
            nx = lines[j].strip()
            if nx.startswith('**') and re.match(r'^\*\*(?:' + '|'.join(ROLES) + r')\*\*', nx):
                break
            if nx.startswith('## ') or nx == '---':
                break
            if nx and not nx.startswith('[') and not nx.startswith('**['):
                has = True; break
            j += 1
        if not has:
            print(f'  ! Tap{ep} dong {i}: tieu de vai RONG ({role})')
            bad += 1
    n_dirs = [e.get('direction', '') for e in els if e['kind'] == 'LOI' and e['role'] == 'N']
    has1 = any('Giọng N1' in d for d in n_dirs)
    has2 = any('Giọng N2' in d for d in n_dirs)
    sents = sum(len(e['sentences']) for e in els if e['kind'] == 'LOI')
    if not (has1 and has2):
        print(f'  ! Tap{ep}: thieu Giọng N1/N2')
        bad += 1
    print(f'Tap{ep}: {sents} cau | {len(n_dirs)} luot N | N1={has1} N2={has2}')
print('\nTONG CANH BAO:', bad)
