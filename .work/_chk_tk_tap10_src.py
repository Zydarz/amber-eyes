import io, re, json

K = '01_KICH_BAN/Ho_So_Toi_Pham/Tap10/kichban_tap10_23102026.md'
J = '.work/script_tap10.json'

kich = io.open(K, encoding='utf-8').read()
js = json.load(io.open(J, encoding='utf-8'))

def norm(s):
    s = s.replace('\u201c', '"').replace('\u201d', '"').replace('\u2018', "'").replace('\u2019', "'")
    return re.sub(r'\s+', ' ', s).strip().lower()

# --- index script_tap10.json: element id -> list of sentence texts
id2sent = {}
for el in js:
    eid = el.get('id')
    t = el.get('text', '')
    if eid and t:
        sents = [norm(x) for x in re.split(r'(?<=[.!?…])\s+', t) if x.strip()]
        id2sent[eid] = sents
print('script_tap10.json elements with text:', len(id2sent))

# --- plan rows
plan = io.open('02_SAN_XUAT/TIKTOK/Tap10/KE_HOACH_CLIP_TAP10.md', encoding='utf-8').read()
rows = []
for line in plan.splitlines():
    if not line.startswith('| `TK'):
        continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    if len(cells) < 8:
        continue
    rows.append({'code': cells[0].strip('`'), 'bg': cells[5].strip('`'),
                 'text': cells[6].strip(), 'src': cells[7].strip('`')})

def expand(src):
    # "1.06#2" -> element 1.06 sentence 2 ; "1.10#3-4" -> 3..4 ; "2.08#6-7"
    m = re.match(r'^([\d.]+)#(\d+)(?:-(\d+))?$', src)
    if not m:
        return None
    el, a, b = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2))
    return el, a, b

ok = miss = unresolved = 0
details = []
for r in rows:
    e = expand(r['src'])
    if not e:
        unresolved += 1
        details.append(('UNPARSED-SRC', r['code'], r['src']))
        continue
    el, a, b = e
    sents = id2sent.get(el)
    if not sents:
        unresolved += 1
        details.append(('NO-ELEMENT', r['code'], r['src']))
        continue
    seg = ' '.join(sents[a-1:b]) if a-1 < len(sents) else ''
    t = norm(r['text'])
    # token overlap
    tw = set(re.findall(r'[a-z0-9à-ỹ]+', t))
    sw = set(re.findall(r'[a-z0-9à-ỹ]+', seg))
    cov = (len(tw & sw) / len(tw)) if tw else 0
    if cov >= 0.75:
        ok += 1
    else:
        miss += 1
        details.append(('MISMATCH cov=%.2f' % cov, r['code'], r['src'], t[:70], seg[:90]))

print('\nplan rows:', len(rows))
print('  source resolves + >=75%% overlap:', ok)
print('  MISMATCH:', miss)
print('  unresolved src:', unresolved)
for d in details:
    print('   ', d)
