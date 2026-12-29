"""Tập 54 VI, đoạn 10:57–12:24 (Chuyên gia 2.07 + 2.09): thử đọc liền mạch, cùng chữ, cùng giọng mẫu. Không ghi đè gì của tập."""
import json, wave, hashlib, sys, numpy as np
from pathlib import Path
W = Path(__file__).parent; R = W.parent; sys.path.insert(0, str(W)); SR = 24000
O = R / '02_SAN_XUAT/Ho_So_Toi_Pham/Tap54/nghe_duyet/thu_lien_mach'; O.mkdir(parents=True, exist_ok=True)
I = json.load(open(W / 'timeline_s_t54.json'))['items']; L = [s for s in I if s['id'].split('#')[0] in ('2.07', '2.08', '2.09')]
def rd(s):
    a, k = s['id'].split('#'); f = wave.open(str(W / f"audio_s_higgs_t54/s{a.replace('.', '_')}_{int(k):02d}.wav")); assert f.getframerate() == SR
    return np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
def trim(x):
    h = 480; v = 20 * np.log10(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)) + 1e-9); i = np.where(v > -45)[0]; return x[max(0, i[0] - 2) * h:(i[-1] + 3) * h]
z = lambda s: np.zeros(int(s * SR), np.float32)
def out(n, p):
    y = np.concatenate(p); y = y / np.abs(y).max() * .7; f = wave.open(str(O / n), 'wb'); f.setparams((1, 2, SR, 0, 'NONE', '')); f.writeframes((y * 32767).astype(np.int16).tobytes()); f.close(); print(n, round(len(y) / SR, 1), 's', flush=True)
p = []; q = []
for a, b in zip(L, L[1:] + [None]):
    p.append(rd(a)); q.append(trim(rd(a)))
    if b: p.append(z(b['start'] - a['end'])); q.append(z(.3 if a['role'] == b['role'] else .8))
out('1_hien_tai.wav', p); out('2_giu_giong_rut_ngan_cho_nghi.wav', q)
from mlx_audio.tts.utils import load
m = load("bosonai/higgs-audio-v3-tts-4b"); w = R / 'assets/voice_ref_voxcpm2_pad150/C_NEW_alto-brisk_t03_PAD150.wav'
c = m.encode_reference_audio(str(w)); rt = w.with_suffix('.txt').read_text(encoding='utf-8').strip()
G = [[s for s in L if s['id'].startswith('2.07')], [s for s in L if s['id'] in ('2.09#1', '2.09#2', '2.09#3')], [s for s in L if s['id'] in ('2.09#5', '2.09#6', '2.09#8', '2.09#9')]]
assert sum(map(len, G)) == len(L) - 1
g = []; T = []
for k in G:
    t = ' '.join(s['text'] for s in k); T.append(t); sd = int(hashlib.sha256(f'lienmach|{t}'.encode()).hexdigest()[:8], 16)
    r = list(m.generate(text='<|prosody:pause|> ' + t, ref_audio_codes=c, ref_text=rt, temperature=.8, top_p=.95, seed=sd, fade_in_ms=30., fade_out_ms=15.))[0]; assert r.sample_rate == SR
    g.append(trim(np.array(r.audio, dtype=np.float32).reshape(-1))); print('sinh', len(t.split()), 'từ', round(len(g[-1]) / SR, 1), 's', flush=True)
h = trim(rd(next(s for s in L if s['role'] == 'H'))); out('3_doc_lien_ca_doan.wav', [g[0], z(.8), h, z(.8), g[1], z(.4), g[2]])
# đo: chỗ ngừng + chữ
def lang(x):
    e = 10 * np.log10((x[:len(x) // 480 * 480].reshape(-1, 480) ** 2).mean(1) + 1e-12); s = e < np.percentile(e, 90) - 27; o = []; n = 0
    for v in list(s) + [False]:
        if v: n += 1
        else:
            if n >= 13: o.append(round(n * .02, 2))
            n = 0
    return o
for n in sorted(O.glob('*.wav')):
    f = wave.open(str(n)); o = lang(np.frombuffer(f.readframes(f.getnframes()), np.int16) / 32768); print(n.name, 'ngừng ≥0,25s:', len(o), '| ≥0,6s:', sum(v >= .6 for v in o), '| tổng lặng', round(sum(o), 1), 's', flush=True)
del m
import whisper; a = whisper.load_model('small', device='cpu')
import mlx.core as mx; mx.clear_cache()
for t, x in zip(T, g):
    y = np.interp(np.arange(0, len(x), 1.5), np.arange(len(x)), x).astype(np.float32); print('\nGỐC:', t, '\nNGHE:', a.transcribe(y, language='vi', fp16=False)['text'], flush=True)
