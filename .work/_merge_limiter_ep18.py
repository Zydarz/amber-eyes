import json, pathlib
p = pathlib.Path(r'.work/tk_video/limiter_measure.json')
new = json.loads(p.read_text(encoding='utf-8'))
old = json.loads(pathlib.Path(r'.work/_cu/tk18_limiter_backup/limiter_measure_before_ep18.json').read_text(encoding='utf-8'))
merged = old + [r for r in new if r.get('ep') == '18']
seen = {}
for r in merged:
    seen[(r['ep'], r['lang'], r['clip'])] = r
out = list(seen.values())
out.sort(key=lambda r: (r['ep'], r['lang'], r['clip']))
p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
print('old', len(old), 'merged', len(out), 'ep18', sum(1 for r in out if r['ep']=='18'))
