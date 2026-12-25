# Sinh lại ảnh nền Tập 51 lỗi H1/H2/H26/V9 (giữ tên). usage: _regen_bg_t51.py [chỉ số ...]
import json, shutil, sys, time, glob, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
W = Path(__file__).resolve().parent; BG = W.parent / "assets/bg"
sys.path.insert(0, str(W))
import flux_client, gen_images_cf_resume as G
BLANK = " Every surface is completely blank, plain and unmarked, smooth with no writing at all."
P = {
6:"Old narrow Chinese alley at dusk with plain round red paper lanterns glowing, all shop shutters closed and bare, one dark apartment window with iron bars shut above the lane, mist on cobblestones.",
16:"Long apartment corridor, three black silhouettes of forensic investigators in pale coveralls standing at a lit doorway, harsh cold light, single continuous scene.",
17:"Neat stacks of plain blank pinkish paper bundles tied with paper bands on a dark desk under one hard lamp, a black silhouette behind the desk.",
22:"Wide modern city plaza at dusk, crowd of black silhouettes holding glowing phones, one huge blank white screen on a smooth concrete tower, wet pavement, no shops.",
27:"Seen from behind: a tall black silhouette standing behind a small seated boy's black silhouette at a study desk at night, both turned completely away, desk lamp, empty white paper sheets.",
43:"Large empty university exam hall with rows of vacant wooden desks in cold window light, one desk in front with an open empty white notebook and a small lamp, single continuous scene.",
49:"A closed plain leather diary on a dark desk beside the broken pieces of a smooth white porcelain theatre mask, cold side light, no people.",
52:"Night city street after rain, soft blurred glowing red and blue light orbs reflected on wet pavement, black silhouettes of people walking, plain dark building walls without shops.",
53:"Broken pieces of one smooth white porcelain theatre mask scattered on a dark polished floor, the long black shadow of a man falling across them, light from above.",
54:"Dim home kitchen at evening seen from behind, two black silhouettes of relatives leaning over a glowing phone at the table, warm lamp, long shadow on the wall, single continuous scene.",
56:"Vast empty modern airport hall with a row of plain glass gates and cold blue light, tiny black silhouettes far away, smooth bare walls and ceiling.",
58:"Dark living room, two elderly people as black silhouettes seen from behind on a sofa, a small glowing phone between them, window with rain, no visible faces.",
63:"Night riverside promenade in a hilly city, crowd of black silhouettes, blurred coloured light orbs reflected on wet stone, steep dark towers behind, no shops.",
65:"Nightclub private lounge with curved velvet sofas, plain unlabelled bottles and glasses on a low table, scattered plain blank paper slips, a black silhouette seen from behind, dim red light.",
69:"A wooden coat rack in a dim room with a long dark coat and two smooth white porcelain theatre masks hanging on hooks, one cracked and one new, no people.",
70:"Lone man's black silhouette standing still in the middle of a wide wet street at night, blurred passing silhouettes around him, soft out of focus light orbs, plain dark walls.",
71:"Closed bar after midnight, stools turned upside down on the counter, bare wooden shelves, a lone black silhouette sitting hunched at the counter under one dying red lamp.",
75:"Bar counter at night, two black silhouettes talking across the counter over two glasses, an open empty white notebook lying between them under a small lamp, single continuous scene.",
80:"Night street in rain, blurred car headlights and long light streaks, a man's black silhouette frozen on the curb turning his head, plain dark concrete walls, no shops.",
83:"Dark city skyline at night under a faint glowing grid of thin blue light lines and nodes, a cracked smooth white porcelain theatre mask floating in the centre of the grid.",
84:"Broad city street at midday with trees and plain concrete walls, a man's black silhouette in a baseball cap walking among other black silhouettes, pale haze, no shops.",
86:"Modern airport terminal at night seen from outside, long curved plain glass facade glowing white, wet road, black silhouettes with suitcases, no vehicles.",
88:"Dark control room, black silhouettes of four officers seen from behind facing a wall of glowing blank white monitors, one of them pointing, single continuous scene.",
92:"Crowd of black silhouettes in a wide city square at night all looking at glowing phones, one huge blank white screen above them, smooth bare concrete buildings, no shops.",
93:"Grand modern stone courthouse with tall plain columns and smooth undecorated facade at dawn, wide empty steps, tiny black silhouettes climbing, mist.",
95:"Back room of a bar, three black silhouettes of staff seen from behind frozen in front of an old television glowing blank white, tray of glasses on the counter, no visible faces.",
109:"Bronze scales of justice in a shaft of bright light, beside it a smooth white porcelain theatre mask crumbling into dust on a small stand, dark background.",
113:"Three black silhouettes of judges behind a long wooden bench in a courtroom, smooth completely bare wall behind them, formal cold light from above.",
114:"Wide stone steps of a large government court building with plain smooth columns under grey sky, a lone black silhouette carrying a plain folder up the steps, seen from the side.",
115:"Imposing plain stone government building at night with rows of lit windows and tall smooth columns, empty wet square in front, a few tiny black silhouettes.",
119:"Warm counselling room with two armchairs and a lamp, two black silhouettes facing each other, one hand gripping the other's wrist too tightly, single continuous scene.",
}
keys = [int(a) for a in sys.argv[1:]] or list(P)
data = json.load(open(W / "bg_jobs_tap51.json", encoding="utf-8")); jobs = data if isinstance(data, list) else data["jobs"]
old = W / "_cu/bg_old_20261224/t51_replaced"; old.mkdir(parents=True, exist_ok=True)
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
json.dump(data, open(W / "bg_jobs_tap51.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=2)
G.update_shard(51, [r[1] for r in res if r[1]])
from PIL import Image, ImageDraw, ImageFont
c = Image.new("RGB", (1568, 1800), "white"); d = ImageDraw.Draw(c); f = ImageFont.truetype("arialbd.ttf", 18)
for k, i in enumerate(keys[:32]):
    x, y = (k % 4) * 392, (k // 4) * 225
    c.paste(Image.open(BG / f"{jobs[i]['name']}.png").convert("RGB").resize((390, 219)), (x, y))
    d.rectangle([x, y, x + 52, y + 22], fill="yellow"); d.text((x + 4, y + 1), str(i), fill="black", font=f)
c.save(W / "_t51_regen.png")
