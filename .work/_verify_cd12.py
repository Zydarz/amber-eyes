# Đối chiếu kịch bản Chuyên đề 12 với BẢN GỐC trước khi bổ sung câu.
# - Đếm câu (parser chuẩn) bản gốc vs bản hiện tại
# - Kiểm tra mọi dòng của bản gốc còn tồn tại trong bản hiện tại (không mất dòng)
# - QC định dạng các dòng mới
# usage: py -3 .work/_verify_cd12.py [tap ...]
import sys, os, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse_kichban as pk

REPO = 'D:/TEST/Gax/amber-eyes'
BASE = '01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu'
BASE_COMMIT = '93b173f'   # commit cuối trước khi bổ sung câu (bản gốc 200/201 câu)
ROLES = ('HOST', 'NGƯỜI BÌNH THƯỜNG', 'ĐIỀU TRA VIÊN', 'CHUYÊN GIA TÂM LÝ')
SENSITIVE = ['sát hại', 'giết', 'máu me', 'thi thể', 'xác chết', 'đâm', 'chém',
             'hành hạ', 'tra tấn', 'cắt xẻ', 'hiếp dâm', 'ấu dâm', 'tình dục']

def git_show(rev, path):
    r = subprocess.run(['git', '-C', REPO, 'show', f'{rev}:{path}'],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout if r.returncode == 0 else None

def count(src):
    els = pk.parse_lines(src.splitlines())
    return sum(len(e['sentences']) for e in els if e['kind'] == 'LOI')

eps = [int(a) for a in sys.argv[1:]] or list(range(121, 131))
for ep in eps:
    rel = f'{BASE}/Tap{ep}/kichban_tap{ep}.md'
    new_src = open(os.path.join(REPO, rel), encoding='utf-8').read()
    old_src = git_show(BASE_COMMIT, rel)
    if old_src is None:
        print(f'=== Tap{ep}: KHONG DOC DUOC BAN GOC tu {BASE_COMMIT}')
        continue
    old_lines = [l.rstrip() for l in old_src.splitlines() if l.strip() and l.strip() != '---']
    new_lines = [l.rstrip() for l in new_src.splitlines()]
    new_set = set(new_lines)
    missing = [l for l in old_lines if l not in new_set]
    old_n, new_n = count(old_src), count(new_src)
    # dong moi = dong khong ton tai trong ban goc
    old_set = set(old_lines)
    added = [l for l in new_lines if l.strip() and l.strip() not in old_set]
    print(f'=== Tap{ep}: {old_n} -> {new_n} cau (+{new_n-old_n}) | dong goc bi mat/thay doi: {len(missing)} | dong moi (theo noi dung): {len(added)}')
    if missing:
        for m in missing[:8]:
            print('   ! DONG GOC KHONG CON NGUYEN VEN:', m[:95])
    # QC dong moi
    bad = 0
    for l in added:
        s = l.strip()
        if s.startswith('## ') or s == '---':
            continue
        m = re.match(r'^\*\*(' + '|'.join(ROLES) + r')\*\*\s*(?:\*\((.*?)\)\*)?\s*:', s)
        if m:
            if m.group(1) == 'NGƯỜI BÌNH THƯỜNG' and not re.search(r'Giọng N[12]', m.group(2) or ''):
                print('   ! thieu Giọng N1/N2:', s[:80]); bad += 1
            continue
        if s.startswith('[') or s.startswith('**['):
            continue
        body = re.sub(r'^\*\s+', '', s).replace('**', '').replace('*', '').strip().strip('"“”').strip()
        if not body:
            continue
        if not re.search(r'[.!?…]$', body):
            print('   ! khong ket thuc bang dau ket cau:', body[:85]); bad += 1
        if len(re.split(pk.LATIN_SPLIT, body)) > 1:
            print('   ! nhieu cau trong 1 dong:', body[:85]); bad += 1
        if "'" in body:
            print('   ! dau nhay don:', body[:85]); bad += 1
        low = body.lower()
        for w in SENSITIVE:
            if w in low:
                print(f'   ! tu nhay cam "{w}":', body[:85]); bad += 1
        for sym in ('%', '$', '€'):
            if sym in body:
                print(f'   ! ky hieu "{sym}":', body[:85]); bad += 1
    print('   QC dong moi:', 'OK 0 canh bao' if bad == 0 else f'{bad} canh bao')
