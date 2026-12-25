# Sinh lại ảnh nền Tập 50 lỗi H1/H2/H26/V9 (giữ tên). usage: _regen_bg_t50.py [chỉ số ...]
import json, shutil, sys, time, glob, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
W = Path(__file__).resolve().parent; BG = W.parent / "assets/bg"
sys.path.insert(0, str(W))
import flux_client, gen_images_cf_resume as G
BLANK = " Every surface is completely blank, plain and unmarked, smooth with no writing at all."
P = {
4:"Quiet street of old English brick terraced houses at evening, empty wet pavement, bare hedges, warm lit windows, no vehicles, church spire in the haze.",
19:"Dark police briefing room, four black silhouettes of officers seen from behind around a table under a hanging lamp, a large plain empty cork board with red string and pins on the wall.",
24:"Foggy night yard, a dark hatchback car seen from the side with its boot open, three black silhouettes standing around it, one of them extremely tall.",
25:"Small dark car seen from far away in side profile driving along an empty flat country road at dusk toward a low orange horizon, wide fenland sky.",
46:"Long dark empty stone corridor with one cold light at the far end, a lone black silhouette standing still, frost on the walls.",
52:"Bare lamplit room with plain empty walls, an old record player spinning on a wooden table, a woman's black silhouette dancing by a rainy window, long shadow on the floor.",
54:"Top view of a dark wooden table under a lamp, a car key, a coil of string, a torch and a pair of leather gloves arranged in a precise straight row, a black silhouette leaning over them.",
62:"Small brick courtyard at night behind terraced houses, one plain dark wheeled rubbish bin standing alone under a dim bulb, wet ground, mist.",
84:"Riverside footpath in fog closed off by a plain white rope between wooden posts, distant black silhouettes of investigators, a dropped dog lead on the path.",
90:"Wet English street at dusk washed in blue flashing light reflected on puddles and brick walls, black silhouettes of paramedics carrying an empty stretcher, vehicle out of view.",
99:"Interior of a small car seen from the back seat, an enormous hunched black silhouette of a driver whose head touches the roof, both hands on the wheel, a much smaller woman's silhouette beside him.",
111:"A single narrow beam of light closing in a tightening circle around a lone woman's black silhouette on a dark empty road, fog all around.",
113:"Country road at night closed by a line of black silhouettes of officers with torches, blue light glowing through fog behind bare trees, no vehicles visible.",
114:"Dark hatchback car alone on a country road at dusk seen from the side, surrounded at a distance by a ring of black silhouettes of officers, blue light glowing in the mist.",
115:"Two black silhouettes with hands raised on a misty rural roadside, officers' silhouettes approaching with torches, long shadows, blue glow in the fog.",
119:"Rainy car park at night, two black silhouettes of men led away by two officers' silhouettes, umbrellas, blue light reflected in puddles, plain walls.",
127:"Grand old London stone courthouse with a dome and a statue of Lady Justice on top, winter fog, plain smooth stone facade, tiny black silhouettes on the wet street.",
134:"A man's black silhouette sitting awake on the edge of a narrow bunk in a dark cell, head in hands, moonlight through a small barred window falling on the bare floor.",
136:"A man's black silhouette hesitating in the rain at the foot of stone steps, a plain lit doorway with a round blue glass lamp above it, bare brick walls.",
157:"Tall plain iron prison gate in a smooth grey stone wall closing in the fog, a woman's small black silhouette on the far side walking away.",
171:"Two groups of black silhouettes of officers facing each other across a long table with two old telephones and a desk lamp, a stack of empty white paper between them, dawn window.",
172:"Two officers' black silhouettes shaking hands on an empty country road at dawn, wide flat fields and golden mist, no vehicles.",
187:"Mother, father and small child as black silhouettes walking hand in hand along a quiet English lane at golden sunset, trees and cottages, gentle warm light.",
189:"Closed plain leather folder tied with string on a dark wooden desk beside an old desk lamp glowing warm amber, a vintage microphone, dark empty background with soft fog.",
}
keys = [int(a) for a in sys.argv[1:]] or list(P)
data = json.load(open(W / "bg_jobs_tap50.json", encoding="utf-8")); jobs = data if isinstance(data, list) else data["jobs"]
old = W / "_cu/bg_old_20261224/t50_replaced"; old.mkdir(parents=True, exist_ok=True)
def one(i):
    j = jobs[i]; pr = P[i] + BLANK
    for t in range(4):
        try:
            img = flux_client.generate_16_9_background(prompt=pr, steps=4, out_size=(2112, 1188), with_noir_style=True); break
        except Exception as e:
            err = e; time.sleep(4)
    else: return i, None, repr(err)[:200]
    dst = BG / f"{j['name']}.png"
    shutil.move(str(dst), str(old / f"{j['name']}_{time.strftime('%H%M%S')}.png")); img.save(dst, "PNG", compress_level=3)
    j["prompt"] = pr
    return i, {"file": f"assets/bg/{dst.name}", "prompt": pr}, ""
with ThreadPoolExecutor(3) as ex: res = list(ex.map(one, keys))
print("OK", [r[0] for r in res if r[1]], "LỖI", [(r[0], r[2]) for r in res if not r[1]])
json.dump(data, open(W / "bg_jobs_tap50.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
G.update_shard(50, [r[1] for r in res if r[1]])
from PIL import Image, ImageDraw, ImageFont
c = Image.new("RGB", (1568, 1360), "white"); d = ImageDraw.Draw(c); f = ImageFont.truetype("arialbd.ttf", 18)
for k, i in enumerate(keys[:24]):
    x, y = (k % 4) * 392, (k // 4) * 225
    c.paste(Image.open(BG / f"{jobs[i]['name']}.png").convert("RGB").resize((390, 219)), (x, y))
    d.rectangle([x, y, x + 52, y + 22], fill="yellow"); d.text((x + 4, y + 1), str(i), fill="black", font=f)
c.save(W / "_t50_regen.png")
