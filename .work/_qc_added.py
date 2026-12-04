# QC CHỈ các dòng MỚI THÊM (so với git HEAD) của kịch bản Chuyên đề 12.
# usage: py -3 .work/_qc_added.py [tap ...]
import sys, os, re, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import parse_kichban as pk

BASE = '01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu'
ROLES = ('HOST', 'NGƯỜI BÌNH THƯỜNG', 'ĐIỀU TRA VIÊN', 'CHUYÊN GIA TÂM LÝ')
SENSITIVE = ['sát hại', 'giết', 'máu me', 'thi thể', 'xác chết', 'đâm', 'chém', 'hành hạ',
             'tra tấn', 'cắt xẻ', 'hiếp dâm', 'ấu dâm', 'tình dục']
SYMBOLS = ['%', '$', '€']

eps = [int(a) for a in sys.argv[1:]] or list(range(121, 131))
for ep in eps:
    rel = os.path.join(BASE, f'Tap{ep}', f'kichban_tap{ep}.md').replace('\\', '/')
    r = subprocess.run(['git', 'diff', '--unified=0', '--', rel],
                       capture_output=True, text=True, encoding='utf-8')
    added = [l[1:] for l in r.stdout.splitlines()
             if l.startswith('+') and not l.startswith('+++')]
    removed = [l[1:] for l in r.stdout.splitlines()
               if l.startswith('-') and not l.startswith('---')]
    print(f'=== Tap{ep}: +{len(added)} dong moi | -{len(removed)} dong bi xoa')
    if removed:
        print('   !! CO DONG BI XOA (khong duoc xoa):')
        for x in removed[:10]:
            print('      -', x[:90])
    bad = 0
    # phat hien tieu de vai khong co cau nao phia sau (luot noi rong)
    src = open(rel, encoding='utf-8').read().splitlines()
    for i, ln in enumerate(src):
        if re.match(r'^\*\*(?:' + '|'.join(ROLES) + r')\*\*\s*(?:\*\(.*?\)\*)?\s*:', ln.strip()):
            j = i + 1
            has = False
            while j < len(src):
                nx = src[j].strip()
                if nx.startswith('**') and re.match(r'^\*\*(?:' + '|'.join(ROLES) + r')\*\*', nx):
                    break
                if nx.startswith('## ') or nx == '---':
                    break
                if nx and not nx.startswith('[') and not nx.startswith('**['):
                    has = True
                    break
                j += 1
            if not has:
                print('   ! LUOT NOI RONG (tieu de vai khong co cau):', ln.strip()[:80]); bad += 1
    for t in added:
        s = t.strip()
        if not s or s == '---':
            continue
        m = re.match(r'^\*\*(' + '|'.join(ROLES) + r')\*\*\s*(?:\*\((.*?)\)\*)?\s*:', s)
        if m:
            if m.group(1) == 'NGƯỜI BÌNH THƯỜNG' and not re.search(r'Giọng N[12]', m.group(2) or ''):
                print('   ! thieu "Giọng N1/N2":', s[:80]); bad += 1
            continue
        if s.startswith('## ') or s.startswith('[') or s.startswith('**['):
            continue
        body = re.sub(r'^\*\s+', '', s)
        body = re.sub(r'^\d+\.\s+', '', body).replace('**', '').replace('*', '').strip().strip('"“”').strip()
        if not body:
            continue
        if not re.search(r'[.!?…]$', body):
            print('   ! khong ket thuc bang dau ket cau:', body[:80]); bad += 1
        if len(re.split(pk.LATIN_SPLIT, body)) > 1:
            print('   ! nhieu cau trong 1 dong:', body[:80]); bad += 1
        if "'" in body:
            print('   ! dau nhay don:', body[:80]); bad += 1
        low = body.lower()
        for w in SENSITIVE:
            if w in low:
                print(f'   ! tu nhay cam "{w}":', body[:80]); bad += 1
        for sym in SYMBOLS:
            if sym in body:
                print(f'   ! ky hieu "{sym}":', body[:80]); bad += 1
    if bad == 0:
        print('   OK: cac dong moi dat dinh dang')
