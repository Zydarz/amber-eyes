from pathlib import Path
p = Path(r"D:/TEST/Gax/amber-eyes/.work/edition.py")
raw = p.read_bytes(); bom = raw.startswith(b"\xef\xbb\xbf")
txt = raw.decode("utf-8-sig")
pairs = [
 ("đồng cảm bị phong tỏa — nhân cách chống đối xã hội.",
  "đồng cảm bị phong tỏa — nhân cách chống đối xã hội, không phải bệnh thần kinh."),
 ("số seri tiền đô và lời khai tài chính chỉ ra gia tài hơn 11 triệu real",
  "số seri tiền đô và hồ sơ tài chính chỉ ra gia tài hơn 11 triệu real"),
]
for o, n in pairs:
    c = txt.count(o)
    print("khớp", c, repr(o[:40]))
    assert c == 1
    txt = txt.replace(o, n, 1)
out = txt.encode("utf-8")
if bom: out = b"\xef\xbb\xbf" + out
p.write_bytes(out)
print("đã ghi · CRLF", out.count(b"\r\n"), "LF", out.count(b"\n")-out.count(b"\r\n"))
