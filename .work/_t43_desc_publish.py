#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Copy mô tả Tập 43 ra bản phát hành + kiểm tra (T13/T15/L2/T19)."""
import json
import re
import shutil
from pathlib import Path

ROOT = Path(r"D:/TEST/Gax/amber-eyes")
EP = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham"

JOBS = [
    ("VI", EP / "Tap43" / "xuat_ban" / "mo_ta.txt", EP / "Tap43" / "mo_ta.txt",
     EP / "Tap43" / "nguon_tham_khao.md", "📚 NGUỒN THAM KHẢO"),
    ("EN", EP / "Tap43_EN" / "xuat_ban" / "description.txt", EP / "Tap43_EN" / "description_EN.txt",
     EP / "Tap43_EN" / "nguon_tham_khao_EN.md", "📚 SOURCES"),
    ("JA", EP / "Tap43_JA" / "xuat_ban" / "description.txt", EP / "Tap43_JA" / "description_JA.txt",
     EP / "Tap43_JA" / "nguon_tham_khao_JA.md", "📚 参考資料・出典"),
]

PLACEHOLDERS = ["[PENDING", "[CHƯA CÓ", "[CHƯA CÓ", "[未確認", "[要补充", "[Paste the ✅", "[PENDING]"]
EXPECT_LINKS = [
    "https://en.wikipedia.org/wiki/Richthofen_case",
    "http://news.bbc.co.uk/2/hi/americas/5207124.stm",
    "https://www.taipeitimes.com/News/world/archives/2006/07/24/2003320192",
    "https://www.theage.com.au/world/40-years-for-red-baron-murders-20060725-ge2s4s.html",
    "http://tongdai111.vn/",
]

ACT_STARTS = {
    "VI": ["00:00", "00:23", "07:12", "14:43", "21:09", "28:29"],
    "EN": ["00:00", "00:23", "06:37", "14:26", "21:01", "28:00"],
    "JA": ["00:00", "00:23", "07:19", "16:13", "23:31", "31:28"],
}

ok_all = True
for lang, gen, ship, table, head in JOBS:
    print(f"=== {lang} ===")
    shutil.copyfile(gen, ship)
    txt = ship.read_text(encoding="utf-8")
    raw = ship.read_bytes()
    crlf = raw.count(b"\r\n")
    lf = raw.count(b"\n") - crlf
    lines = txt.split("\n")
    title = lines[0]
    n = len(txt)

    checks = []
    checks.append(("tổng ký tự < 5000", n < 5000, f"{n}"))
    checks.append(("tiêu đề < 100 ký tự", len(title) < 100, f"{len(title)}"))
    ph = [p for p in PLACEHOLDERS if p in txt]
    checks.append(("không còn placeholder", not ph, ", ".join(ph) or "sạch"))
    links = [u for u in re.findall(r"https?://[^\s]+", txt) if "boson.ai" not in u]
    uniq_desc = sorted(set(links))
    tbl = table.read_text(encoding="utf-8")
    tbl_links = set()
    for row in tbl.splitlines():
        if row.startswith("|") and "✅" in row and "http" in row:
            tbl_links.update(re.findall(r"https?://[^\s|)]+", row))
    checks.append(("số nguồn (unique) == số URL ✅ trong bảng",
                   len(uniq_desc) == len(tbl_links) and set(uniq_desc) == tbl_links,
                   f"{len(uniq_desc)} link / bảng {len(tbl_links)} URL"))
    missing = [u for u in EXPECT_LINKS if u not in txt]
    checks.append(("đủ 5 link nguồn đã kiểm chứng", not missing, ", ".join(missing) or "đủ"))
    checks.append(("có khối nguồn", head in txt, head))
    chaps = re.findall(r"^(\d\d:\d\d) ", txt, re.M)
    checks.append(("mốc chapter khớp timeline", chaps == ACT_STARTS[lang], f"{chaps}"))
    checks.append(("EOL giữ nguyên CRLF", lf == 0 and crlf > 0, f"CRLF={crlf} LF={lf}"))

    for name, good, detail in checks:
        print(f"  [{'OK ' if good else 'FAIL'}] {name}: {detail}")
        ok_all &= good

    print(f"  -> {ship.relative_to(ROOT)}  ({ship.stat().st_size} B)")

print("\nKẾT QUẢ:", "ĐẠT toàn bộ" if ok_all else "CÓ MỤC FAIL")
