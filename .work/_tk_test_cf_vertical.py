"""Test Cloudflare FLUX vertical 9:16 output size + content.
usage: py -3 .work/_tk_test_cf_vertical.py
"""
import base64, json, os, sys, urllib.request, urllib.error, time
from pathlib import Path

ROOT = Path(r"D:\TEST\Gax\amber-eyes")
sys.path.insert(0, str(ROOT / ".work"))
import flux_client

OUT = ROOT / ".work" / "tk_cf_probe"
OUT.mkdir(parents=True, exist_ok=True)

PROMPT = ("A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, "
          "bold black ink linework, high contrast psychological chiaroscuro lighting, deep pitch-black shadows, "
          "a closed dark manila dossier folder lying on a steel table under a single warm amber beam of light, "
          "the folder surface completely blank and unmarked, dust motes in the air, everything else in deep shadow, "
          "gloomy overcast suffocating atmosphere, cold mist, unsettling silence, creeping psychological dread, "
          "faded eerie retro colors, decayed autumn tones, fine 35mm film grain, "
          "David Fincher meets vintage crime comic style, strictly no vibrant colors, no cheerful sunlight, "
          "no bright blue sky, no warm golden glow, no 3D render, no CGI, no photorealism, "
          "strictly no text, no letters, no words, no numbers, no signs, no labels, no logos, no watermark, "
          "full-bleed vertical 9:16 composition")

pool = flux_client.get_account_pool()
print("pool:", len(pool))

for w, h in ((720, 1280), (768, 1365)):
    for acc in pool[:1]:
        url = (f"https://api.cloudflare.com/client/v4/accounts/{acc['id']}/ai/run/"
               f"{flux_client.DEFAULT_MODEL}")
        payload = json.dumps({"prompt": PROMPT, "steps": 4, "width": w, "height": h}).encode()
        req = urllib.request.Request(url, data=payload, headers={
            "Authorization": f"Bearer {acc['token']}", "Content-Type": "application/json"}, method="POST")
        t0 = time.time()
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                data = json.loads(resp.read().decode())
            if data.get("success") and "image" in data.get("result", {}):
                raw = base64.b64decode(data["result"]["image"])
                p = OUT / f"probe_{w}x{h}.png"
                p.write_bytes(raw)
                from PIL import Image
                with Image.open(p) as im:
                    print(f"  {w}x{h} -> OK {im.size} ({time.time()-t0:.1f}s) {p}")
            else:
                print(f"  {w}x{h} -> resp success={data.get('success')} {str(data)[:300]}")
        except urllib.error.HTTPError as e:
            print(f"  {w}x{h} -> HTTP {e.code}: {e.read().decode('utf-8','replace')[:300]}")
        except Exception as e:
            print(f"  {w}x{h} -> ERR {e}")
