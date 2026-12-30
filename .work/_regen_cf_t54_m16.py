# -*- coding: utf-8 -*-
"""Tập 54: sinh lại 16 ảnh t54_a*_m* hỏng H2/H3/H26 (30/12/2026), Cloudflare FLUX.1 schnell, 3 phương án/ảnh vào .work/_t54_cand/.
Dùng style riêng (không ATMOSPHERE_CORE: nó kéo trời mù/cây khô vào cảnh trong nhà). Chọn: --pick a2_m01=2,a2_m03=1,..."""
import json, os, shutil, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import gen_images_cf_tap3739 as G
W = G.WORK; C = W / "_t54_cand"; C.mkdir(exist_ok=True)
PRE = "Graphic novel noir illustration, bold black ink linework, deep black shadows, muted desaturated retro colors, chiaroscuro lighting, full-bleed image filling the whole frame edge to edge. "
END = " Every surface is completely blank, plain and unmarked with no writing at all."
P = {
"a2_m01": "Interior of an early 1900s forensic laboratory in an attic, brass microscope on a wooden bench, plain glass flasks and bottles, bare brick walls, sloping roof beams, soft lamp light, empty room.",
"a2_m03": "Macro close-up of two wool threads, one cold blue and one warm amber, coming from opposite sides and tangled together in a single loose knot on a dark table, tiny loose fibers, one narrow light.",
"a3_m02": "Close-up of one single old brass key lying on a dark bare floor inside a small circle of light, everything around it pitch black empty space.",
"a3_m03": "A single closed hardcover book with a smooth plain dark cover lying on a wooden desk indoors, folded reading glasses resting on top, a coffee cup next to it, warm desk lamp, dark room.",
"a3_m04": "Indoor apartment stairwell at night, a black silhouetted man's hand reaching out to take hold of the handles of a plain grocery bag resting on a stair step, long shadow on the wall, single bare bulb, tense.",
"a3_m06": "Top-down aerial view of a dense city at night, dark rooftops and thin pale streets like a net, five giant red push pins standing upright on scattered city blocks, long shadows.",
"a3_m07": "A 1990s university office at night, back view of an old boxy beige computer monitor on a desk lighting an empty chair with pale glow, stack of plain paper sheets, dark window blinds.",
"a3_m10": "Close-up of a magnifying glass lying on a sheet of plain pale paper with a few thin curved ink lines like rivers, the lens showing only empty paper, dark desk, single lamp, cautious mood.",
"a4_m01": "Three plain brown paper parcels tied with string and closed with smooth red wax seals in a row on a steel table, a gloved hand in shadow setting one down, cold overhead light, dark room.",
"a4_m02": "Long cold archive storage room, tall metal shelves filled with smooth plain grey cardboard boxes without stickers, blue light, thin cold vapor on the floor, vanishing perspective, empty aisle.",
"a4_m04": "Interior of a 1920s European cafe, a round marble table with a half finished cup of coffee and an unfinished slice of cake, an empty bentwood chair pushed back, a waiter's tray, warm sepia lamp light, no people.",
"a4_m07": "An empty narrow residential lane in winter at night, plain grey brick walls and bare plane trees on both sides, one old street lamp glowing, light snow falling, footprints fading in snow, deserted.",
"a4_m08": "Panorama of a modern Chinese river city at dusk, dark glass towers with plain dim windows across a wide river, old grey tiled Chinese rooftops in the foreground, thin mist.",
"a5_m01": "A 1970s study room at night, an old mechanical typewriter on a wooden desk with a warm lamp, an empty armchair, a folded soldier's uniform jacket on the chair back, dark plain wall.",
"a5_m02": "Close view from inside a dark room of a rain covered window, water drops running down the glass, a warm cup of tea steaming on the windowsill, blurred grey city lights outside, calm.",
"a5_m03": "Three burning incense sticks in a small ceramic bowl and one white chrysanthemum on a plain dark wooden table, thin smoke rising, one candle, black background, quiet mourning.",
}
FULL = {k: PRE + v + END for k, v in P.items()}
names = {j["name"][4:10]: j for j in json.loads((W / "bg_jobs_tap54.json").read_text(encoding="utf-8"))}
def one(a):
    k, n = a; o = C / f"{k}_{n}.png"
    if not G.image_ok(o):
        try: G.generate_16_9_background(FULL[k], with_noir_style=False).save(o, compress_level=3)
        except Exception as e: return f"LỖI {k}_{n}: {str(e)[:200]}"
    return f"OK {k}_{n}"
if "--pick" in sys.argv:
    pick = dict(x.split("=") for x in sys.argv[sys.argv.index("--pick") + 1].split(","))
    B = W / "_cu" / f"bg_old_{time.strftime('%Y%m%d_%H%M%S')}" / "t54_replaced"; B.mkdir(parents=True)
    jf = W / "bg_jobs_tap54.json"; shutil.copy2(jf, B / jf.name); J = json.loads(jf.read_text(encoding="utf-8")); rec = []
    for j in J:
        k = j["name"][4:10]
        if k in pick:
            t = G.OUT / f"{j['name']}.png"; shutil.move(str(t), str(B / t.name)); shutil.copyfile(C / f"{k}_{pick[k]}.png", t)
            j["prompt"] = P[k] + END; rec.append({"file": f"assets/bg/{j['name']}.png", "prompt": FULL[k]})
    jf.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    G.update_provenance(rec, "54"); print("đã thay", len(rec), "ảnh · bản cũ:", B)
else:
    only = sys.argv[1].split(",") if len(sys.argv) > 1 else list(P)
    ns = sys.argv[2].split(",") if len(sys.argv) > 2 else "123"
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(one, [(k, n) for k in only for n in ns]): print(r, flush=True)
