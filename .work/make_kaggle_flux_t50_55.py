#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng notebook Kaggle FLUX.2-klein-4B (16:9, 2112x1188) cho Tập 50-55 — mỗi tập 1 kernel.
Dùng: py -3 .work/make_kaggle_flux_t50_55.py [XX ...]   -> .work/_kaggle_push/tXX/{notebook,kernel-metadata.json}
Theo QUY_TAC_TAO_ANH_KAGGLE_FLUX.md (H21): prompt 4 tầng, 5 steps, guidance 2.2, LANCZOS + dìm màu + vignette + grain.
Seed riêng theo tập: XX*10000 + idx (không trùng giữa kernel). HF token lấy từ notebook mẫu cũ, KHÔNG in ra."""
import json, re, shutil, sys, time
from pathlib import Path
W = Path(__file__).parent
ROOT = W.parent
USER = "chiduong2026"
TEMPLATE = W / "_scratch_pull" / "amber-eyes-flux2-tk54-k1.ipynb"
EPS = [int(a) for a in sys.argv[1:] if a.isdigit()] or [50, 51, 52, 53, 54, 55]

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

# Sửa tay các job bị quét gắn cờ (V9 / gợi chữ) — giữ nguyên tên + mã câu (H27)
FIX = {
    "t50_a4_40_tears_too_late_families_row": ("Families of the victims as silhouettes", "Families seated as silhouettes"),
    "t55_a5_17_nine_empty_chairs_judges_bench_gavel": ("grave symmetry", "solemn symmetry"),
    "t51_a1_24_parents_pride_school_gate_questions": (", a rolled-up banner hung completely blank and unmarked with no writing at all", ", a bare plain gate with nothing hung on it"),
}


def load_jobs(t):
    p = W / f"bg_jobs_tap{t}.json"
    jobs = json.load(open(p, encoding="utf-8"))
    changed = 0
    for x in jobs:
        if x["name"] in FIX and FIX[x["name"]][0] in x["prompt"]:
            x["prompt"] = x["prompt"].replace(*FIX[x["name"]]); changed += 1
    if changed:
        cu = W / "_cu"; cu.mkdir(exist_ok=True)
        shutil.copy2(p, cu / f"bg_jobs_tap{t}_{time.strftime('%Y%m%d_%H%M')}_pre_kaggle.json")
        with open(p, "w", encoding="utf-8", newline="") as f:
            json.dump(jobs, f, ensure_ascii=False, indent=2)
    return jobs, changed


def main():
    nb = json.load(open(TEMPLATE, encoding="utf-8"))
    cells = nb["cells"]
    worker_src = "".join(cells[2]["source"])
    worker_src = worker_src.replace("width=592", "width=1056").replace("height=1056", "height=592")
    worker_src = worker_src.replace("resize((1080, 1920)", "resize((2112, 1188)")
    # mỗi ảnh có try/except để 1 lỗi không giết cả lô
    worker_src = worker_src.replace(
        "    render_and_postprocess(item['prompt'], item['seed'], fname)\n",
        "    try:\n        render_and_postprocess(item['prompt'], item['seed'], fname)\n"
        "    except Exception as e:\n        print(f\"[{worker_name}] LOI {fname}: {e}\", flush=True); torch.cuda.empty_cache(); continue\n")
    assert "1056" in worker_src and "2112" in worker_src and "try:" in worker_src
    m = re.search(r"hf_token = '([^']+)'", "".join(cells[3]["source"]))
    hf = m.group(1)
    meta_t = json.load(open(W / "_scratch_pull" / "kernel-metadata.json", encoding="utf-8"))
    for t in EPS:
        jobs, ch = load_jobs(t)
        batch = []
        for i, x in enumerate(jobs, 1):
            batch.append({"name": x["name"], "seed": t * 10000 + i, "act": x.get("act"),
                          "prompt": STYLE + x["prompt"].strip() + MOOD + NEG})
        assert len({b["name"] for b in batch}) == len(batch)
        slug = f"amber-eyes-flux2-t{t}-r1"
        outdir = W / "_kaggle_push" / f"t{t}"; outdir.mkdir(parents=True, exist_ok=True)
        run = f"""import os, json, subprocess, time, shutil
from datetime import datetime
batch = json.loads(r'''{json.dumps(batch, ensure_ascii=False)}''')
with open('/kaggle/working/batch_gpu0.json', 'w', encoding='utf-8') as f:
    json.dump(batch, f, ensure_ascii=False)
hf_token = {hf!r}
env0 = os.environ.copy(); env0['CUDA_VISIBLE_DEVICES'] = '0'
t0 = time.time()
print('>>> Worker GPU 0: %d anh (Tap {t})' % len(batch), flush=True)
ret = subprocess.Popen(['python', '/kaggle/working/worker.py', 'GPU_0', '/kaggle/working/batch_gpu0.json', hf_token], env=env0).wait()
print('exit', ret, 'sau %.1f phut' % ((time.time()-t0)/60), flush=True)
n = len(os.listdir('/kaggle/working/outputs'))
print('so anh sinh duoc:', n, '/', len(batch), flush=True)
shutil.make_archive('/kaggle/working/flux2_t{t}_' + datetime.now().strftime('%Y%m%d_%H%M'), 'zip', '/kaggle/working/outputs')
print('HOAN TAT ZIP', flush=True)
"""
        md = {"cell_type": "markdown", "metadata": {}, "source": [f"# AMBER EYES - SINH {len(batch)} NEN 16:9 TAP {t}\n- FLUX.2-klein-4B, 5 steps, guidance 2.2, 1056x592 -> LANCZOS 2112x1188 (QUY_TAC_TAO_ANH_KAGGLE_FLUX.md)\n"]}
        newnb = dict(nb); newnb["cells"] = [md, cells[1], {**cells[2], "source": worker_src.splitlines(True)},
                                            {**cells[3], "source": run.splitlines(True), "outputs": []}]
        for c in newnb["cells"]:
            if c["cell_type"] == "code": c["outputs"] = []; c["execution_count"] = None
        (outdir / f"{slug}.ipynb").write_text(json.dumps(newnb, ensure_ascii=False), encoding="utf-8")
        meta = dict(meta_t); meta.pop("id_no", None); meta.pop("docker_image", None)
        meta.update({"id": f"{USER}/{slug}", "title": slug, "code_file": f"{slug}.ipynb"})
        (outdir / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        print(f"T{t}: {len(batch)} anh · seed {t*10000+1}-{t*10000+len(batch)} · sửa tay {ch} job · {outdir}")


main()
