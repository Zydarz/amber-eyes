"""Tập 54 VI: đọc liền theo ĐOẠN (cách số 4, người dùng chọn 26/12/2026). Giữ nguyên chữ và giọng mẫu.
  plan | gen VAR | asr VAR | all      Kết quả: .work/audio_lien_t54/ (không đụng audio_s_higgs_t54, master)."""
import json, wave, hashlib, math, os, re, subprocess, sys, time, difflib
from pathlib import Path
import numpy as np
W = Path(__file__).parent; R = W.parent; sys.path.insert(0, str(W)); SR = 24000
LANG = os.environ.get('AE_LANG', 'vi').lower() or 'vi'; SUF = {'vi': '', 'en': '_EN', 'ja': '_JA'}[LANG]; D = W / f'audio_lien{SUF}_t54'; D.mkdir(exist_ok=True)
CERMAX = {'vi': .10, 'en': .05, 'ja': .15}[LANG]; RATE = {'vi': (2.6, 5.6), 'en': (1.9, 4.4), 'ja': (4.0, 13.0)}[LANG]
UN = (lambda t: len(re.sub(r'[\s、。「」『』・]', '', t))) if LANG == 'ja' else (lambda t: len(t.split())); JOIN = '' if LANG == 'ja' else ' '
READ = {'ja': {'瓊瑤': 'けいよう'}}.get(LANG, {})      # chỉ đổi cách đọc tên riêng, không đổi chữ phụ đề
def say(t):
    for a, b in READ.items(): t = t.replace(a, b)
    return t
PLAN = D / 'plan.json'; RES = D / 'asr.json'; MAXW, TOP = {'vi': (112, 125), 'en': (75, 84), 'ja': (160, 180)}[LANG]
def rj(p, d): return json.loads(p.read_text(encoding='utf-8')) if p.exists() else d
def wj(p, o): p.write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding='utf-8')
def plan():
    man = {m['id']: m for m in json.loads((W / f'tts_manifest{SUF}_t54.json').read_text(encoding='utf-8'))}
    I = json.loads((W / f'timeline_s{SUF}_t54.json').read_text(encoding='utf-8'))['items']; el = []
    for i in I:
        if el and el[-1][0]['element'] == i['element'] and el[-1][0]['role'] == i['role']: el[-1].append(i)
        else: el.append([i])
    out = []
    for g in el:
        w = [UN(man[i['id']]['text']) for i in g]; n = math.ceil(sum(w) / MAXW)
        while True:                                                 # chia đều theo lượt câu
            cut, acc, tgt = [[]], 0, sum(w) / n
            for i, k in zip(g, w):
                if cut[-1] and len(cut) < n and acc + k / 2 > tgt * len(cut): cut.append([])
                cut[-1].append(i); acc += k
            if max(sum(UN(man[i['id']]['text']) for i in c) for c in cut) <= TOP or n >= len(g): break
            n += 1
        for c in cut:
            out.append({'pid': f"p{len(out)+1:03d}", 'role': c[0]['role'], 'element': c[0]['element'], 'ids': [i['id'] for i in c], 'text': JOIN.join(man[i['id']]['text'] for i in c)})
    assert [x for p in out for x in p['ids']] == [i['id'] for i in I]
    wj(PLAN, out); n = [UN(p['text']) for p in out]; print(len(out), 'đoạn, từ/đoạn min/tv/max', min(n), int(np.median(n)), max(n), 'tổng', sum(n)); return out
def todo(var):
    P = rj(PLAN, None); A = rj(RES, {}); return [p for p in P if var == 0 or bad(best(A.get(p['pid'], {})))]
def best(r): return min(r.values(), key=lambda q: (q['cer'] + (1 if q['ngat'] else 0))) if r else None
def bad(q): return q is None or q['cer'] > CERMAX or q['ngat']
def gen(var):
    L = [p for p in todo(var) if not (D / f"{p['pid']}_v{var}.wav").exists()]; print('sinh', len(L), 'đoạn, lượt', var, flush=True)
    if not L: return
    from mlx_audio.tts.utils import load
    import mlx.core as mx
    m = load("bosonai/higgs-audio-v3-tts-4b"); import importlib; os.environ['AE_EP'] = '54'; sys.argv = [sys.argv[0], '--lang', LANG]; RM = importlib.import_module('generate_higgs_prod_t54').role_ref_map(); ref = {}
    for r in {p['role'] for p in L}:
        f, ft = RM[r]; print(r, f, flush=True); ref[r] = (m.encode_reference_audio(str(f)), ft.read_text(encoding='utf-8').strip())
    for k, p in enumerate(L):
        t0 = time.time(); c, rt = ref[p['role']]; sd = int(hashlib.sha256(f"lienmach|{p['text']}{'' if var == 0 else '|' + str(var)}".encode()).hexdigest()[:8], 16)
        r = list(m.generate(text='<|prosody:pause|> ' + say(p['text']), ref_audio_codes=c, ref_text=rt, temperature=.8, top_p=.95, seed=sd, fade_in_ms=30., fade_out_ms=15.))[0]; assert r.sample_rate == SR
        x = np.array(r.audio, dtype=np.float32).reshape(-1); f = D / f"{p['pid']}_v{var}.wav"; tmp = f.with_suffix('.tmp')
        w = wave.open(str(tmp), 'wb'); w.setparams((1, 2, SR, 0, 'NONE', '')); w.writeframes((x.clip(-1, 1) * 32767).astype(np.int16).tobytes()); w.close(); tmp.rename(f); mx.clear_cache()
        print(f"[{k+1}/{len(L)}] {p['pid']} {p['role']} {UN(p['text'])} từ/chữ → {len(x)/SR:.1f}s, máy {time.time()-t0:.0f}s", flush=True)
NRM = lambda m: m.norm_ref
def norm(s):
    if LANG == 'en':
        import en_cer; return ' '.join(NRM(en_cer)(s).split())
    if LANG == 'ja':
        import ja_cer; return ' '.join(re.sub(r'\s', '', NRM(ja_cer)(s)))
    from tts_sentences import vi_numbers
    return re.sub(r'\s+', ' ', re.sub(r'[^\w\s]', ' ', vi_numbers(s).lower())).strip()
def cer(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a):
        q = [i + 1]
        for j, y in enumerate(b): q.append(min(p[j] + (x != y), p[j + 1] + 1, q[-1] + 1))
        p = q
    return p[-1] / max(1, len(a))
def asr(var):
    import whisper
    A = rj(RES, {}); a = None
    for p in rj(PLAN, []):
        f = D / f"{p['pid']}_v{var}.wav"; key = f'v{var}'
        if not f.exists() or key in A.get(p['pid'], {}): continue
        a = a or whisper.load_model('small', device='cpu')
        w = wave.open(str(f)); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        e = 10 * np.log10((x[:len(x) // 480 * 480].reshape(-1, 480) ** 2).mean(1) + 1e-12); s = e < np.percentile(e, 90) - 27; idx = np.flatnonzero(~s); s = s[idx[0]:idx[-1]]; mx = n = 0
        for v in s: n = n + 1 if v else 0; mx = max(mx, n)
        y = np.interp(np.arange(0, len(x), 1.5), np.arange(len(x)), x).astype(np.float32); t = a.transcribe(y, language=LANG, fp16=False, temperature=0.0, condition_on_previous_text=False)['text']
        g, h = norm(say(p['text'])), norm(t); rate = len(g.split()) / (len(s) * .02)
        K = 10 if LANG == 'ja' else 4; tail = difflib.SequenceMatcher(None, ' '.join(g.split()[-K:]), ' '.join(h.split()[-K:])).ratio(); head = difflib.SequenceMatcher(None, ' '.join(g.split()[:K]), ' '.join(h.split()[:K])).ratio()
        q = {'v': var, 'cer': round(cer(g, h), 4), 'max_lang': round(mx * .02, 2), 'rate': round(rate, 2), 'head': round(head, 2), 'tail': round(tail, 2), 'asr': t}
        q['ngat'] = bool(mx * .02 > 1.6 or head < .5 or tail < .5 or not RATE[0] < rate < RATE[1]); A.setdefault(p['pid'], {})[key] = q; wj(RES, A)
        print(p['pid'], p['role'], {k: v for k, v in q.items() if k != 'asr'}, flush=True)
if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'plan': plan()
    elif c in ('gen', 'asr'): {'gen': gen, 'asr': asr}[c](int(sys.argv[2]))
    else:
        if not PLAN.exists(): plan()
        for v in (0, 1, 2):
            for ph in ('gen', 'asr'): subprocess.run([sys.executable, __file__, ph, str(v)], check=True)
            print(f'== hết lượt {v}, còn nghi lỗi:', [p['pid'] for p in todo(v + 1)], flush=True)
        print('XONG_GIONG', flush=True)
