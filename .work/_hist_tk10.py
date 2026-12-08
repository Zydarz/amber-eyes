import os, glob, io, json, time, re

root = r"D:/TEST/Gax/amber-eyes"

def mt(p):
    try:
        return time.strftime("%Y-%m-%d %H:%M", time.localtime(os.stat(p).st_mtime))
    except Exception:
        return "?"

print("=== .work/_cu backups tk10 ===")
for d in sorted(glob.glob(os.path.join(root, ".work/_cu/tk10_img_*"))):
    files = glob.glob(os.path.join(d, "**/*"), recursive=True)
    files = [f for f in files if os.path.isfile(f)]
    print(f"{os.path.basename(d):35s} {len(files):3d} files  dir_mtime={mt(d)}")
    names = sorted(os.path.basename(f) for f in files)
    print("     ", ", ".join(n.replace("tk10_", "").replace(".png", "") for n in names))

print("\n=== kich ban VI/EN/JA/KO mtimes ===")
for p in sorted(glob.glob(os.path.join(root, "01_KICH_BAN/Ho_So_Toi_Pham/Tap10*/**/*.md"))):
    print(f"{mt(p)}  {os.path.getsize(p):7d}  {p[len(root)+1:]}")

print("\n=== REVIEW files ===")
for p in sorted(glob.glob(os.path.join(root, "01_KICH_BAN/Ho_So_Toi_Pham/Tap10/REVIEW*"))):
    print(f"{mt(p)}  {os.path.getsize(p):7d}  {os.path.basename(p)}")

print("\n=== QC folder contents ===")
q = os.path.join(root, "02_SAN_XUAT/TIKTOK/Tap10/QC_NEN_9x16")
for f in sorted(os.listdir(q)):
    print(f"  {mt(os.path.join(q,f)):18s} {os.path.getsize(os.path.join(q,f)):9d}  {f}")

print("\n=== compare QC copy vs assets/bg (hash) ===")
import hashlib
def h(p):
    return hashlib.md5(io.open(p, "rb").read()).hexdigest()[:12]
bg = os.path.join(root, "assets/bg")
diff = 0
for f in sorted(os.listdir(q)):
    if not f.endswith(".png") or f.startswith("Contact"):
        continue
    a = os.path.join(bg, f)
    b = os.path.join(q, f)
    if not os.path.exists(a):
        print("MISSING in assets/bg:", f); diff += 1; continue
    if h(a) != h(b):
        print("DIFFER:", f, h(a), h(b)); diff += 1
print("diff count:", diff)

print("\n=== 16:9 originals t10_* present? ===")
print(len(glob.glob(os.path.join(bg, "t10_*.png"))), "files")
print("\n=== all bg prefixes count ===")
from collections import Counter
c = Counter(os.path.basename(f).split("_")[0] for f in glob.glob(os.path.join(bg, "*.png")))
print(dict(c))
