import os, sys, json, subprocess
sys.stdout.reconfigure(encoding="utf-8")
ROOT = "D:/TEST/Gax/amber-eyes"
FF = os.path.join(ROOT, ".work/ffmpeg/ffmpeg-n9.0-latest-win64-lgpl-shared-9.0/bin/ffprobe.exe")

items = [
    ("VI", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap35/xuat_ban/Tap35_master.mp3", ".work/timeline_s_t35.json"),
    ("EN", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap35_EN/xuat_ban/Tap35_EN_master.mp3", ".work/timeline_s_EN_t35.json"),
    ("JA", "02_SAN_XUAT/Ho_So_Toi_Pham/Tap35_JA/xuat_ban/Tap35_JA_master.mp3", ".work/timeline_s_JA_t35.json"),
]
for lang, mp3, tl in items:
    p = os.path.join(ROOT, mp3)
    out = subprocess.run([FF, "-v", "error", "-show_entries", "format=duration,bit_rate",
                          "-of", "json", p], capture_output=True, text=True)
    try:
        fmt = json.loads(out.stdout)["format"]
        dur = float(fmt["duration"])
    except Exception as e:
        print(lang, "LỖI ffprobe:", out.stderr[:200], e)
        continue
    t = json.load(open(os.path.join(ROOT, tl), encoding="utf-8"))
    total = t["total"]
    items_ = t["items"]
    last_end = max(i["end"] for i in items_)
    diff = dur - total
    # check whether audio beyond last sentence end (outro tail)
    print(f"{lang}: master={dur:.2f}s  timeline.total={total:.2f}s  lệch={diff:+.2f}s  câu cuối kết thúc={last_end:.2f}s  đuôi còn={dur-last_end:+.2f}s  bitrate={fmt.get('bit_rate')}")
    # role counts
    from collections import Counter
    c = Counter(i["role"] for i in items_)
    print("     vai:", dict(c), "| intro =", t.get("intro"))
