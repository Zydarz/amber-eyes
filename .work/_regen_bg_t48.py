# Sinh lại ảnh nền Tập 48 lỗi H1/H2/H26 (giữ tên). usage: _regen_bg_t48.py [ma ...]
import json, shutil, sys, time
from pathlib import Path
W = Path(__file__).resolve().parent; BG = W.parent / "assets/bg"
sys.path.insert(0, str(W))
import importlib.util
import flux_client, gen_images_cf_resume as G
BLANK = " Every surface is completely blank, plain and unmarked, smooth with no writing at all."
P = {
 "a1_05": "Winter morning on a suburban hillside street in New Zealand, two plain unmarked dark vans with small satellite dishes on the roof, a plain solid yellow ribbon stretched between two posts, small crowd of distant silhouettes seen from behind.",
 "a1_09": "Side view of a plain unmarked dark sedan with a glowing amber light bar and headlights stopping before a hillside house in freezing dawn mist, silhouette of an officer standing at the wooden gate.",
 "a1_15": "Quiet wet residential road leading to a distant church spire in grey fog, a plain thin solid yellow ribbon tied between two lamp posts, two plain parked sedans seen from behind, bare winter trees, silent standstill.",
 "a1_21": "Small old caravan with a smooth plain rounded roof parked at the edge of a dark suburban garden, one tiny lit window, frosty grass, wooden fence, winter night.",
 "a2_01": "Cluttered interior of an old family house, piles of folded blankets, wooden chairs, a worn sofa, old lamps and mismatched furniture, peeling paint, dusty window light.",
 "a2_07": "Split composition, left half a heavy velvet stage curtain lit by one spotlight above empty seats, right half a dark shuttered wooden family house, one faceless silhouette standing on the dividing line.",
 "a2_11": "Close view of an old wooden shelf with several picture frames lying flat face down showing only their plain cardboard backs, thick dust, one dim desk lamp, cold empty room.",
 "a2_18": "Unoccupied bedroom with a vacant unmade bed, rumpled blanket and flat pillow lying smooth and empty, bare walls, cold blue dawn light through a striped curtain, completely deserted room.",
 "a3_01": "Wide stone steps at dawn leading up to plain glass double doors with warm light inside, rough bare brick walls, two faceless silhouettes in long coats walking up the steps seen from behind, cold mist on the ground.",
 "a3_18": "Cold stone courthouse corridor with arched windows, smooth bare stone walls, one long empty wooden bench, a distant faceless silhouette walking away.",
 "a4_25": "Grand grey stone courthouse with columns and a smooth bare pediment, autumn trees, a few small faceless silhouettes walking up the steps toward the open doors.",
}
keys = sys.argv[1:] or list(P)
jobs = json.load(open(W / "bg_jobs_tap48.json", encoding="utf-8"))
recs = []
old = W / "_cu/bg_old_20261223/t48_replaced"
for j in jobs:
    k = j["name"][4:9]
    if k not in keys: continue
    prompt = P[k] + BLANK
    img = flux_client.generate_16_9_background(prompt=prompt, steps=4, out_size=(2112, 1188), with_noir_style=True)
    dst = BG / f"{j['name']}.png"
    shutil.move(str(dst), str(old / f"{j['name']}_{time.strftime('%H%M%S')}.png"))
    img.save(dst, "PNG", compress_level=3)
    j["prompt"] = prompt
    recs.append({"file": f"assets/bg/{dst.name}", "prompt": prompt}); print("OK", dst.name, flush=True)
json.dump(jobs, open(W / "bg_jobs_tap48.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
G.update_shard(48, recs)
