# Liệt kê chính xác các dòng gốc đã bị SỬA (không phải thêm mới) trong 1 tập chuyên đề 12.
# usage: py -3 .work/_diff_lines.py <tap>
import sys, os, subprocess
REPO = 'D:/TEST/Gax/amber-eyes'
BASE = '01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu'
BASE_COMMIT = '93b173f'
ep = int(sys.argv[1])
rel = f'{BASE}/Tap{ep}/kichban_tap{ep}.md'
r = subprocess.run(['git', '-C', REPO, 'show', f'{BASE_COMMIT}:{rel}'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace')
old = [l.rstrip() for l in r.stdout.splitlines()]
new = [l.rstrip() for l in open(os.path.join(REPO, rel), encoding='utf-8').read().splitlines()]
oldset = set(old)
print(f'--- Tap{ep}: dong goc bi thay doi (khong con nguyen ven) ---')
for l in old:
    if l.strip() and l.strip() != '---' and l not in set(new):
        # tim dong moi tuong ung (cung vi tri gan nhat)
        cand = [x for x in new if x.strip() and x.strip() != '---' and x not in oldset
                and x.strip().replace('"', '').replace(' ', '')[:40] == l.strip().replace('"', '').replace(' ', '')[:40]]
        print('OLD :', l)
        for c in cand[:2]:
            print('NEW :', c)
        if not cand:
            print('NEW : <<khong tim thay dong tuong ung>>')
        print()
