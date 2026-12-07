#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng notebook Kaggle FLUX.2-klein-4B cho chuyên đề TẮT LƯƠNG TÂM (176 nền 16:9, prompt đã đủ 4 tầng trong bg_jobs).
Dùng: py -3 .work/make_kaggle_flux_tlt.py  -> .work/_kaggle_push/tlt/{notebook,kernel-metadata.json}. HF token lấy từ notebook mẫu, KHÔNG in."""
import json, re, sys
from pathlib import Path
W = Path(__file__).parent; ROOT = W.parent
USER = "chiduong2026"; _E = sys.argv[1] if len(sys.argv) > 1 else None; SLUG = f"amber-eyes-flux2-tlhtp{_E}-r1" if _E else "amber-eyes-flux2-tlt-r1"
import sys
EP = sys.argv[1] if len(sys.argv) > 1 else None
JOBS = ROOT / (f"02_SAN_XUAT/TamLyHocToiPham/Tap{EP}/bg_jobs_tlhtp_tap{EP}.json" if EP else "02_SAN_XUAT/TamLyHocToiPham/ChuyenDe_TatLuongTam/bg_jobs_chuyende_tat_luong_tam.json")
nb = json.load(open(W / "_scratch_pull/amber-eyes-flux2-tk54-k1.ipynb", encoding="utf-8")); cells = nb["cells"]
ws = "".join(cells[2]["source"]).replace("width=592", "width=1056").replace("height=1056", "height=592").replace("resize((1080, 1920)", "resize((2112, 1188)")
ws = ws.replace("    render_and_postprocess(item['prompt'], item['seed'], fname)\n",
  "    try:\n        render_and_postprocess(item['prompt'], item['seed'], fname)\n    except Exception as e:\n        print(f\"[{worker_name}] LOI {fname}: {e}\", flush=True); torch.cuda.empty_cache(); continue\n")
assert "1056" in ws and "2112" in ws and "try:" in ws
hf = re.search(r"hf_token = '([^']+)'", "".join(cells[3]["source"])).group(1)

STYLE = ("A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, bold black ink "
         "linework, high contrast psychological chiaroscuro lighting, deep pitch-black shadows, ")
MOOD = (" If a person is present, keep them a fully dark silhouette seen from behind or in profile, with no facial "
        "features visible, no visible eyes and no expression. No victim, no violence, no blood, no injury. "
        "gloomy overcast suffocating pale grey sky, cold mist floating over the ground, unsettling silence, creeping "
        "psychological dread, hidden crime scene atmosphere, faded eerie retro colors, decayed autumn tones, fine 35mm "
        "film grain, David Fincher meets vintage crime comic style, ")
NEG = ("Strictly no vibrant colors, no cheerful sunlight, no bright blue sky, no warm golden glow, no 3D render, no CGI, "
       "no photorealism, strictly no text, no letters, no words, no numbers, no signs, no labels, no logos, no watermark, "
       "full-bleed 16:9, completely blank and unmarked surfaces with no writing at all.")
def wrap(p):
    p = p.strip()
    return p if p.startswith("A masterpiece graphic novel noir") else STYLE + p + MOOD + NEG
jobs = json.load(open(JOBS, encoding="utf-8"))
batch = [{"name": x["name"], "seed": (int(EP) * 10000 if EP else 880000) + i, "act": x.get("act"), "prompt": wrap(x["prompt"])} for i, x in enumerate(jobs, 1)]
assert len({b["name"] for b in batch}) == len(batch)
run = f"""import os, json, subprocess, time, shutil
from datetime import datetime
batch = json.loads(r'''{json.dumps(batch, ensure_ascii=False)}''')
json.dump(batch, open('/kaggle/working/batch_gpu0.json','w',encoding='utf-8'), ensure_ascii=False)
hf_token = {hf!r}
env0 = os.environ.copy(); env0['CUDA_VISIBLE_DEVICES'] = '0'
t0 = time.time(); print('>>> Worker GPU 0: %d anh (Tat luong tam)' % len(batch), flush=True)
ret = subprocess.Popen(['python','/kaggle/working/worker.py','GPU_0','/kaggle/working/batch_gpu0.json',hf_token], env=env0).wait()
print('exit', ret, 'sau %.1f phut' % ((time.time()-t0)/60), flush=True)
print('so anh sinh duoc:', len(os.listdir('/kaggle/working/outputs')), '/', len(batch), flush=True)
shutil.make_archive('/kaggle/working/flux2_tlt_' + datetime.now().strftime('%Y%m%d_%H%M'), 'zip', '/kaggle/working/outputs')
print('HOAN TAT ZIP', flush=True)
"""
md = {"cell_type": "markdown", "metadata": {}, "source": [f"# AMBER EYES - {len(batch)} NEN 16:9 CHUYEN DE TAT LUONG TAM\n"]}
new = dict(nb); new["cells"] = [md, cells[1], {**cells[2], "source": ws.splitlines(True)}, {**cells[3], "source": run.splitlines(True)}]
for c in new["cells"]:
    if c["cell_type"] == "code": c["outputs"] = []; c["execution_count"] = None
out = W / ("_kaggle_push/tlhtp" + EP if EP else "_kaggle_push/tlt"); out.mkdir(parents=True, exist_ok=True)
(out / f"{SLUG}.ipynb").write_text(json.dumps(new, ensure_ascii=False), encoding="utf-8")
meta = json.load(open(W / "_scratch_pull/kernel-metadata.json", encoding="utf-8")); meta.pop("id_no", None); meta.pop("docker_image", None)
meta.update({"id": f"{USER}/{SLUG}", "title": SLUG, "code_file": f"{SLUG}.ipynb"})
(out / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
print(len(batch), "anh ->", out)
