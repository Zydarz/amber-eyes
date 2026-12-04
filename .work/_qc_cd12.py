# QC kịch bản Chuyên đề 12 (tập 121-130): đếm câu chuẩn + soát định dạng + từ nhạy cảm.
# usage: py -3 .work/_qc_cd12.py [tap ...]   (không tham số = cả 10 tập)
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse_kichban as pk

BASE = '01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu'
ROLES = ('HOST', 'NGƯỜI BÌNH THƯỜNG', 'ĐIỀU TRA VIÊN', 'CHUYÊN GIA TÂM LÝ')
SENSITIVE = ['sát hại', 'giết', 'máu me', 'thi thể', 'xác chết', 'đâm', 'chém', 'hành hạ',
             'tra tấn', 'cắt xẻ', 'máu', 'quan hệ tình dục', 'hiếp', 'ấu dâm']
SYMBOLS = ['%', 'km', '$', '€']

eps = [int(a) for a in sys.argv[1:]] or list(range(121, 131))
fail = []
for ep in eps:
    p = os.path.join(BASE, f'Tap{ep}', f'kichban_tap{ep}.md')
    src = open(p, encoding='utf-8').read().splitlines()
    els = pk.parse_lines(src)
    sents = [s for e in els if e['kind'] == 'LOI' for s in e['sentences']]
    roles = {}
    for e in els:
        if e['kind'] == 'LOI':
            roles[e['role']] = roles.get(e['role'], 0) + len(e['sentences'])
    issues = []
    if len(sents) < 220:
        issues.append(f'CHUA DU CAU: {len(sents)} < 220')
    act = 0
    cur = None
    for i, line in enumerate(src, 1):
        s = line.strip()
        m = re.match(r'^## (?:HỒI|ACT)\s*(\d)', s)
        if m:
            act = int(m[1]); cur = None; continue
        if act == 0 or not s or s == '---':
            continue
        m = re.match(r'^\*\*(' + '|'.join(ROLES) + r')\*\*\s*(?:\*\((.*?)\)\*)?\s*:', s)
        if m:
            cur = m[1]
            if cur == 'NGƯỜI BÌNH THƯỜNG' and not re.search(r'Giọng N[12]', m.group(2) or ''):
                issues.append(f'dong {i}: vai NGƯỜI BÌNH THƯỜNG thieu "Giọng N1/N2"')
            continue
        if s.startswith('**[') or s.startswith('['):
            continue
        if cur is None:
            continue
        t = re.sub(r'^\*\s+', '', s)
        t = re.sub(r'^\d+\.\s+', '', t)
        t = t.replace('**', '').replace('*', '').strip().strip('"“”').strip()
        if not t:
            continue
        if not re.search(r'[.!?…]$', t):
            issues.append(f'dong {i}: khong ket thuc bang dau ket cau -> "{t[:60]}"')
        # dong sinh nhieu hon 1 cau
        n = len(re.split(pk.LATIN_SPLIT, t))
        if n > 1:
            issues.append(f'dong {i}: {n} cau trong 1 dong -> "{t[:60]}"')
        if "'" in t:
            issues.append(f'dong {i}: co dau nhay don -> "{t[:60]}"')
        low = t.lower()
        for w in SENSITIVE:
            if w in low:
                issues.append(f'dong {i}: tu nhay cam "{w}"')
        for sym in SYMBOLS:
            if sym in t:
                issues.append(f'dong {i}: ky hieu "{sym}" (K7)')
    print(f'=== Tap{ep}: {len(sents)} cau | tu {sum(s["words"] for s in sents)} | vai {roles}')
    if issues:
        for x in issues[:25]:
            print('   !', x)
        if len(issues) > 25:
            print(f'   ... va {len(issues)-25} canh bao khac')
    else:
        print('   OK: khong co canh bao')
    if len(sents) < 220:
        fail.append(ep)
print('\nTONG:', sum(1 for _ in []))
print('TRUOT (duoi 220 cau):', fail if fail else 'khong')
