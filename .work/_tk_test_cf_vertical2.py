"""Test Cloudflare FLUX: default size + image-to-image (reference) support.
usage: py -3 .work/_tk_test_cf_vertical2.py
"""
import base64, json, os, sys, urllib.request, urllib.error, time
from pathlib import Path

ROOT = Path(r"D:\TEST\Gax\amber-eyes")
sys.path.insert(0, str(ROOT / ".work"))
import flux_client

OUT = ROOT / ".work" / "tk_cf_probe"
OUT.mkdir(parents=True, exist_ok=True)
RAW = ROOT / "assets" / "bg" / "_raw"

PROMPT = ("A masterpiece graphic novel noir illustration, dark investigative crime dossier aesthetic, "
          "bold black ink linework, high contrast psychological chiaroscuro lighting, deep pitch-black shadows, "
          "a floppy disk on a dark desk, the same subject and mood as the reference picture, "
          "recomposed as a full-bleed vertical 9:16 illustration, subject in the middle band, "
          "upper third and lower third kept as quiet dark shadow areas, "
          "strictly no text, no letters, no words, no numbers, no logos, no watermark")


def call(payload, tag):
    acc = flux_client.get_account_pool()[0]
    url = (f"https://api.cloudflare.com/client/v4/accounts/{acc['id']}/ai/run/"
           f"{flux_client.DEFAULT_MODEL}")
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), headers={
        "Authorization": f"Bearer {acc['token']}", "Content-Type": "application/json"}, method="POST")
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = json.loads(resp.read().decode())
        if data.get("success") and "image" in data.get("result", {}):
            raw = base64.b64decode(data["result"]["image"])
            p = OUT / f"{tag}.png"
            p.write_bytes(raw)
            from PIL import Image
            with Image.open(p) as im:
                print(f"  {tag}: OK {im.size} ({time.time()-t0:.1f}s) {len(raw)//1024}KB -> {p.name}")
            return True
        print(f"  {tag}: resp success={data.get('success')} {str(data)[:400]}")
    except urllib.error.HTTPError as e:
        print(f"  {tag}: HTTP {e.code}: {e.read().decode('utf-8','replace')[:400]}")
    except Exception as e:
        print(f"  {tag}: ERR {e}")
    return False


print("A) text2it default size:")
call({"prompt": PROMPT, "steps": 4}, "probe_t2i")

print("B) img2img voi anh 16:9 goc:")
ref = RAW / "t5_purple_floppy_disk.png"
if ref.exists():
    b64 = base64.b64encode(ref.read_bytes()).decode()
    print("   ref size:", ref.stat().st_size // 1024, "KB")
    call({"prompt": PROMPT, "steps": 4, "image": [b64]}, "probe_i2i_list")
    call({"prompt": PROMPT, "steps": 4, "image": b64}, "probe_i2i_str")
else:
    print("   thieu ref", ref)
