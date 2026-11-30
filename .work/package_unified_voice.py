#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đóng gói bộ giọng phụ ĐỒNG NHẤT VI/EN/JA (sau khi .work/generate_unified_voice.py chạy xong).

Việc:
  1. Đổi tên clip sinh trong assets/ thành <clip>_<LANG>.wav (bắt buộc theo §4.4:
     clip ngoại ngữ mang đuôi _EN / _JA để không lẫn giọng giữa các bộ).
  2. Chép vào thư mục dataset của ngôn ngữ (.work/kaggle_higgs/dataset_voxcpm2_<lang>/)
     — pipeline Mac/Kaggle đọc clip EN/JA từ đây (generate_higgs_prod_*.py: role_ref_map).
  3. Cập nhật bảng gán vai .work/g9_role_map_EN.json / _JA.json (N1, N2) + ghi lý do
     (L6) và sao lưu bản gốc (L5).
  4. Cập nhật refs.json của bộ EN/JA + provenance.json (L7).

Chạy:  python3 .work/package_unified_voice.py
"""
from __future__ import annotations

import datetime
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
REPORT = WORK / "unified_voice_report.json"
BACKUP = WORK / "_cu" / "unified_20261126"
DATASET_DIR = {"en": WORK / "kaggle_higgs" / "dataset_voxcpm2_en",
               "ja": WORK / "kaggle_higgs" / "dataset_voxcpm2_ja"}
ROLE_MAP = {"en": WORK / "g9_role_map_EN.json", "ja": WORK / "g9_role_map_JA.json"}
ASSETS_DIR = {"en": ROOT / "assets" / "voice_ref_voxcpm2_en",
               "ja": ROOT / "assets" / "voice_ref_voxcpm2_ja"}
LANG_UP = {"en": "EN", "ja": "JA"}
PROV = ROOT / "provenance.json"


def load(p: pathlib.Path, default):
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return default


def main():
    if not REPORT.exists():
        raise SystemExit("Chưa có .work/unified_voice_report.json — hãy chạy generate_unified_voice.py trước.")
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    entries = {k: v for k, v in rep.items() if v.get("packaged")}
    if not entries:
        raise SystemExit("Báo cáo không có clip nào đã đóng gói.")

    BACKUP.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    prov = load(PROV, [])

    for key, e in sorted(entries.items()):
        role, lang = e["role"], e["lang"]
        up = LANG_UP[lang]
        src = ROOT / e["source_file"]
        if not src.exists():
            raise SystemExit(f"Thiếu clip nguồn: {src}")

        # 1) tên chuẩn trong assets: <clip>_<LANG>.wav
        final_name = f"{e['vi_clip']}_{up}.wav"
        final_assets = ASSETS_DIR[lang] / final_name
        if final_assets.exists():
            bak = BACKUP / f"{final_assets.name}.bak_{stamp}"
            shutil.copy2(final_assets, bak)
            print(f"  (sao lưu bản cũ: {bak.relative_to(ROOT)})")
        if src != final_assets:
            shutil.copy2(src, final_assets)
            shutil.copy2(src.with_suffix(".txt"), final_assets.with_suffix(".txt"))
        print(f"[{key}] assets: {final_assets.relative_to(ROOT)}")

        # 2) bản dataset (tên phải trùng bảng gán vai)
        ds = DATASET_DIR[lang]
        ds.mkdir(parents=True, exist_ok=True)
        shutil.copy2(final_assets, ds / final_name)
        shutil.copy2(final_assets.with_suffix(".txt"), ds / final_name.replace(".wav", ".txt"))
        print(f"[{key}] dataset: {(ds / final_name).relative_to(ROOT)}")

        # 3) bảng gán vai
        mp = ROLE_MAP[lang]
        bak = BACKUP / f"{mp.name}.bak_{stamp}"
        shutil.copy2(mp, bak)
        m = json.loads(mp.read_text(encoding="utf-8"))
        old = m.get(role)
        m[role] = final_name
        m["_unified_2026-11-26"] = (
            f"Vai {role} ({lang.upper()}) đổi từ '{old}' sang '{final_name}' — bộ giọng phụ ĐỒNG NHẤT "
            f"3 ngôn ngữ (người dùng chốt 26/11/2026): clip {up} sinh từ CÙNG prompt + CÙNG seed "
            f"{e['seed']} của bản VI ({e['vi_clip']}), chỉ đổi mã ngôn ngữ trong prompt. "
            f"F0 {e['f0_hz']} Hz (bản VI {e['vi_ref_f0']} Hz, lệch {e['delta_vs_vi_hz']:+} Hz / "
            f"{e['delta_vs_vi_semitones']:+} nc) · CER {e.get('cer_pct')}% · {e['seconds']}s. "
            f"Bản gốc: {bak.relative_to(ROOT)}")
        mp.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[{key}] bảng gán vai: {role} {old} → {final_name} (sao lưu: {bak.relative_to(ROOT)})")

        # 4) refs.json của bộ ngôn ngữ
        rp = ASSETS_DIR[lang] / "refs.json"
        refs = load(rp, {})
        refs[final_name.replace(".wav", "")] = {
            "voice_source": "VoxCPM2 (OpenBMB) - Voice Design",
            "control_instruction": e["prompt"],
            "target_text": e["text"],
            "source_file": str(final_assets.relative_to(ROOT)),
            "seconds": e["seconds"],
            "f0_median_hz": e["f0_hz"],
            "vi_reference": {"clip": e["vi_clip"], "seed": e["seed"], "f0_hz": e["vi_ref_f0"],
                             "f0_clone_hz": e["vi_clone_f0"]},
            "delta_vs_vi_hz": e["delta_vs_vi_hz"],
            "delta_vs_vi_semitones": e["delta_vs_vi_semitones"],
            "sample_rate": 24000, "channels": 1, "lufs_target": -18.0,
            "lufs_measured": e["lufs"], "tp_measured_dbfs": e["tp_dbfs"],
            "cer_pct": e.get("cer_pct"),
            "model": "openbmb/VoxCPM2", "license": "Apache-2.0",
            "role": role, "variant": f"unified_{lang}", "seed": e["seed"], "cfg": 2.0,
            "why": ("Bộ giọng phụ đồng nhất VI/EN/JA (người dùng chốt 26/11/2026): giữ nguyên "
                    "prompt + seed của bản VI, chỉ đổi mã ngôn ngữ ⇒ cùng một người ở cả 3 bản. "
                    "KHÔNG dùng clip W3 của bộ cũ vì mỗi ngôn ngữ dùng seed khác nhau."),
        }
        rp.write_text(json.dumps(refs, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[{key}] refs.json: {rp.relative_to(ROOT)}")

        # 5) provenance
        prov.append({
            "file": str(final_assets.relative_to(ROOT)),
            "loai": (f"giọng mẫu VoxCPM2 vai {role} bản {up} — bộ giọng phụ đồng nhất VI/EN/JA "
                     f"({e['seconds']}s, F0 {e['f0_hz']}Hz, CER {e.get('cer_pct')}%)"),
            "cong_cu": "VoxCPM2 (OpenBMB, Voice Design) qua .work/generate_unified_voice.py",
            "ngay": "2026-11-26",
            "prompt": e["prompt"],
            "seed": e["seed"],
            "dieu_khoan": "VoxCPM2 — Apache-2.0, thương mại tự do, không cần ghi công, giọng tổng hợp từ mô tả văn bản không clone giọng người thật",
            "kiem_tra_thuong_mai": "đạt",
            "ghi_chu": (f"Đồng nhất 3 ngôn ngữ: cùng prompt + cùng seed {e['seed']} với clip VI "
                        f"{e['vi_clip']} (F0 {e['vi_ref_f0']} Hz), lệch {e['delta_vs_vi_hz']:+} Hz / "
                        f"{e['delta_vs_vi_semitones']:+} nửa cung. Nguồn thô: {e['raw']}"),
        })

    PROV.write_text(json.dumps(prov, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nprovenance.json: +{len(entries)} dòng")
    print("Xong.")


if __name__ == "__main__":
    main()
