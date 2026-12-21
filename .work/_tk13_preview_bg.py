from pathlib import Path
from PIL import Image, ImageDraw

src = Path(r"02_SAN_XUAT/TIKTOK/Tap13/QC_NEN_9x16")
files = sorted(p for p in src.glob("tk13_*.png"))
print("count", len(files))
sizes = {}
for p in files:
    with Image.open(p) as im:
        sizes[im.size] = sizes.get(im.size, 0) + 1
print("sizes", sizes)
cols = 6
tw, th, lab = 216, 384, 20
rows = (len(files) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * (th + lab)), (12, 12, 14))
d = ImageDraw.Draw(sheet)
for i, p in enumerate(files):
    im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
    x = (i % cols) * tw
    y = (i // cols) * (th + lab)
    sheet.paste(im, (x, y + lab))
    d.text((x + 3, y + 4), p.stem.replace("tk13_", ""), fill=(235, 235, 240))
out = Path(r".work/tk13_bg_preview.jpg")
sheet.save(out, quality=88)
print(out, sheet.size, out.stat().st_size)
