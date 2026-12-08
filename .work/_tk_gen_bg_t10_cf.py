# -*- coding: utf-8 -*-
"""Sinh 5 nen DOC Tap 10 bang Cloudflare Workers AI FLUX (duong thay the cho MiniMax).

LY DO: MiniMax tra 402 "plan allowance cannot cover" lien tuc 28 vong (22:11 -> 00:31).
Dung Cloudflare de kiem tra kha nang co duoc 5 nen nhanh. Cloudflare la engine chuan
cua project cho anh nen (rule 25/11/2026: "chi Cloudflare, khong Kaggle").

QUY TAC PROMPT CHO FLUX.1-schnell (khac MiniMax):
  - Phu dinh ("no text", "without writing"...) VO HIEU voi FLUX.1-schnell va con KICH HOAT
    chu => BO phu dinh, chi mo ta BE MAT TRONG bang cach TICH CUC
    ("plain bare leather with a smooth unprinted surface").
  - Bo moi tu kich hoat chu (sign, shop, motel, form, plate, label, title...).
  - Giu nguyen 4 tang: Style + Boi canh + Mood + Khung doc 9:16.

usage:
  py -3 .work/_tk_gen_bg_t10_cf.py probe            # thu 2 anh, luu .work/tk_cf_raw_t10/
  py -3 .work/_tk_gen_bg_t10_cf.py all               # sinh du 5 anh
  py -3 .work/_tk_gen_bg_t10_cf.py one <ten>         # sinh 1 anh theo ten
"""
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import flux_client  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tk_cf_raw_t10")
MODEL = flux_client.DEFAULT_MODEL
# Workers AI chi co flux-1-schnell tren 7 account nay va NO model nay KHONG nhan
# width/height (HTTP 400 "Additional or unevaluated properties '/width, /height'").
# => sinh ra anh vuong 1024x1024, _tk_postprocess_t10.py se canh 9:16 + resize 1080x1920
#    (cat nho gap: anh vuong cat mat ~44% chieu ngang, anh se mem hon anh MiniMax goc).

STYLE = (
    "A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, "
    "bold black ink linework, high contrast psychological chiaroscuro lighting, "
    "deep pitch-black shadows, cold desaturated grey-blue palette, faded eerie retro colors, "
    "decayed autumn tones, fine 35mm film grain, David Fincher meets vintage crime comic style, "
    "gloomy overcast suffocating atmosphere, cold mist, unsettling silence, "
    "creeping psychological dread, hidden crime scene atmosphere, "
)

FRAME = (
    "Full-bleed vertical 9:16 illustration for a mobile phone video, the scene fills the whole "
    "tall frame, the main subject placed in the middle band of the frame, the upper third and "
    "the lower third are quiet dark low-contrast shadow areas where captions can be overlaid, "
    "people appear only as fully dark silhouettes seen from behind or in profile, "
    "faces and eyes not visible, "
)

# Mo ta canh viet rieng cho FLUX: bo phu dinh, chi tach "be mat trong" bang cach tich cuc.
CF_SCENE = {
    "tk10_amber_eyes_closing_dossier_colleen": (
        "a close-up still life of a dark leather investigative dossier closing solemnly on an "
        "antique oak desk, a brass magnifying glass and a gold fountain pen resting beside it, "
        "a small amber owl eye glowing warmly in the lamplight, a dignified closing frame. "
        "The dossier cover is plain bare leather with a smooth unprinted surface, the page edges "
        "are a clean blank cream stack, the desk surface is bare wood grain"
    ),
    "tk10_truth_revealed_shattered_phantom": (
        "a powerful surreal visual of a cracked hand mirror shattering into pieces on a dark "
        "floor, a pale dissolving phantom of smoke and cold light, the realization of a grand "
        "lie and tears breaking through a captive's trance. "
        "The mirror shards are plain glass with smooth reflective faces, the floor is bare dark "
        "concrete"
    ),
    "tk10_breaking_invisible_chains_dawn": (
        "a panoramic cinematic shot of silhouetted open hands releasing splintered wooden box "
        "planks into the wind, soaring across an immense golden sunrise sky over a distant "
        "horizon, absolute spiritual freedom, a high-contrast emotional climax. "
        "The hands are complete dark silhouettes, the wooden planks are plain weathered wood "
        "with rough grain"
    ),
    "tk10_fbi_academy_profiling_archive": (
        "an authoritative archive view of a behavioral science library, rows of dark green "
        "storage boxes on steel shelving, a thick study binder resting on a reading table beside "
        "a closed laptop, somber documentary noir. "
        "The storage boxes are plain dark green cardboard with smooth unprinted surfaces, the "
        "binder is plain buckram, the shelf edges are bare steel"
    ),
    "tk10_seventh_year_toddler_toys_shadow": (
        "the interior of a rustic cabin living room in 1984, a vintage wooden rocking horse and "
        "scattered toddler toys lying on the rug, sunlight creeping under the heavy bedroom door, "
        "the first hairline cracks appearing in a seven-year domestic fortress. "
        "The rocking horse is plain painted wood, the toys are simple plain wooden and cloth "
        "shapes, the rug is a plain woven textile, the door is bare painted timber"
    ),
}

ORDER = [
    "tk10_amber_eyes_closing_dossier_colleen",
    "tk10_truth_revealed_shattered_phantom",
    "tk10_breaking_invisible_chains_dawn",
    "tk10_fbi_academy_profiling_archive",
    "tk10_seventh_year_toddler_toys_shadow",
]


def prompt_for(name):
    return STYLE + "Scene content: " + CF_SCENE[name] + ". " + FRAME


def call_one(acc, prompt, steps=4, timeout=240):
    url = "https://api.cloudflare.com/client/v4/accounts/%s/ai/run/%s" % (acc["id"], MODEL)
    payload = json.dumps({"prompt": prompt, "steps": steps}).encode("utf-8")
    req = urllib.request.Request(url, data=payload, headers={
        "Authorization": "Bearer %s" % acc["token"], "Content-Type": "application/json"},
        method="POST")
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        if data.get("success") and "image" in (data.get("result") or {}):
            raw = base64.b64decode(data["result"]["image"])
            return raw, time.time() - t0, ""
        return None, time.time() - t0, "resp success=%s %s" % (data.get("success"), str(data)[:200])
    except urllib.error.HTTPError as e:
        err = e.read().decode("utf-8", "replace")[:250]
        return None, time.time() - t0, "HTTP %s: %s" % (e.code, err)
    except Exception as e:  # noqa: BLE001
        return None, time.time() - t0, "ERR %s" % e


def generate(name):
    """Thu theo vong tron pool 7 account, failover khi 429 (het quota neurons)."""
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, name + ".png")
    if os.path.exists(dst) and os.path.getsize(dst) > 10000:
        print("  da co, bo qua: %s" % name)
        return True
    prompt = prompt_for(name)
    pool = flux_client.get_account_pool()
    for i, acc in enumerate(pool):
        raw, dt, err = call_one(acc, prompt)
        if raw:
            with open(dst, "wb") as f:
                f.write(raw)
            try:
                from PIL import Image
                with Image.open(dst) as im:
                    size = im.size
            except Exception as e:  # noqa: BLE001
                print("  anh khong doc duoc (%s)" % e)
                return False
            print("  OK %-46s %dx%d %.0fKB %.1fs (acc %d)" % (
                name, size[0], size[1], len(raw) / 1024, dt, i + 1))
            return True
        print("  acc %d loi: %s" % (i + 1, err))
        if "429" in err or "neurons" in err or "allocation" in err:
            continue
        time.sleep(3)
    return False


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "probe"
    if mode == "probe":
        names = ORDER[:2]
    elif mode == "all":
        names = ORDER
    elif mode == "one":
        names = [sys.argv[2]]
    else:
        names = ORDER
    print("che do: %s | se sinh %d anh vuong (khong width/height)" % (mode, len(names)))
    ok = 0
    for n in names:
        if generate(n):
            ok += 1
    print("xong: %d/%d" % (ok, len(names)))
    print("thu muc: %s" % OUT)


if __name__ == "__main__":
    main()
