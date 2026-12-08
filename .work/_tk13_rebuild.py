#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng lại MỘT PHẦN master TikTok Tập 13 (chỉ clip bị đổi file câu) và gộp báo cáo.

Dùng sau multi-take: chỉ những clip có câu vừa được thay mới cần trộn lại.

    /Users/duonganhhai/ai/.venv/bin/python .work/_tk13_rebuild.py --lang vi --clips TK1,TK2,TK3,TK4
"""
import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_tiktok_master_audio_tk13 as B

ROOT = HERE.parent
REPORT = ROOT / "02_SAN_XUAT/TIKTOK/BaoCao_MasterAudio_Tap13_Multilingual.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=["vi", "en", "ja"])
    ap.add_argument("--clips", required=True, help="vd TK1,TK2")
    a = ap.parse_args()

    cfg = B.LANG_DIRS[a.lang]
    spec = json.loads(cfg["spec"].read_text(encoding="utf-8"))
    want = [s.strip() for s in a.clips.split(",") if s.strip()]

    rep = json.loads(REPORT.read_text(encoding="utf-8")) if REPORT.exists() else {}
    rows = {r["clip"]: r for r in rep.get(a.lang, [])}
    for cid in want:
        if cid not in spec["clips"]:
            raise SystemExit(f"không có clip {cid}")
        rows[cid] = B.build_clip(a.lang, cid, spec["clips"][cid], cfg["out_dir"])
    rep[a.lang] = [rows[k] for k in sorted(rows)]
    REPORT.write_text(json.dumps(rep, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[xong] {a.lang}: {want} → {REPORT}")


if __name__ == "__main__":
    main()
