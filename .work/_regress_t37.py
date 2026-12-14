import sys, os, json
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, '.work')
import edition as ED
base = json.load(open('.work/_t37_edition_baseline.json', encoding='utf-8'))
ok = True
for ep in ['01', '26', '37']:
    d = ED.EPISODES[ep]
    cur = {k: (str(v)[:200] if not isinstance(v, (str, int, float, bool, list, dict)) else v) for k, v in d.items()}
    # normalize via json round-trip like baseline
    cur = json.loads(json.dumps(cur, ensure_ascii=False, default=str))
    old = base.get(ep, {})
    if ep in ('01', '26'):
        same = (cur == old)
        print(f"ep{ep}: {'IDENTICAL' if same else 'DIFFERS <<REGRESSION>>'}")
        if not same:
            ok = False
            for k in sorted(set(cur) | set(old)):
                if cur.get(k) != old.get(k):
                    print(f"  key {k}:\n    old={str(old.get(k))[:160]}\n    new={str(cur.get(k))[:160]}")
    else:
        added = sorted(set(cur) - set(old))
        changed = sorted(k for k in set(cur) & set(old) if cur[k] != old[k])
        print(f"ep37 added keys: {added}")
        print(f"ep37 changed keys: {changed}")
print("REGRESSION ep01/26:", "PASS" if ok else "FAIL")
