"""Tập 54 mở rộng lần 2 (29/12/2026): dựng script_tap54{,_EN,_JA}.json, đổi mã câu cũ→mới (sfx, acting, summary),
tts_manifest + timeline ƯỚC LƯỢNG (chỉ để _lien_mach_t54.py chia đoạn / _ghep đặt mốc hồi; timeline thật do _ghep đo).
VI: gộp câu như bản cũ (186 lượt) — câu mới để riêng. Bản cũ: .work/_cu/t54_truoc_mo_rong_lan2_29122026/work/"""
import json, os, re, subprocess, sys
from pathlib import Path
W = Path(__file__).resolve().parent; R = W.parent; B = W / '_cu/t54_truoc_mo_rong_lan2_29122026/work'; K = R / '01_KICH_BAN/Ho_So_Toi_Pham'
rj = lambda p: json.loads(Path(p).read_text(encoding='utf-8')); wj = lambda p, o: Path(p).write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding='utf-8')
SRC = {'': next((K / 'Tap54').glob('kichban_tap54_*.md')), '_EN': K / 'Tap54_EN/kichban_tap54_EN.md', '_JA': K / 'Tap54_JA/kichban_tap54_JA.md'}
for s, md in SRC.items():
    subprocess.run([sys.executable, str(W / 'parse_kichban.py'), str(md), str(W / f'script_tap54{s}.json')], check=True, stdout=subprocess.DEVNULL)
sents = lambda sc: [x for e in sc if e['kind'] == 'LOI' for x in e['sentences']]
# 1) bảng mã cũ→mới theo lời EN (bản cũ EN có 301 câu riêng lẻ)
oe, ne = sents(rj(B / 'script_tap54_EN.json')), sents(rj(W / 'script_tap54_EN.json'))
nt = {}
for x in ne: nt.setdefault(x['text'], []).append(x['id'])
MAP = {}
for x in oe:
    c = nt[x['text']]; assert len(c) == 1, x; MAP[x['id']] = c[0]
assert len(MAP) == 301 and len(set(MAP.values())) == 301
print('đổi mã:', sum(a != b for a, b in MAP.items()), 'câu cũ đổi mã')
# 2) VI gộp như cũ
old_vi = {x['text'] for x in sents(rj(B / 'script_tap54.json'))}
sc = rj(W / 'script_tap54.json'); n = 0
for e in sc:
    if e['kind'] != 'LOI': continue
    S = e['sentences']; out = []; i = 0
    while i < len(S):
        for k in (3, 2, 1):
            t = ' '.join(x['text'] for x in S[i:i + k])
            if k == 1 or (i + k <= len(S) and t in old_vi):
                out.append({**S[i], 'text': t, 'words': sum(x.get('words', 0) for x in S[i:i + k])}); i += k; break
    e['sentences'] = out; n += len(out)
wj(W / 'script_tap54.json', sc); print('VI lượt đọc:', n)
# 3) sfx / acting / edition summary
def m(i): return MAP.get(i, i)
sf = rj(W / 'sfx_tap54.json')
sf['cues'] = [[m(c[0])] + c[1:] for c in sf['cues']]; sf['ambience'] = [[m(a[0]), m(a[1])] + a[2:] for a in sf['ambience']]
wj(W / 'sfx_tap54.json', sf)
for s in ('', '_EN', '_JA'):
    p = W / f'acting_tap54{s}.json'
    if p.exists():
        a = rj(p); a = {k: ({m(i): v for i, v in a[k].items()} if isinstance(a[k], dict) and k.startswith('_pause') else a[k]) for k in a}; wj(p, a)
ed = (W / 'edition.py').read_text(encoding='utf-8'); last = sents(sc)[-1]['id']
ed2 = ed.replace('"summary": ("1.02#1", "5.09#6"),\n        "thumb": (("DIAO AIQING"', f'"summary": ("1.02#1", "{m("5.09#6")}"),\n        "thumb": (("DIAO AIQING"', 1)
assert ed2 != ed or m("5.09#6") == "5.09#6"; (W / 'edition.py').write_text(ed2, encoding='utf-8')
print('summary cuối:', m('5.09#6'), '· câu cuối script:', last)
# 4) manifest + timeline ước lượng (từng ngôn ngữ, tiến trình con để edition nạp đúng AE_LANG)
CODE = r'''
import json, sys; sys.path.insert(0, ".work")
import edition as ED, tts_sentences as TS
mi = TS.plan_items(); suf = {"vi": "", "en": "_EN", "ja": "_JA"}[sys.argv[1]]
for x in mi: x["file"] = "s" + x["id"].replace(".", "_").replace("#", "_") + ".wav"
open(f".work/tts_manifest{suf}_t54.json", "w", encoding="utf-8").write(json.dumps(mi, ensure_ascii=False, indent=1))
rate = {"vi": 16.5, "en": 17.0, "ja": 6.5}[sys.argv[1]]; dur = {x["id"]: len(x["text"]) / rate for x in mi}
t = 23.0; items = []; markers = [{"type": "INTRO", "start": 0.0, "end": 22.41}]; acts = {}; cur = None; pend = None
for e in json.load(open(ED.SCRIPT_JSON, encoding="utf-8")):
    a = e["act"]
    if cur is not None and a != cur: markers.append({"type": "ACT", "act": a, "start": round(t, 3), "end": round(t + 2, 3)}); t += 2; pend = None
    acts.setdefault(a, [t, t]); cur = a
    if e["kind"] == "NGHI": markers.append({"type": "NGHI", "id": e["id"], "start": round(t, 3), "end": round(t + min(e["sec"], 2.5), 3), "desc": e.get("desc", "")}); t += min(e["sec"], 2.5); pend = None
    elif e["kind"] in ("SFX", "BGM"): markers.append({"type": e["kind"], "id": e["id"], "at": round(t, 3), "desc": e.get("desc", "")})
    else:
        role = ED.N_ELEMENT.get(e["id"], e["role"])
        if pend: t += .7 if pend != role else .35
        for s in e["sentences"]:
            items.append({"id": s["id"], "element": e["id"], "act": a, "role": role, "start": round(t, 3), "end": round(t + dur[s["id"]], 3), "text": s["text"]}); t += dur[s["id"]] + .35
        pend = role
    acts[a][1] = t
ED.w("timeline_s.json").write_text(json.dumps({"total": round(t + 9, 3), "intro": 22.41, "items": items, "markers": markers, "acts": {str(k): [round(x, 3), round(y, 3)] for k, (x, y) in acts.items()}, "_uoc_luong": "29/12/2026 timeline ƯỚC LƯỢNG trước khi sinh giọng"}, ensure_ascii=False, indent=1), encoding="utf-8")
print(sys.argv[1], "manifest", len(mi), "câu · timeline ước", round(t + 9), "s ·", ED.w("timeline_s.json").name)
'''
for l in ('vi', 'en', 'ja'):
    subprocess.run([sys.executable, '-c', CODE, l], check=True, cwd=R, env={**os.environ, 'AE_EP': '54', 'AE_LANG': l})
