# In cac dong MOI them vao 1 tap chuyen de 12 (so voi ban goc 93b173f).
# usage: py -3 .work/_added_lines.py <tap>
import sys, os, subprocess
REPO = 'D:/TEST/Gax/amber-eyes'
BASE = '01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu'
BASE_COMMIT = '93b173f'
ep = int(sys.argv[1])
rel = f'{BASE}/Tap{ep}/kichban_tap{ep}.md'
r = subprocess.run(['git', '-C', REPO, 'show', f'{BASE_COMMIT}:{rel}'],
                   capture_output=True, text=True, encoding='utf-8', errors='replace')
old = set(l.rstrip() for l in r.stdout.splitlines())
new = [l.rstrip() for l in open(os.path.join(REPO, rel), encoding='utf-8').read().splitlines()]
for l in new:
    if l.strip() and l.strip() != '---' and l not in old:
        print(l)
