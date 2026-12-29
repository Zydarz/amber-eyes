"""Tập 54 VI: ghép bản đọc liền (cách số 4) + trộn sạch (intro, giọng, tiếng phòng, tiếng động ngắn).
Ra: nghe_duyet/ban_lien_mach/Tap54_LIEN_MACH.{mp3,srt} + .work/audio_lien_t54/timeline.json. KHÔNG ghi đè master."""
import json, re, subprocess, sys, wave, difflib
import numpy as np
import build_audio3 as B, edition as ED, _lien_mach_t54 as L
SR = B.SR; W = B.WORK
P = L.rj(L.PLAN, None); A = L.rj(L.RES, {}); man = {m['id']: m for m in json.loads((W / f'tts_manifest{L.SUF}_t54.json').read_text(encoding='utf-8'))}
old = json.loads((W / f'timeline_s{L.SUF}_t54.json').read_text(encoding='utf-8')); OI = {i['id']: i for i in old['items']}
def env(x):
    e = 10 * np.log10((x[:len(x) // 480 * 480].reshape(-1, 480) ** 2).mean(1) + 1e-12); return e < np.percentile(e, 90) - 27
def runs(s, mn):
    o = []; n = 0
    for i, v in enumerate(list(s) + [False]):
        if v: n += 1
        else:
            if n >= mn: o.append((i - n, n))
            n = 0
    return o
def compress(x):
    s = env(x); i = np.flatnonzero(~s); x = x[max(0, i[0] - 3) * 480:(i[-1] + 4) * 480]; out = x[:0]; pos = 0; k = 240; r = np.linspace(0, 1, k, dtype=np.float32)
    for a, n in runs(env(x), 13):
        d = n * .02
        if d <= .4: continue
        c = int((d - (.38 if d < .95 else .6)) * 24000); m = int((a + n / 2) * 480); s0, e0 = m - c // 2, m + c - c // 2
        seg = x[pos:s0 + k].copy(); seg[-k:] *= r[::-1]
        if len(out): seg[:k] *= r; out[-k:] += seg[:k]; seg = seg[k:]
        out = np.concatenate([out, seg]); pos = e0
    seg = x[pos:].copy()
    if len(out): seg[:k] *= r; out[-k:] += seg[:k]; seg = seg[k:]
    return np.concatenate([out, seg])
SPL = (lambda t: [s for s in re.findall(r'[^。！？]+[。！？]*[」』]?', t.strip()) if s.strip()]) if L.LANG == 'ja' else lambda t: [s for s in re.split(r'(?<=[.!?…])["”]?\s+', t.strip()) if s]
def align(x, parts, asr):
    """[(đầu, cuối)] giây của từng câu; mốc theo từ Whisper, bám vào khoảng lặng gần nhất."""
    y = np.interp(np.arange(0, len(x), 1.5), np.arange(len(x)), x).astype(np.float32)
    ws = [w for s in asr.transcribe(y, language=L.LANG, fp16=False, temperature=0.0, word_timestamps=True, condition_on_previous_text=False)['segments'] for w in s['words']]
    h = []; ht = []
    for w in ws:
        for c in L.norm(w['word']).split(): h.append(c); ht.append((w['start'], w['end']))
    g = [c for p in parts for c in L.norm(L.say(p)).split()]; mp = {}
    for a, b, n in difflib.SequenceMatcher(None, g, h, autojunk=False).get_matching_blocks():
        for k in range(n): mp[a + k] = b + k
    R = [(a * .02, (a + n) * .02) for a, n in runs(env(x), 8)]; T = len(x) / 24000; cut = [(0, 0)]; pos = 0
    for p in parts[:-1]:
        pos += len(L.norm(L.say(p)).split()); l = next((ht[mp[q]][1] for q in range(pos - 1, max(-1, pos - 6), -1) if q in mp), None); r = next((ht[mp[q]][0] for q in range(pos, min(len(g), pos + 5)) if q in mp), None)
        t = np.mean([v for v in (l, r) if v is not None]) if (l is not None or r is not None) else T * pos / len(g)
        C = [q for q in R if q[0] > cut[-1][1]]; b = min(C, key=lambda q: abs((q[0] + q[1]) / 2 - t), default=None)
        cut.append(b if b and abs((b[0] + b[1]) / 2 - t) < .9 else (t, t))
    cut.append((T, T)); return [(cut[i][1], cut[i + 1][0]) for i in range(len(parts))]
GAP = .65                                                     # 28/12/2026 (người dùng chốt): nghỉ giữa câu 0,6–0,7 s
def widen(x, al):
    """Chèn lặng vào mỗi chỗ nối câu cho đủ GAP; không có khoảng lặng thì chèn ở điểm năng lượng thấp nhất ±0,15 s."""
    out = []; pos = 0; add = 0.0; new = [list(al[0])]; hard = 0
    for (_, e), (s, b) in zip(al, al[1:]):
        g = max(0.0, s - e); extra = max(0.0, GAP - g); m = int((e + s) / 2 * 24000)
        if g < .1:
            hard += 1; lo, hi = max(pos, m - 3600), min(len(x) - 240, m + 3600)
            if hi > lo: m = min(range(lo, hi, 120), key=lambda i: float(np.mean(x[i:i + 240] ** 2))) + 120
        seg = x[pos:m].copy(); k = min(240, len(seg))
        if pos and len(seg) >= k: seg[:k] *= np.linspace(0, 1, k, dtype=np.float32)
        if k: seg[-k:] *= np.linspace(1, 0, k, dtype=np.float32)
        out += [seg, np.zeros(int(extra * 24000), np.float32)]; pos = m
        new[-1][1] = e + add if g >= .1 else m / 24000 + add
        start = s + add + extra if g >= .1 else m / 24000 + add + extra
        add += extra; new.append([start, b + add])
    seg = x[pos:].copy(); k = min(240, len(seg))
    if pos: seg[:k] *= np.linspace(0, 1, k, dtype=np.float32)
    return np.concatenate(out + [seg]), [tuple(v) for v in new], hard
def main():
    import whisper; asr = whisper.load_model('small', device='cpu'); t = B.FIRST_VOICE; items = []; cues = []; voc = []; used = {}; acts = {}; mk = []; prev = None; shift = {}
    for p in P:
        q = L.best(A[p['pid']]); used[p['pid']] = q; w = wave.open(str(L.D / f"{p['pid']}_v{q['v']}.wav")); x = compress(np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768)
        o = OI[p['ids'][0]]; act = o['act']
        if prev:
            g0 = o['start'] - OI[prev['ids'][-1]]['end']; hard = [m for m in old['markers'] if m['type'] in ('ACT', 'NGHI') and OI[prev['ids'][-1]]['end'] - .01 <= m['start'] <= o['start'] + .01]
            g = g0 if hard else (.8 if p['role'] != prev['role'] else GAP)
            for m in hard: mk.append({**m, 'start': round(t + g - (o['start'] - m['start']), 3), 'end': round(t + g - (o['start'] - m['end']), 3)})
            t += g
        disp = [man[i]['display'] for i in p['ids']]; parts = []; own = []
        for i in p['ids']:
            s, d = SPL(man[i]['text']), SPL(man[i]['display'])
            if len(s) != len(d): print('  tách câu lệch', i); s, d = [man[i]['text']], [man[i]['display']]
            for a, b in zip(s, d): parts.append(a); own.append((i, b))
        al = align(x, parts, asr); x, al, h = widen(x, al); by = {}
        if h: print('  chỗ nối không có khoảng lặng:', p['pid'], h)
        for (i, d), (a, b) in zip(own, al):
            cues.append((t + a, t + b, p['role'], d)); by.setdefault(i, []).append((a, b))
        for i in p['ids']: items.append({**OI[i], 'start': round(t + by[i][0][0], 3), 'end': round(t + by[i][-1][1], 3)})
        voc.append((t, x, p['role'])); d = len(x) / 24000; acts.setdefault(act, [t, t]); acts[act][1] = t + d; t += d; prev = p; print(p['pid'], p['role'], q['v'], q['cer'], round(d, 1), flush=True)
    total = t + 9.0; N = int(total * SR); voice = np.zeros(N, np.float32); at = {i['id']: i['start'] for i in items}
    ST = {k: np.zeros(N, np.float32) for k in ('H', 'D', 'C', 'N1', 'N2')}
    for s, x, rl in voc:
        y = np.frombuffer(subprocess.run([str(B.FF), '-v', 'error', '-f', 'f32le', '-ar', '24000', '-ac', '1', '-i', '-', '-ar', str(SR), '-f', 'f32le', '-'], input=x.tobytes(), capture_output=True, check=True).stdout, np.float32); B.place(voice, y, s); B.place(ST[rl], y, s)
    for m in old['markers']:                                     # mốc SFX/BGM theo câu liền sau
        if 'at' in m: n = next((i for i in old['items'] if i['start'] >= m['at'] - .01), None); mk.append({**m, 'at': round(at[n['id']], 3) if n else round(t, 3)})
    mk.insert(0, {'type': 'INTRO', 'start': 0.0, 'end': B.INTRO})
    v = B.rms(voice); lv = lambda x, d: x * (v / B.rms(x)) * B.db(d); mus = np.zeros(N, np.float32); B.place(mus, lv(B.load(B.BGM / 'bgm_music_box.mp3'), -4), 0.0)
    a = int(B.INTRO * SR); room = lv(B.loop_to(B.room_tone(lo=90.0, hi=450.0), N - a, xf=2.0), -36); f = int(.15 * SR); room[:f] *= np.linspace(0, 1, f); f = 2 * SR; room[-f:] *= np.linspace(1, .15, f); mus[a:] += room
    sfx = np.zeros(N, np.float32); c = lv(B.click(), -6)
    for cid in ED.EP['click_cues']: B.place(sfx, c, next(i['start'] for i in items if i['element'] == cid) - .30)
    B.place(sfx, c, t + .8); sheet = json.loads(ED.EP['sfx_sheet'].read_text(encoding='utf-8')); sheet['ambience'] = []
    mix = (voice + mus + sfx)[:, None] + B.place_sheet(sheet, items, mk, np.zeros(N, np.float32), v, N); mix *= min(1, .98 / np.abs(mix).max())
    D = B.ROOT / '02_SAN_XUAT/Ho_So_Toi_Pham/Tap54/nghe_duyet' / 'ban_lien_mach'; D.mkdir(parents=True, exist_ok=True); raw = D / '_raw.wav'; B.write_wav(raw, mix); F = 'loudnorm=I=-16:TP=-2.0:LRA=11'
    r = subprocess.run([str(B.FF), '-hide_banner', '-nostats', '-i', str(raw), '-af', F + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; m = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
    af = f"{F}:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000"
    (L.D / 'stems').mkdir(exist_ok=True); [B.write_wav(L.D / 'stems' / f'{k}.wav', y, resample_to=16000) for k, y in ST.items()]; mw = L.D / 'master.wav'
    subprocess.run([str(B.FF), '-y', '-v', 'error', '-i', str(raw), '-af', af, '-ac', '2', '-c:a', 'pcm_s16le', str(mw)], check=True)
    subprocess.run([str(B.FF), '-y', '-v', 'error', '-i', str(mw), '-c:a', 'libmp3lame', '-b:a', '192k', str(D / f'Tap54{L.SUF}_LIEN_MACH.mp3')], check=True); raw.unlink()
    L.wj(L.D / 'timeline.json', {'total': round(total, 3), 'intro': B.INTRO, 'items': items, 'markers': mk, 'acts': {str(k): [round(z, 3) for z in s] for k, s in acts.items()}})
    ts = lambda s: f"{int(s//3600):02d}:{int(s//60%60):02d}:{int(s%60):02d},{int(s*1000%1000):03d}"
    (D / f'Tap54{L.SUF}_LIEN_MACH.srt').write_text('\n'.join(f"{n}\n{ts(a)} --> {ts(b)}\n{d}\n" for n, (a, b, _, d) in enumerate(cues, 1)), encoding='utf-8')
    bad = [(p['pid'], p['role'], f"{int(at[p['ids'][0]]//60)}:{int(at[p['ids'][0]]%60):02d}", {k: z for k, z in used[p['pid']].items()}) for p in P if L.bad(used[p['pid']])]
    print('tổng', round(total, 1), 's ·', len(cues), 'câu phụ đề · mốc đảo/âm:', sum(b <= a for a, b, *_ in cues), '· CER tv', np.median([q['cer'] for q in used.values()])); print('NGHI LỖI', json.dumps(bad, ensure_ascii=False, indent=1))
if __name__ == '__main__': main()
