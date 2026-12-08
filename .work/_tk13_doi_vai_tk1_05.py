#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đổi vai câu `TK1.01#5` từ N1 → N2 trong 3 spec TikTok Tập 13 (quyết định người dùng 04/12/2026).

Lý do: TK1 đặt N1 (câu #5) nói liền trước C (#6–#7) ⇒ cặp nữ↔nữ cách 0,13–2,35 nửa cung,
trượt G9 ở cả 3 ngôn ngữ. Đổi sang N2 (W5_HIGH ≈ 229–302 Hz) để tách hẳn khỏi C.
KHÔNG đổi chữ trong câu (G6) — chỉ đổi vai đọc.

    /Users/duonganhhai/ai/.venv/bin/python .work/_tk13_doi_vai_tk1_05.py [--apply]
"""
import argparse
import json
import pathlib
import shutil
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SPECS = {
    "vi": ROOT / "02_SAN_XUAT/TIKTOK/Tap13/SPEC_AUDIO_CLIP_TAP13.json",
    "en": ROOT / "02_SAN_XUAT/TIKTOK/Tap13_EN/SPEC_AUDIO_CLIP_TAP13.json",
    "ja": ROOT / "02_SAN_XUAT/TIKTOK/Tap13_JA/SPEC_AUDIO_CLIP_TAP13.json",
}
TARGET = "TK1.01#5"
OLD, NEW = "N1", "N2"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    stamp = time.strftime("%Y%m%d_%H%M%S")
    for lang, p in SPECS.items():
        raw = p.read_bytes()
        assert b"\r\n" not in raw, f"{p} dùng CRLF — dừng để tránh lỗi T19"
        txt = raw.decode("utf-8")
        lines = txt.split("\n")
        hit = None
        for i, ln in enumerate(lines):
            if f'"code": "{TARGET}"' in ln:
                hit = i
                break
        if hit is None:
            raise SystemExit(f"{lang}: không thấy {TARGET}")
        role_i = hit + 1
        if f'"role": "{OLD}"' not in lines[role_i]:
            raise SystemExit(f"{lang}: dòng role không phải {OLD}: {lines[role_i]!r}")
        lines[role_i] = lines[role_i].replace(f'"role": "{OLD}"', f'"role": "{NEW}"')
        new_txt = "\n".join(lines)
        # kiểm JSON vẫn hợp lệ và đúng 1 chỗ đổi
        old_j = json.loads(txt)
        new_j = json.loads(new_txt)
        assert json.dumps(old_j, ensure_ascii=False) != json.dumps(new_j, ensure_ascii=False)
        for cid, c in new_j["clips"].items():
            for l in c["lines"]:
                if l["code"] == TARGET:
                    assert l["role"] == NEW, l
        print(f"{lang}: {TARGET} role {OLD} → {NEW}")
        if a.apply:
            bak = HERE / "_cu" / f"spec_tk13_{lang}_{stamp}.json"
            bak.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, bak)
            p.write_bytes(new_txt.encode("utf-8"))
            print(f"   ghi {p} · lưu {bak}")
    if not a.apply:
        print("\n(chạy lại với --apply để ghi)")


if __name__ == "__main__":
    main()
