from pathlib import Path
p = Path(r"D:/TEST/Gax/amber-eyes/.work/_t43_prov_desc.py")
t = p.read_text(encoding="utf-8")
t = t.replace('out_txt = json.dumps(data, indent=1, ensure_ascii=False) + "\\n"',
              'out_txt = json.dumps(data, indent=1, ensure_ascii=False)  # file goc KHONG co newline cuoi')
t = t.replace('    if e["file"] in NEW:', '    if e.get("file") in NEW:')
t = t.replace('    by_file.setdefault(e["file"], []).append(e)',
              '    by_file.setdefault(e.get("file"), []).append(e)')
t = t.replace('for e in data:\n    by_file.setdefault', 'for e in data:\n    if not isinstance(e, dict) or "file" not in e:\n        print("  (bỏ qua mục không có khoá \'file\':", str(e)[:60], ")")\n        continue\n    by_file.setdefault')
p.write_text(t, encoding="utf-8")
print("đã vá script provenance")
