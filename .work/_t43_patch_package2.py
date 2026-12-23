from pathlib import Path

P = Path(r"D:/TEST/Gax/amber-eyes/.work/package.py")
raw = P.read_bytes()
bom = raw.startswith(b"\xef\xbb\xbf")
txt = raw.decode("utf-8-sig")

old = "\U0001F4DA 参考資料・出典\r\n{src_text}\r\n\r\n{sos_block}{tag_block}"
new = "\U0001F4DA 参考資料・出典\r\n{src_text}\r\n\r\n{sos_block}{credit_block}{tag_block}"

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
