"""Tập 54: đưa bản đọc liền (đã duyệt 27/12/2026) vào chỗ chính thức. Bản cũ dời vào .work/_cu/t54_truoc_lien_mach_27122026/. AE_EP=54 AE_LANG=.."""
import json, os, shutil
import edition as ED, _lien_mach_t54 as L
W = L.W; S = L.SUF; N = L.R / '02_SAN_XUAT/Ho_So_Toi_Pham/Tap54/nghe_duyet/ban_lien_mach'; U = W / os.environ.get('AE_T54_BACKUP', '_cu/t54_truoc_noi_nghi_28122026') / (S.strip('_') or 'VI')
new = [(N / f'Tap54{S}_LIEN_MACH.mp3', ED.OUT_DIR / f'{ED.MASTER}.mp3'), (L.D / 'master.wav', ED.w('audio_master.wav')), (L.D / 'timeline.json', ED.w('timeline_s.json')), (L.D / 'stems', ED.w('stems'))]
assert all(a.exists() for a, _ in new); U.mkdir(parents=True, exist_ok=False)
for p in [b for _, b in new] + [ED.OUT_DIR / ED.SRT, ED.OUT_DIR / f'{ED.MASTER}.wav', ED.OUT_DIR / f'CanNghe_Tap54{S}_higgs.md', ED.w('audio_mix_raw.wav')]:
    if p.exists(): shutil.move(str(p), str(U / ('xuat_ban_' + p.name if p.parent == ED.OUT_DIR else p.name)))
for a, b in new: shutil.copytree(a, b, copy_function=shutil.copyfile) if a.is_dir() else shutil.copyfile(a, b)
T = json.loads(ED.w('timeline_s.json').read_text(encoding='utf-8'))['items']; f = lambda s: sum(float(x) * y for x, y in zip(s.replace(',', '.').split(':'), (3600, 60, 1))); I = []; k = 0
for c in (N / f'Tap54{S}_LIEN_MACH.srt').read_text(encoding='utf-8').strip().split('\n\n'):
    _, m, x = c.split('\n', 2); a, b = map(f, m.split(' --> '))
    while k + 1 < len(T) and a >= T[k + 1]['start'] - .02: k += 1
    I.append({'element': T[k]['element'], 'role': T[k]['role'], 'start': a, 'end': b, 'text': x.strip()})
assert len(I) == sum(len(e['sentences']) for e in json.loads((W / 'script_tap54_EN.json').read_text(encoding='utf-8')) if e['kind'] == 'LOI'), len(I)
import subtitles as SB
SB.TL = {'items': I}; SB.main(); print('ĐÃ ĐẶT', ED.OUT_DIR)
