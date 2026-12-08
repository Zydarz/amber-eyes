import re, os, sys, json, glob, subprocess
sys.stdout.reconfigure(encoding="utf-8")

ROOT = "D:/TEST/Gax/amber-eyes"
md_path = os.path.join(ROOT, "02_SAN_XUAT/Ho_So_Toi_Pham/Tap35/Bang_Shot_Anh_Tap35.md")
md = open(md_path, encoding="utf-8").read()
names = re.findall(r"`(t35_[a-z0-9_]+)`", md)
names = list(dict.fromkeys(names))
bg = os.path.join(ROOT, "assets/bg")
have = [n for n in names if os.path.exists(os.path.join(bg, n + ".png"))]
missing = [n for n in names if not os.path.exists(os.path.join(bg, n + ".png"))]
print("Tên ảnh trong bảng mapping:", len(names))
print("  CÓ file :", len(have))
print("  THIẾU    :", len(missing))
for n in missing[:10]:
    print("    -", n)
disk = set(f[:-4] for f in os.listdir(bg) if f.startswith("t35_") and f.endswith(".png"))
extra = disk - set(names)
print("File t35_* trên đĩa:", len(disk), "| không có trong bảng:", len(extra))
for n in sorted(extra)[:10]:
    print("    +", n)

# ffprobe duration master files
for lang, path in [
    ("VI", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap35/xuat_ban/Tap35_master.mp3"),
    ("EN", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap35_EN/xuat_ban/Tap35_EN_master.mp3"),
    ("JA", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap35_JA/xuat_ban/Tap35_JA_master.mp3"),
]:
    p = os.path.join(ROOT, path)
    if not os.path.exists(p):
        print(lang, "master MISSING", path)
        continue
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration,bit_rate",
             "-of", "default=noprint_wrappers=1:nokey=0", p],
            capture_output=True, text=True, timeout=60)
        dur = [l for l in out.stdout.splitlines() if "duration" in l]
        print(lang, "master", os.path.basename(p), dur)
    except Exception as e:
        print(lang, "ffprobe lỗi:", e)

# timeline totals
for lang, f in [("VI", "timeline_s_t35.json"), ("EN", "timeline_s_EN_t35.json"), ("JA", "timeline_s_JA_t35.json")]:
    p = os.path.join(ROOT, ".work", f)
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8"))
        print(lang, "timeline total =", d.get("total"), "| items =", len(d.get("items", [])))
    else:
        print(lang, "timeline MISSING", f)
