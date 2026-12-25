# Sinh lại 24 nền lỗi Tập 50 bằng Kaggle FLUX (Cloudflare hết quota 24/12). Dùng lại khuôn make_kaggle_flux_t50_55.py
import json, re, runpy, sys, os
from pathlib import Path
W = Path(__file__).resolve().parent
src = (W/'_regen_bg_t50.py').read_text(encoding='utf-8'); ns = {}
exec(src[src.index('BLANK ='):src.index('keys = ')], ns)
data = json.load(open(W/'bg_jobs_tap50.json', encoding='utf-8')); jobs = data if isinstance(data, list) else data['jobs']
fix = [dict(jobs[i], prompt=p+ns['BLANK']) for i, p in ns['P'].items()]
m = (W/'make_kaggle_flux_t50_55.py').read_text(encoding='utf-8')
m = m.replace('jobs, ch = load_jobs(t)', 'jobs, ch = FIXJOBS, 0').replace('slug = f"amber-eyes-flux2-t{t}-r1"', 'slug = f"amber-eyes-flux2-t{t}-fix1"').replace('f"t{t}"; outdir.mkdir', 'f"t{t}_fix1"; outdir.mkdir').replace('t * 10000 + i', 't * 10000 + 5000 + i')
# bỏ dòng ép 'bóng người' lặp giữa khung: giữ MOOD nhưng để prompt quyết định có người hay không
sys.argv = ['x', '50']
exec(compile(m, str(W/'make_kaggle_flux_t50_55.py'), 'exec'), {'__file__': str(W/'make_kaggle_flux_t50_55.py'), 'FIXJOBS': fix, '__name__': 'gen'})
