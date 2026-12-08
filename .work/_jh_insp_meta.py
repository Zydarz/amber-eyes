import json, pathlib
p = pathlib.Path(r"D:/TEST/Gax/amber-eyes/.work/_jh_tk_caption_meta.json")
meta = json.loads(p.read_text(encoding="utf-8"))
for c, v in meta.items():
    s = v["ja"]["yt"]
    print(c, repr(s), [hex(ord(ch)) for ch in s])
