"""Scan NEW Tap05 TikTok plans (VN/EN/JA) -> which vertical backgrounds are referenced,
which files exist, which are unused. Read-only."""
import re, os, json, collections

BASE = r'D:\TEST\Gax\amber-eyes\02_SAN_XUAT\TIKTOK'
BG = r'D:\TEST\Gax\amber-eyes\assets\bg'
FILES = {
    'VN': r'Tap05\KE_HOACH_CLIP_TAP05.md',
    'EN': r'Tap05_EN\KE_HOACH_CLIP_TAP05_EN.md',
    'JA': r'Tap05_JA\KE_HOACH_CLIP_TAP05_JA.md',
}

have = set(os.path.splitext(f)[0] for f in os.listdir(BG)
           if f.startswith('tk05_') and f.lower().endswith('.png'))
ref = collections.defaultdict(list)
rows_per_lang = {}
missing_row = []

for lang, rel in FILES.items():
    p = os.path.join(BASE, rel)
    t = open(p, encoding='utf-8').read()
    rows = re.findall(r'^\|\s*`?(TK\d\.\d\d#\d+)`?\s*\|(.*)$', t, re.M)
    used = []
    for sid, rest in rows:
        m = re.search(r'`(tk05_[a-z0-9_]+)`', rest)
        if m:
            ref[m.group(1)].append((lang, sid))
            used.append(m.group(1))
        else:
            missing_row.append((lang, sid, rest[:90]))
    rows_per_lang[lang] = (len(rows), len(used), len(set(used)))

print('SHOT ROWS per lang (rows, bg_refs, unique_bg):')
for k, v in rows_per_lang.items():
    print('  ', k, v)

print()
print('UNIQUE BACKGROUNDS REFERENCED:', len(ref))
print('REFERENCED BUT NO FILE:', [k for k in ref if k not in have])
print('FILE EXISTS BUT UNREFERENCED:', sorted(have - set(ref)))
print()
print('PER-BG usage (count = shot-slots across 3 langs):')
for k in sorted(ref):
    print('  %-42s %3d  %s' % (k, len(ref[k]), ref[k][:6]))
if missing_row:
    print()
    print('ROWS WITHOUT BG TOKEN:', len(missing_row))
    for r in missing_row:
        print('  ', r)
