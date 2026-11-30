import re, json, statistics, math, pathlib, sys
LOG = sys.argv[1] if len(sys.argv) > 1 else ".work/prod_t30vi.log"
hdr = re.compile(r"^\s*\[(\d+)/(\d+)\]\s+([\d.]+)#(\d+)\s+\(([A-Z0-9]+)\)")
out = re.compile(r"->\s+\S+\.wav\s+\(dur:.*?F0:\s*([\d.]+)Hz")
role_f0, order, last = {}, [], None
for line in open(LOG, encoding="utf-8"):
    m = hdr.search(line)
    if m:
        last = (m.group(3), m.group(4), m.group(5))
        if m.group(3) not in order: order.append(m.group(3))
        continue
    m = out.search(line)
    if m and last:
        role_f0.setdefault(last[2], []).append((last[0], int(last[1]), float(m.group(1))))
med = {r: statistics.median([v[2] for v in l]) for r, l in role_f0.items()}
print("=== F0 median theo vai (VI, ban doc that) ===")
for r, l in sorted(role_f0.items()):
    v = [x[2] for x in l]
    print(f"  {r:3s} n={len(v):3d}  median={med[r]:7.1f}  min={min(v):7.1f}  max={max(v):7.1f}")
print("\n=== Cap vai lien ke ===")
ROLE_OF = {}
for r, l in role_f0.items():
    for el, i, f in l: ROLE_OF.setdefault(el, r)
seen=set(); bad=[]
for a, b in zip(order, order[1:]):
    ra, rb = ROLE_OF.get(a), ROLE_OF.get(b)
    if ra is None or rb is None or ra == rb: continue
    k = tuple(sorted([ra, rb]))
    if k in seen: continue
    seen.add(k)
    nc = abs(12*math.log2(med[ra]/med[rb]))
    ok = nc >= 4.0
    if not ok: bad.append((ra, rb, round(nc,2)))
    print(f"  {'OK ' if ok else 'FAIL'} {ra:3s}({med[ra]:6.1f}) <-> {rb:3s}({med[rb]:6.1f}) = {nc:5.2f} nc  [{a}->{b}]")
print("\nVI PHAM:", bad if bad else "khong co")
json.dump(med, open(f".work/_t30_role_f0_{pathlib.Path(LOG).stem}.json","w"), indent=1)
