import io, re, json, sys

plan = io.open('02_SAN_XUAT/TIKTOK/Tap10/KE_HOACH_CLIP_TAP10.md', encoding='utf-8').read()
kich = io.open('01_KICH_BAN/Ho_So_Toi_Pham/Tap10/kichban_tap10_23102026.md', encoding='utf-8').read()

def norm(s):
    s = s.replace('\u201c', '"').replace('\u201d', '"').replace('\u2018', "'").replace('\u2019', "'")
    s = s.replace('\u00ab', '"').replace('\u00bb', '"')
    s = re.sub(r'\s+', ' ', s)
    return s.strip().lower()

kn = norm(kich)

# rows: | `TK1.01#1` | H | neutral | -0.02 | 0.4 s | `bg`, `mov` | text | source |
rows = []
for line in plan.splitlines():
    if not line.startswith('| `TK'):
        continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cells) < 7:
        continue
    code = cells[0].strip('`')
    bg = cells[5]
    bgn = re.findall(r'`([^`]+)`', bg)
    txt = cells[6]
    rows.append((code, bgn, txt))

print('rows parsed:', len(rows))
miss = []
for code, bgn, txt in rows:
    t = norm(txt)
    if t and t not in kn:
        miss.append((code, bgn, txt))
print('lines NOT found verbatim in current VN kichban:', len(miss))
for code, bgn, txt in miss:
    print(' -', code, bgn, '::', txt[:110])

bgs = sorted({b for _, bl, _ in rows for b in bl})
print('\ndistinct backgrounds in plan:', len(bgs))
for b in bgs:
    print('  ', b)
