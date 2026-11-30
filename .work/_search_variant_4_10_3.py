import json, os, shutil, subprocess, sys, pathlib
sys.path.insert(0, '.work')
import numpy as np, wave
import importlib.util
spec = importlib.util.spec_from_file_location("qvs", ".work/qc_voice_sentence.py")
qvs = importlib.util.module_from_spec(spec); spec.loader.exec_module(qvs)

D = pathlib.Path('.work/audio_s_higgs_t28')
os.environ.update(AE_EP='28', AE_LANG='vi')
ids = D / '_search_ids.txt'; ids.write_text('4.10#3\n')
best = None
for variant in (4, 5, 6, 7):
    r = subprocess.run(['/Users/duonganhhai/ai/.venv/bin/python', '.work/generate_higgs_prod_t28.py',
                        '--regen', str(ids), '--variant', str(variant)],
                       cwd='.', env=dict(os.environ), capture_output=True, text=True)
    x, sr, _ = qvs.read(D / 's4_10_03.wav')
    m = qvs.measure(x, sr)
    print(f"variant {variant}: dur {m['dur']:.2f}s · có lời {m['active']:.0%} · câm giữa {m['gap_mid']:.2f}s", flush=True)
    if m['active'] >= 0.70:
        print(f"  → ĐẠT (có lời ≥ 70 %)")
        shutil.copy2(D / 's4_10_03.wav', D / '_best_s4_10_03.wav')
        best = variant
        break
    shutil.copy2(D / 's4_10_03.wav', D / f'_cand_v{variant}.wav')
if best is None:
    # giữ bản có tỉ lệ có lời cao nhất
    cands = sorted(D.glob('_cand_v*.wav'), key=lambda p: -qvs.measure(*qvs.read(p))[ 'active'])
    if cands:
        shutil.copy2(cands[0], D / '_best_s4_10_03.wav'); best = 'cao nhất'
        print("  → không variant nào đạt 70 %; giữ bản có tỉ lệ có lời cao nhất:", cands[0].name)
