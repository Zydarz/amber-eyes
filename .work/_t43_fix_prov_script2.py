from pathlib import Path
p = Path(r"D:/TEST/Gax/amber-eyes/.work/_t43_prov_desc.py")
t = p.read_text(encoding="utf-8")
old = "    else:\n        data.append(payload)\n        added.append(f)"
new = "    else:\n        data.append({\"file\": f, **payload})\n        added.append(f)"
assert t.count(old) == 1, t.count(old)
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("đã vá: mục mới có khoá 'file'")
