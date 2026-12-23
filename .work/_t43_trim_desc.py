#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rút gọn thêm mô tả Tập 43 (VI trong edition.py, EN trong CHU_CO_DINH_EN.md)
để chắc chắn < 5000 ký tự (T13/T15) — giữ nguyên EOL gốc của từng file."""
from pathlib import Path

ROOT = Path(r"D:/TEST/Gax/amber-eyes")

ED = ROOT / ".work" / "edition.py"
EN = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / "Tap43_EN" / "CHU_CO_DINH_EN.md"

VI_PAIRS = [
    ("Động cơ là tài sản thừa kế hơn 11 triệu real; sự cấm đoán mối quan hệ với Daniel của cha mẹ là ngòi nổ.",
     "Động cơ là tài sản thừa kế hơn 11 triệu real; sự cấm đoán mối quan hệ với Daniel là ngòi nổ."),
    ("chỉ két sắt trống: hiện trường giả được dàn dựng.",
     "chỉ két sắt trống: hiện trường giả."),
    ("dẫn đường tới tiền trong két sắt của nạn nhân.",
     "dẫn đường tới tiền trong két sắt nạn nhân."),
    ("gây ăn tới gia tài hơn 11 triệu real", "gây ăn tới gia tài hơn 11 triệu real"),
    ("chỉ ra gia tài hơn 11 triệu real — không phải cơn bùng nổ nhất thời.",
     "chỉ ra gia tài hơn 11 triệu real — không phải cơn bùng nổ tức thời."),
    ("năm 2017 lội trong hoảng loạn tâm thần — vết thương phản bội không tự lành.",
     "năm 2017 lội trong hoảng loạn — vết thương phản bội không tự lành."),
]

EN_PAIRS = [
    ("and the valuables were untouched — only the safe was empty: a staged crime scene.",
     "and the valuables were untouched — only the safe was empty: a staged scene."),
    ("leading investigators back to the cash in the safe.",
     "leading investigators to the cash in the safe."),
    ("once her parents stood between her and a life of money and freedom, they lost their humanity in her mind and became obstacles.",
     "once her parents stood between her and money and freedom, they lost their humanity in her mind and became obstacles."),
    ("empathy was sealed off — a high-functioning antisocial personality, not mental illness.",
     "empathy was sealed off — a high-functioning antisocial personality."),
    ("the rehearsed grief could not survive the first pleasure after.",
     "the rehearsed grief could not survive the first pleasure."),
    ("and the victims' financial records — an 11-million-real fortune, not an outburst.",
     "and the victims' records — an 11-million-real fortune, not an outburst."),
    ("and genuine moral remorse (accepting any punishment) — the measure between conscience and mask.",
     "and genuine moral remorse (accepting punishment) — the measure between conscience and mask."),
    ("Psychological frameworks explain behaviour, not clinical diagnoses; no intent to accuse, defame or glorify anyone.",
     "Psychological frameworks explain behaviour, not clinical diagnoses; no intent to accuse or glorify anyone."),
]


def apply(path, pairs, label):
    raw = path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    crlf = b"\r\n" in raw
    txt = raw.decode("utf-8-sig")
    n_ok = 0
    for old, new in pairs:
        if old == new:
            continue
        c = txt.count(old)
        if c == 0:
            print(f"  [{label}] KHÔNG khớp: {old[:60]!r}")
            continue
        if c > 1:
            raise SystemExit(f"  [{label}] khớp {c} lần: {old[:60]!r}")
        txt = txt.replace(old, new, 1)
        n_ok += 1
    out = txt.encode("utf-8")
    if bom:
        out = b"\xef\xbb\xbf" + out
    path.write_bytes(out)
    print(f"  [{label}] thay {n_ok} mục · CRLF={out.count(b'\r\n')} LF={out.count(b'\n')-out.count(b'\r\n')} (gốc CRLF={crlf})")


print("edition.py (summary_vn):")
apply(ED, VI_PAIRS, "VI")
print("CHU_CO_DINH_EN.md:")
apply(EN, EN_PAIRS, "EN")
