"""Tập 54 mở rộng lần 2: lập plan đoạn mới, chép giọng cũ (mọi take + kết quả ASR) cho đoạn có cùng (vai, lời).
Đoạn mới/đổi lời sẽ do _lien_mach_t54.py all sinh. Bản cũ ở .work/_cu/t54_truoc_mo_rong_lan2_29122026/work/audio_lien*"""
import json, os, shutil, sys
from pathlib import Path
W = Path(__file__).resolve().parent; sys.path.insert(0, str(W))
import _lien_mach_t54 as L
B = W / '_cu/t54_truoc_mo_rong_lan2_29122026/work' / L.D.name
assert B.exists()
for f in L.D.iterdir():
    shutil.rmtree(f) if f.is_dir() else f.unlink()
P = L.plan(); OP = L.rj(B / 'plan.json', []); OA = L.rj(B / 'asr.json', {})
idx = {(p['role'], p['text']): p['pid'] for p in OP}; A = {}; reuse = 0
for p in P:
    o = idx.get((p['role'], p['text']))
    if not o: continue
    for f in B.glob(f'{o}_v*.wav'): shutil.copyfile(f, L.D / f.name.replace(o, p['pid'], 1))
    A[p['pid']] = OA.get(o, {}); reuse += 1
L.wj(L.RES, A); print(L.LANG, 'đoạn', len(P), '· dùng lại', reuse, '· sinh mới', len(P) - reuse)
