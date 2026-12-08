#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chọn take cho lô sửa G9 của Tập 42 JA (phương án G14(b)).

Bối cảnh: G9 trượt 2 cặp nữ↔nữ (N2→C 1.08→1.09 và C→N2 5.04→5.05) vì F0
trung vị vai N2_JA (279,1 Hz) chỉ cách C_JA (228,6 Hz) 3,46 nửa cung < 4,0.
Theo G14 (b): "sinh nhiều take và chọn take có F0 đo được vượt ngưỡng (cùng giọng
mẫu ⇒ không phá G8)" — CÙNG GIỌNG MẪU, không đổi vai, không cần người dùng duyệt.

Quy tắc chọn theo vai:
  · N2 (nữ cao) : lọc M3b sạch · CER ≤ 15% · CER không xấu hơn bản gốc quá 2 điểm %
                   · UTMOS ≥ 2,5 → chọn take có F0 CAO NHẤT
  · C  (nữ trung) : cùng bộ lọc → chọn take có F0 THẤP NHẤT (mở rộng khoảng cách với N2)
  · câu đang REGEN: lọc M3b sạch · CER ≤ 15% → chọn take có CER THẤP NHẤT
Take chỉ được nhận khi ĐÃ đo M3b + CER + UTMOS (chốt an toàn, giống phase pick).

    python3 .work/_pick_g9fix_ja_t42.py --ids .work/_g9fix_ja_ids.txt \
        --dirs .work/g9fix_JA_t42_t10,.work/g9fix_JA_t42_t11
"""
import json
import pathlib
import shutil
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
MAIN = HERE / "audio_s_higgs_JA_t42"
CER_MAIN = HERE / "higgs_cer_rows_JA_t42.json"

CER_MAX = 0.15
CER_SLACK = 0.02
MOS_FLOOR = 2.5


def arg(flag, default=None):
    if flag in sys.argv and sys.argv.index(flag) + 1 < len(sys.argv):
        return sys.argv[sys.argv.index(flag) + 1]
    return default


def fname(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    return f"s{a}_{b}_{int(k):02d}.wav"


def load(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def main():
    ids_p = pathlib.Path(arg("--ids", str(HERE / "_g9fix_ja_ids.txt")))
    IDS = [l.strip() for l in ids_p.read_text(encoding="utf-8").splitlines() if l.strip()]
    dirs = [pathlib.Path(x) for x in arg("--dirs", "").split(",") if x.strip()]
    log_p = pathlib.Path(arg("--log", str(HERE / "_g9fix_ja_pick_log.json")))

    man_p = MAIN / "higgs_manifest.json"
    man = json.loads(man_p.read_text(encoding="utf-8"))
    cer_rows = json.loads(CER_MAIN.read_text(encoding="utf-8"))
    cer_by_id = {r["id"]: r for r in cer_rows}
    main_m3b = {i["id"]: i for i in load(MAIN / "qc_voice_sentence.json", {"items": []}).get("items", [])}
    regen_ids = {l.strip() for l in (MAIN / "regen_ids.txt").read_text(encoding="utf-8").splitlines() if l.strip()}

    cands = {sid: [] for sid in IDS}
    for sid in IDS:
        r = cer_by_id.get(sid)
        if not r:
            continue
        item = main_m3b.get(sid, {})
        cands[sid].append({
            "src": "gốc", "dir": MAIN, "f0": r.get("f0", 0.0), "cer": r.get("cer", 1.0),
            "m3b": item.get("verdict", "?"), "mos": r.get("utmos", 0.0), "file": fname(sid),
            "seed": man[sid].get("seed"), "variant": man[sid].get("variant", 0),
            "asr": r.get("asr", ""),
        })

    for d in dirs:
        tm = load(d / "higgs_manifest.json", {})
        tc = load(HERE / f"higgs_cer_rows_JA_t42_{d.name}.json", [])
        tc_by = {r["id"]: r for r in tc}
        m3 = {i["id"]: i for i in load(d / "qc_voice_sentence.json", {"items": []}).get("items", [])}
        ut = {r["file"]: r["utmos"] for r in load(d / "utmos_rows.json", [])}
        for sid in IDS:
            if sid not in tm or sid not in tc_by:
                continue
            item = m3.get(sid, {})
            cands[sid].append({
                "src": d.name, "dir": d, "f0": tc_by[sid].get("f0", 0.0),
                "cer": tc_by[sid].get("cer", 1.0), "m3b": item.get("verdict", "?"),
                "mos": ut.get(fname(sid), 0.0), "file": fname(sid),
                "seed": tm[sid].get("seed"), "variant": tm[sid].get("variant", 0),
                "asr": tc_by[sid].get("asr", ""),
            })

    changed, log = 0, []
    for sid in IDS:
        role = man[sid]["role"]
        cur_cer = cer_by_id.get(sid, {}).get("cer", 1.0)
        pool = cands[sid]
        pool_ok = [c for c in pool
                   if c["m3b"] not in ("REGEN", "TRIM", "?")
                   and c["cer"] <= CER_MAX
                   and c["mos"] >= MOS_FLOOR]
        if sid in regen_ids:
            ok = pool_ok                                    # câu REGEN: OK trước, NGHE fallback
        else:
            ok = [c for c in pool_ok if c["cer"] <= cur_cer + CER_SLACK]
        if not ok:
            print(f"  {sid} ({role}): KHÔNG có take nào đạt điều kiện ⇒ giữ bản gốc")
            for c in pool:
                print(f"      {c['src']:22s} f0={c['f0']:6.1f} cer={c['cer']*100:5.2f}% "
                      f"m3b={c['m3b']:5s} mos={c['mos']:.2f}")
            continue
        if sid in regen_ids:
            best = sorted(ok, key=lambda c: (c["m3b"] != "OK", c["cer"], -c["mos"]))[0]
        elif role == "N2":
            best = sorted(ok, key=lambda c: (-c["f0"], c["cer"]))[0]
        elif role == "C":
            best = sorted(ok, key=lambda c: (c["f0"], c["cer"]))[0]
        else:
            best = sorted(ok, key=lambda c: (-c["f0"], c["cer"]))[0]
        cur = next((c for c in pool if c["src"] == "gốc"), None)
        if cur and best["src"] == "gốc":
            print(f"  {sid} ({role}): giữ bản gốc (không có take nào tốt hơn) "
                  f"f0={cur['f0']:.1f} cer={cur['cer']*100:.2f}%")
            continue
        shutil.copy2(best["dir"] / best["file"], MAIN / best["file"])
        man[sid].update({"f0": best["f0"], "seed": best["seed"], "variant": best["variant"]})
        if sid in cer_by_id:
            cer_by_id[sid].update({"cer": best["cer"], "asr": best["asr"], "f0": best["f0"],
                                   "variant": best["variant"], "seed": best["seed"]})
        changed += 1
        log.append({"id": sid, "role": role, "from": cur["src"] if cur else None,
                    "to": best["src"], "f0_old": cur["f0"] if cur else None,
                    "f0_new": best["f0"], "cer_old": cur["cer"] if cur else None,
                    "cer_new": best["cer"], "mos_new": best["mos"], "m3b": best["m3b"]})
        print(f"  {sid} ({role}): {cur['src'] if cur else '?'} → {best['src']} | "
              f"F0 {cur['f0'] if cur else 0:.1f}→{best['f0']:.1f} Hz | "
              f"CER {cur['cer']*100 if cur else 0:.2f}%→{best['cer']*100:.2f}% | "
              f"M3b {best['m3b']} | MOS {best['mos']:.2f}")

    man_p.write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    CER_MAIN.write_text(json.dumps(cer_rows, ensure_ascii=False, indent=1), encoding="utf-8")
    log_p.write_text(json.dumps({"changed": changed, "items": log}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nPICK G14(b): đổi {changed}/{len(IDS)} câu → {log_p}")


if __name__ == "__main__":
    main()
