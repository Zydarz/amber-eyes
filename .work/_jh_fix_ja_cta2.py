import json, pathlib
W = pathlib.Path(r"D:/TEST/Gax/amber-eyes/.work")
JA_CTA = "全編をYouTubeで公開中 — プロフィールのリンクから"
mp = W / "_jh_tk_caption_meta.json"
raw = mp.read_text(encoding="utf-8")
old = '全編をYouTubeで — link in bio'
n = raw.count(old)
raw = raw.replace(old, JA_CTA)
mp.write_text(raw, encoding="utf-8", newline="\n")
meta = json.loads(raw)
ok = sum(1 for c in meta.values() if c["ja"]["yt"] == JA_CTA)
print("caption_meta: thay %d chuoi; con lai %d/8 dung chuan" % (n, ok))
print("VI yt:", meta["TK1"]["vi"]["yt"])
print("EN yt:", meta["TK1"]["en"]["yt"])
# kiem tra script sinh mo ta
d = (W / "_jh_tk_desc.py").read_text(encoding="utf-8")
for line in d.splitlines():
    if "CTA" in line or "全編" in line or "📺" in line:
        print("desc|", line.strip())
