#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vá package.py (giữ nguyên EOL CRLF của file).

1) description_en(): nếu CHU_CO_DINH_EN.md đã có khối 📚 SOURCES ghi nguồn thật
   (không phải placeholder [PENDING]) thì GIỮ NGUYÊN, không ghi đè bằng danh
   sách link trần từ verified_links().
2) description_ja(): thêm hook `voice_credit` (dòng credit Higgs) đặt ngay trước
   hashtag — chỉ chạy khi tập khai khoá "voice_credit" (Tập 01 không có ⇒ không đổi).

Chạy 1 lần; script tự báo nếu mẫu đã tồn tại (idempotent).
"""
from pathlib import Path

P = Path(__file__).resolve().parent / "package.py"
raw = P.read_bytes()
bom = raw.startswith(b"\xef\xbb\xbf")
txt = raw.decode("utf-8-sig")
assert "\r\n" in txt, "package.py được kỳ vọng dùng CRLF"


def crlf(s: str) -> str:
    return s.replace("\n", "\r\n")


OLD_EN = crlf('''    links = verified_links()
    src = ("📚 SOURCES\\n" + (links if links else
            "[PENDING — add the verified public links from nguon_tham_khao_EN.md before publishing]")
            + "\\n\\n")
    if "📚 SOURCES" in body:
        body = re.sub(r"📚 SOURCES\\n(?:.*\\n)*?(?=\\n)", src, body, count=1)
    else:
''')

NEW_EN = crlf('''    links = verified_links()
    src = ("📚 SOURCES\\n" + (links if links else
            "[PENDING — add the verified public links from nguon_tham_khao_EN.md before publishing]")
            + "\\n\\n")
    # 19/12/2026: CHU_CO_DINH_EN.md có thể đã soạn sẵn khối SOURCES ghi nguồn thật
    # (có tên nguồn + link). Khi đó GIỮ NGUYÊN khối đó; chỉ khi template còn
    # placeholder [PENDING] mới ghi đè bằng danh sách link đã kiểm chứng.
    m_src = re.search(r"📚 SOURCES\\n((?:.*\\n)*?)(?=\\n)", body)
    if m_src and "[PENDING" not in m_src.group(1) and m_src.group(1).strip():
        pass
    elif "📚 SOURCES" in body:
        body = re.sub(r"📚 SOURCES\\n(?:.*\\n)*?(?=\\n)", src, body, count=1)
    else:
''')

OLD_JA = crlf('''    tags = ED.EP.get("hashtags_ja", "")
    tag_block = ("\\n\\n" + tags) if tags else ""
    body = f"""{title}
''')

NEW_JA = crlf('''    tags = ED.EP.get("hashtags_ja", "")
    tag_block = ("\\n\\n" + tags) if tags else ""
    # 19/12/2026: dòng credit Higgs (chỉ khi tập khai khoá "voice_credit"),
    # đặt ngay trước dòng hashtag — cùng vị trí với bản EN/VN.
    credit = ED.EP.get("voice_credit", "")
    credit_block = ("\\n\\n" + credit) if credit else ""
    body = f"""{title}
''')

OLD_JA2 = crlf('''{sos_block}{tag_block}
""")
    (OUT_DIR / "description.txt").write_text(body, encoding="utf-8")
    (OUT_DIR / "mo_ta.txt").write_text(body, encoding="utf-8")
    return chap


def verified_links():
''')

NEW_JA2 = crlf('''{sos_block}{credit_block}{tag_block}
""")
    (OUT_DIR / "description.txt").write_text(body, encoding="utf-8")
    (OUT_DIR / "mo_ta.txt").write_text(body, encoding="utf-8")
    return chap


def verified_links():
''')

changed = []
for name, old, new in (("EN", OLD_EN, NEW_EN), ("JA1", OLD_JA, NEW_JA), ("JA2", OLD_JA2, NEW_JA2)):
    n = txt.count(old)
    if n == 0:
        print(f"[{name}] KHÔNG tìm thấy mẫu — đã bỏ qua (có thể đã vá)")
        continue
    if n > 1:
        raise SystemExit(f"[{name}] mẫu xuất hiện {n} lần — dừng để tránh vá sai")
    txt = txt.replace(old, new, 1)
    changed.append(name)

out = txt.encode("utf-8")
if bom:
    out = b"\xef\xbb\xbf" + out
P.write_bytes(out)
print("đã vá:", ", ".join(changed) if changed else "(không có gì thay đổi)")
print("EOL CRLF:", out.count(b"\r\n"), " LF thuần:", out.count(b"\n") - out.count(b"\r\n"))
