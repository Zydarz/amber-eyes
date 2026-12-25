# Sinh lại ảnh nền Tập 49 lỗi H1/H2/H26/V9 (giữ tên). usage: _regen_bg_t49.py [chỉ số ...]
import json, shutil, sys, time, glob, os
from pathlib import Path
W = Path(__file__).resolve().parent; BG = W.parent / "assets/bg"
sys.path.insert(0, str(W))
import flux_client, gen_images_cf_resume as G
BLANK = " Every surface is completely blank, plain and unmarked, smooth with no writing at all."
P = {
0:"Sunrise over a dusty overland road, four young travellers with tall rounded hiking backpacks and bedrolls walking away from the viewer in a relaxed group, seen as black silhouettes, warm haze.",
1:"Antique wooden desk with a sheet of parchment showing only soft brown landmass shapes and mountain shading, a single amber thread stretching across it, a brass compass and brass pins, a lamp.",
4:"Warm-lit doorway of an old guesthouse at night, bare stucco walls, traveller silhouettes laughing inside, a tall still silhouette watching from the dark street outside.",
5:"Night view down a narrow canal-side lane in old Southeast Asia, wooden houses with bare plank walls, round paper lanterns, three-wheeled cart silhouettes, one motionless shadowy figure at the corner.",
9:"Elegant man seen entirely as a solid black silhouette against a warm lamp glow, holding a small loupe over a velvet tray of rough gemstones, face fully black with no features.",
10:"Old airport hall with slow ceiling fans and tall bright windows, bare walls, black silhouettes of tired backpackers and a smooth well-dressed silhouette offering a friendly hand.",
15:"Two brass balance scales on a dark table, one holding a small glowing wrapped gift, a faint black silhouette standing behind them, empty dark background.",
17:"A tall glass of water and a steaming bowl of rice on a lamplit wooden table, the shadow of a hand sliding a small clear glass vial behind them, plain dark wall.",
20:'Lone black silhouette with empty hands on a misty crowded lane at dusk, seen from behind, crowd silhouettes blurring past, tangled overhead wires, plain wooden house walls, soft window light.',
26:"Three black silhouettes standing apart in a lamplit living room, one much taller in the centre, long thin shadows on the floor connecting them like chess pieces, bare walls and ceiling.",
38:"Dusk street in an old colonial city with arcaded stone buildings and closed wooden shutters, bare walls, rickshaw and bicycle silhouettes, palm fronds, golden humid haze.",
42:"Narrow old European alley at night with closed wooden shutters and bare stone walls, a young black silhouette slipping along the wall, a tall stone watchtower far away.",
47:"Rooftop at dusk, three young travellers as solid black silhouettes seen from behind sitting on cushions, a guitar and backpacks beside them, soft city lights far below.",
74:"A long misty road passing under three simple bare wooden barrier gates one after another, mountains behind, a single suited black silhouette walking through unhindered.",
136:"Bare stone room used as a quiet cell, a tall black silhouette at ease on a bunk looking toward a half-open plain iron door, a single chess king on a wooden stool.",
139:"Cluttered office with a rotary telephone, a typewriter and a stack of empty white paper under a brass lamp, a black silhouette in a suit leaning back, bare walls.",
145:"Mountain city street with old brick and carved wooden houses, a black silhouette raising a vintage camera toward another silhouette entering a lit doorway across the street, afternoon haze, bare walls.",
146:"A plain white photo print face down on a wooden desk by a night window, red and blue light reflected on the glass, distant black silhouettes of officers running toward a lit arched doorway.",
147:"Elderly hands lifting a worn leather folder tied with string from a dusty wooden shelf, a warm lamp beam with floating dust motes.",
153:"The long shadow of a strutting man on a stone floor, a ring of bright light slowly narrowing around the shadow's feet, abstract and calm, only light and shadow.",
155:"Dawn at a tall plain stone prison gate in the mountains, a small vintage car seen from the side, an old man's black silhouette with a walking cane, officials' silhouettes nearby.",
167:"A single black profile silhouette split by light: the left side a warm room with a lantern and a child's silhouette, the right side a cold dark pine forest, plain smooth composition.",
172:"A traveller's black silhouette at a small wooden night food cart hesitating over a cup offered by a stranger's silhouette, steam, round paper lanterns, plain wooden boards.",
175:'A long overgrown dirt road at golden hour with an old rusted bus wheel half hidden among wildflowers in the foreground, rolling hills, gentle melancholy.',
181:"Close-up of a forearm with raised goosebumps in cold side light, far behind it a blurred solid black silhouette of a stranger standing in mist, no visible face.",
}
keys = [int(a) for a in sys.argv[1:]] or list(P)
F = sorted(glob.glob(str(BG / "t49_*.png")))
names = {i: os.path.basename(F[i])[:-4] for i in keys}
data = json.load(open(W / "bg_jobs_tap49.json", encoding="utf-8"))
jobs = data if isinstance(data, list) else data["jobs"]
J = {j["name"]: j for j in jobs}
recs = []; old = W / "_cu/bg_old_20261223/t49_replaced"
for i in keys:
    j = J[names[i]]; prompt = P[i] + BLANK
    img = flux_client.generate_16_9_background(prompt=prompt, steps=4, out_size=(2112, 1188), with_noir_style=True)
    dst = BG / f"{j['name']}.png"
    shutil.move(str(dst), str(old / f"{j['name']}_{time.strftime('%H%M%S')}.png"))
    img.save(dst, "PNG", compress_level=3)
    j["prompt"] = prompt
    recs.append({"file": f"assets/bg/{dst.name}", "prompt": prompt}); print("OK", i, dst.name, flush=True)
json.dump(data, open(W / "bg_jobs_tap49.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
G.update_shard(49, recs)
c_ids = keys
from PIL import Image, ImageDraw, ImageFont
c = Image.new("RGB", (1568, 1578), "white"); d = ImageDraw.Draw(c); f = ImageFont.truetype("arialbd.ttf", 18)
for k, i in enumerate(c_ids[:28]):
    x, y = (k % 4) * 392, (k // 4) * 225
    c.paste(Image.open(BG / f"{names[i]}.png").convert("RGB").resize((390, 219)), (x, y))
    d.rectangle([x, y, x + 52, y + 22], fill="yellow"); d.text((x + 4, y + 1), str(i), fill="black", font=f)
c.save(W / "_t49_regen.png")
