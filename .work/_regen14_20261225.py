# Sinh phương án thay thế cho ảnh lỗi soi mắt (T52/62/65, 25/12/2026). Ghi vào .work/_gen14_cand, KHÔNG ghi assets/bg.
import sys, json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
W=Path(__file__).resolve().parent; sys.path.insert(0,str(W))
import flux_client
from PIL import Image, ImageDraw
B=" Every surface is completely blank, plain and unmarked, smooth with no writing at all."
P={
"t52_a1_32_tidy_child_bicycles_at_gate_riverside_walkway":"Modern two-storey Japanese suburban house in Tokyo on a winter night, low concrete wall and small metal gate, two small children's bicycles parked neatly side by side in the centre foreground under one warm lamp, quiet narrow riverside lane, empty scene."+B,
"t52_a1_33_dark_shadow_creeping_toward_childs_bed":"Empty bedroom at night, a small neatly made bed with a folded quilt against the wall, a very long distorted black shadow cast from an open doorway stretching across the wooden floor and touching the bed, dim night light, completely unoccupied room, only furniture."+B,
"t62_a1_31_keyhole_smoking_door_seventh_floor":"Macro close-up filling the frame: an old brass door lock with a large dark keyhole on a dark wooden door, thin wisps of incense smoke curling out of the keyhole, a single old brass key lying on the concrete floor below, dim amber light."+B,
"t62_a4_30_sleepless_night_bunk_small_sandals":"Dark prison cell at night, in the foreground two pairs of tiny child sandals side by side on the concrete floor in a bright moonbeam, four small sandals in total, in the background a black silhouette of a man sitting on a bunk holding his head in his hands."+B,
"t62_a4_28_two_paths_repentance_corridor":"Interior of a prison where the hallway splits into two corridors divided by a thick central wall, the left corridor dark with one rigid standing black silhouette, the right corridor softly lit with two black silhouettes walking away with bowed heads, full bleed image filling the entire frame edge to edge."+B,
"t65_a3_27_hostess_pouring_tea_caller_doorway":"Modest apartment interior, black silhouette of an elderly grandmother with hair in a bun and long skirt pouring tea from a teapot at a small table, black silhouette of a sturdy woman visitor with a tote bag standing in the open doorway, warm amber backlight, all figures fully in shadow."+B,
"t65_a4_30_shawl_on_armchair_door_open_street":"Dim living room with bare walls, a knitted shawl draped over an empty armchair, a teacup on a small table, the front door wide open to a bright street, one single black silhouette of a young man seen from behind running out through the doorway, nobody else."+B,
}
D=W/"_gen14_cand"; D.mkdir(exist_ok=True)
def one(a):
    n,k=a
    for _ in range(3):
        try:
            im=flux_client.generate_16_9_background(prompt=P[n],steps=4,out_size=(2112,1188),with_noir_style=True)
            if im: im.save(D/f"{n}__{k}.png","PNG",compress_level=3); return n,k,"ok"
        except Exception as e: err=repr(e)[:150]
    return n,k,"LOI"
if __name__=="__main__":
    json.dump(P,open(D/"prompts.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    with ThreadPoolExecutor(4) as ex: print([r for r in ex.map(one,[(n,k) for n in P for k in range(3)]) if r[2]!="ok"] or "21 ok")
    c=Image.new("RGB",(1560,7*296),"white"); d=ImageDraw.Draw(c)
    for r,n in enumerate(P):
        for k in range(3):
            f=D/f"{n}__{k}.png"
            if f.exists(): c.paste(Image.open(f).convert("RGB").resize((516,290)),(k*520,r*296))
            d.rectangle([k*520,r*296,k*520+80,r*296+13],fill="yellow"); d.text((k*520+3,r*296+1),n[:9]+f" {k}",fill="black")
    c.save(D/"sheet.png")
