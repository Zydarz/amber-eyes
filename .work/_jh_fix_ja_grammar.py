#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sua 3 loi tieng Nhat trong nguon mo ta JA (07/12/2026).

1) TK6: "12月11日に" -> "11月12日に". Ngay trong ban JA, doan "vi sao" va danh sach
   "diem chinh" mau thuan nhau. Kich ban (TK6.01#2) va ban VI/EN deu la 12/11
   (ngay 12/11/2026, hoi dong quan tri chap nhan tu chuc; 23/11 tro lai).
2) TK3: "重度に使う技術" -> "最も多く使う技術" (tieng Nhat giong; nghia giong VI/EN).
3) TK7: "...はなぜか。を説明します。" -> "...はなぜか。この二点を説明します。"
4) TK8: "いずれぶつかります" -> "早かれ遅かれぶつかり合います".

Chi sua file nguon .work/_jh_desc_ja.py; chay lai .work/_jh_tk_desc.py de ghi file.

usage: py -3 .work/_jh_fix_ja_grammar.py
"""
import pathlib

p = pathlib.Path(r"D:/TEST/Gax/amber-eyes/.work/_jh_desc_ja.py")
s = p.read_text(encoding="utf-8")
before = s

FIXES = [
    # (mo ta loi, cu, moi)
    ("12月11日にフアンは取締役会の了承を得て退任し",
     "11月12日にフアンは取締役会の了承を得て退任し"),
    ("大企業の経営者が重度に使う技術",
     "大企業の経営者が最も多く使う技術"),
    ("そして二つの陣営が、まったく違う問いを立てているのはなぜか。を説明します。",
     "そして二つの陣営が、まったく違う問いを立てているのはなぜか。この二点を説明します。"),
    ("私的な仕切りは、権力の座に置かれたとき、いずれぶつかります。",
     "私的な仕切りは、権力の座に置かれたとき、早かれ遅かれぶつかり合います。"),
]

for old, new in FIXES:
    n = s.count(old)
    if n == 0:
        print("KHONG KHOP: " + old[:40])
        continue
    s = s.replace(old, new)
    print("da sua %d lan: %s -> %s" % (n, old[:36], new[:36]))

if s != before:
    p.write_text(s, encoding="utf-8", newline="\n")
    print("\nda ghi lai", p.name)
else:
    print("\nkhong co thay doi")
