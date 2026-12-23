from pathlib import Path

P = Path(r"D:/TEST/Gax/amber-eyes/.work/package.py")
raw = P.read_bytes()
bom = raw.startswith(b"\xef\xbb\xbf")
txt = raw.decode("utf-8-sig")

old = ('    m_src = re.search(r"\U0001F4DA SOURCES\\n((?:.*\\n)*?)(?=\\n)", body)\r\n'
       '    if m_src and "[PENDING" not in m_src.group(1) and m_src.group(1).strip():\r\n')
new = ('    m_src = re.search(r"\U0001F4DA SOURCES\\n((?:.*\\n)*?)(?=\\n)", body)\r\n'
       '    if m_src and "http" in m_src.group(1):\r\n')

n = txt.count(old)
print("so khớp:", n)
if n != 1:
    raise SystemExit("dừng: kỳ vọng đúng 1 mẫu")
txt = txt.replace(old, new, 1)
out = txt.encode("utf-8")
if bom:
    out = b"\xef\xbb\xbf" + out
P.write_bytes(out)
print("OK · CRLF:", out.count(b"\r\n"), "· LF thuần:", out.count(b"\n") - out.count(b"\r\n"))
