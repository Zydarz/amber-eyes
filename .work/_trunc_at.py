import sys
p, marker = sys.argv[1], sys.argv[2]
lines = open(p, encoding='utf-8').read().split('\n')
idx = None
for i, l in enumerate(lines):
    if marker in l:
        idx = i
        break
if idx is None:
    raise SystemExit('marker not found')
out = '\n'.join(lines[:idx + 1]).rstrip() + '\n'
open(p, 'w', encoding='utf-8', newline='\n').write(out)
print('kept lines', idx + 1, 'of', len(lines))
