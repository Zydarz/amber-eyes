#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chọn take tốt hơn cho các câu bị cổng M3b gắn REGEN (câm giữa / tỉ lệ có lời thấp).

Take mới sinh vào thư mục staging; script đo lại bằng đúng hàm `measure()` của
qc_voice_sentence.py rồi chỉ chép đè khi tỉ lệ có lời cao hơn VÀ không có câm giữa > 1,0 s.

    AE_EP=41 AE_LANG=vi python3 .work/t41_m3b_pick.py --variant-dir .work/audio_s_higgs_t41_m3b_v1
"""
import argparse
import json
import os
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import qc_voice_sentence as Q  # noqa: E402

EP = os.environ.get("AE_EP", "41")
LANG = os.environ.get("AE_LANG", "vi").strip().lower()
AUDIO_DIR = HERE / (f"audio_s_higgs_{LANG.upper()}_t{EP}" if LANG != "vi" else f"audio_s_higgs_t{EP}")
BAK = HERE / "_cu" / f"t{EP}_takes"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant-dir", required=True)
    a = ap.parse_args()
    vdir = pathlib.Path(a.variant_dir)

    qc_p = AUDIO_DIR / "qc_voice_sentence.json"
    qc = json.loads(qc_p.read_text(encoding="utf-8"))
    rows = {r["id"]: r for r in qc["items"]}
    man_p = AUDIO_DIR / "higgs_manifest.json"
    man = json.loads(man_p.read_text(encoding="utf-8"))
    vman = json.loads((vdir / "higgs_manifest.json").read_text(encoding="utf-8"))

    BAK.mkdir(parents=True, exist_ok=True)
    changed = []
    for sid, row in rows.items():
        vf = vdir / row["file"]
        if not vf.exists():
            continue
        x, sr, _ = Q.read(vf)
        m = Q.measure(x, sr)
        old_active = row.get("active", 0.0)
        new_ok = m["gap_mid"] <= Q.GAP_MID_MAX and m["active"] >= Q.ACTIVE_MIN
        better = m["active"] > old_active + 0.005 and m["gap_mid"] <= max(Q.GAP_MID_MAX, row.get("gap_mid", 0))
        print(f"  {sid:8} {row.get('role'):2} active {old_active:.3f} -> {m['active']:.3f} · "
              f"gap {row.get('gap_mid',0):.2f} -> {m['gap_mid']:.2f} · {'CHỌN' if better else 'giữ'}"
              f" · {'ĐẠT' if new_ok else 'vẫn dưới ngưỡng'}")
        if not better:
            continue
        f = AUDIO_DIR / row["file"]
        shutil.copy2(f, BAK / f"{f.stem}.m3b_take0{f.suffix}")
        shutil.copy2(vf, f)
        vm = vman.get(sid, {})
        m2 = man.get(sid, {})
        m2.update({"seed": vm.get("seed", m2.get("seed")), "variant": vm.get("variant", 1),
                   "f0": vm.get("f0", m2.get("f0")), "gen_time": vm.get("gen_time", m2.get("gen_time")),
                   "file": row["file"]})
        man[sid] = m2
        row.update({"dur": round(m["dur"], 2), "lead": round(m["lead"], 2), "tail": round(m["tail"], 2),
                    "gap_mid": round(m["gap_mid"], 2), "active": round(m["active"], 3),
                    "verdict": "OK" if new_ok else "REGEN",
                    "why": [] if new_ok else [f"có lời {m['active']:.0%}"]})
        changed.append(sid)

    man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    qc_p.write_text(json.dumps(qc, ensure_ascii=False, indent=1), encoding="utf-8")
    regen = [r["id"] for r in qc["items"] if r["verdict"] == "REGEN"]
    (AUDIO_DIR / "regen_ids.txt").write_text("\n".join(regen) + ("\n" if regen else ""), encoding="utf-8")
    print(f"\nĐổi {len(changed)} câu: {', '.join(changed) if changed else '—'}")
    print(f"Còn REGEN: {len(regen)} {regen}")


if __name__ == "__main__":
    main()
