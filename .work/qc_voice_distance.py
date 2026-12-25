#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CỔNG KHOẢNG CÁCH GIỌNG (G9): hai vai nói liền nhau phải cách nhau ≥ 4 nửa cung.

    AE_EP=52 AE_LANG=ja python3 .work/qc_voice_distance.py --pre        # TRƯỚC khi sinh: dùng số đo cũ của giọng mẫu
    AE_EP=52 AE_LANG=ja python3 .work/qc_voice_distance.py              # SAU khi sinh: đo toàn bộ file câu của tập
    python3 .work/qc_voice_distance.py --selftest

Đo F0 trên BẢN HIGGS ĐỌC, không đo trên clip giọng mẫu. Số đo theo từng clip mẫu × ngôn ngữ được lưu ở
.work/g9_f0_giong.json để tập sau biết trước kết quả mà không phải sinh. Clip chưa có số đo ⇒ --pre thoát mã 3
và ghi danh sách câu cần đọc thử (--ids-out); đọc thử xong thì gọi lại --pre --probe <thư mục>.
Chỉ đo CAO ĐỘ, không đo chất giọng. Cặp giọng người dùng đã nghe và duyệt khai ở .work/g9_cap_da_duyet.json
(theo clip mẫu × ngôn ngữ, bản _PAD150 tính là cùng giọng) ⇒ không bị chặn. AI không tự thêm cặp vào file này.
Exit: 0 ĐẠT · 1 TRƯỢT · 3 cần đọc thử · 2 thiếu dữ liệu.
"""
import argparse, collections, json, math, os, statistics as st, sys, time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
# 12 câu đầu mỗi vai lệch tối đa 0,50 nửa cung so với cả tập; 4 câu lệch tới 1,37 (đo T51+T52, 25/12/2026)
MIN_ST, NEAR_ST, N_THU, MIN_CAU = 4.0, 4.5, 12, 3
CACHE = HERE / "g9_f0_giong.json"
DUYET = HERE / "g9_cap_da_duyet.json"


def rjson(p, d=None):
    p = Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else d


def f0(path):
    """Trung vị F0 (Hz) của khung có tiếng; None nếu quá ít khung."""
    import librosa, numpy as np
    x, sr = librosa.load(path, sr=16000)
    f = librosa.yin(x, fmin=60, fmax=500, sr=sr, frame_length=1024, hop_length=256)
    r = librosa.feature.rms(y=x, frame_length=1024, hop_length=256)[0]
    n = min(len(f), len(r))
    k = (r[:n] > .03) & (f[:n] < 480) & (f[:n] > 62)
    return float(np.median(f[:n][k])) if k.sum() > 10 else None


def measure(d, items):
    """{vai: (trung vị F0, số câu)} từ file câu trong thư mục d."""
    it = [x for x in items if (Path(d) / x["file"]).exists()]
    with Pool(min(6, os.cpu_count() or 2)) as p:
        v = p.map(f0, [str(Path(d) / x["file"]) for x in it])
    by = collections.defaultdict(list)
    for x, y in zip(it, v):
        if y:
            by[x["role"]].append(y)
    return {k: (st.median(a), len(a)) for k, a in by.items()}, len(it)


def pairs(items):
    c = collections.Counter()
    for a, b in zip(items, items[1:]):
        if a["role"] != b["role"]:
            c[tuple(sorted((a["role"], b["role"])))] += 1
    return c


def approved(lang, rmap, a, b):
    goc = lambda r: rmap[r].replace("_PAD150", "")
    return any(x["lang"] == lang and set(x["clip"]) == {goc(a), goc(b)} for x in rjson(DUYET, []))


def judge(med, prs, duyet=lambda a, b: False):
    out = []
    for (a, b), n in sorted(prs.items()):
        d = abs(12 * math.log2(med[a] / med[b]))
        out.append({"cap": f"{a}-{b}", "cho_noi": n, "nua_cung": round(d, 2), "dat": d >= MIN_ST or duyet(a, b),
                    "tai_duyet": d < MIN_ST and duyet(a, b)})
    return out


def show(rows, med, src):
    print("  F0:", " · ".join(f"{k} {v:.1f} Hz" for k, v in sorted(med.items())), f"({src})")
    for r in rows:
        t = "TRƯỢT" if not r["dat"] else "ĐẠT theo tai người dùng" if r["tai_duyet"] else ("ĐẠT, sát ngưỡng" if r["nua_cung"] < NEAR_ST else "ĐẠT")
        print(f"  {r['cap']:6s} cách {r['nua_cung']:5.2f} nửa cung · {r['cho_noi']} chỗ nối · {t}")
    ok = all(r["dat"] for r in rows)
    print(f"KẾT QUẢ: {'ĐẠT' if ok else 'TRƯỢT'} (ngưỡng {MIN_ST} nửa cung)", flush=True)
    return ok


def selftest():
    it = [{"role": r} for r in "HHDHC"]
    p = pairs(it)
    bad = p != {("D", "H"): 2, ("C", "H"): 1}
    r = {x["cap"]: x["dat"] for x in judge({"H": 100, "D": 100 * 2 ** (-3.99 / 12), "C": 100 * 2 ** (4.01 / 12)}, p)}
    bad += r != {"D-H": False, "C-H": True}
    bad += not judge({"H": 100, "D": 100}, {("D", "H"): 1}, lambda a, b: True)[0]["dat"]
    print("selftest:", "ĐẠT" if not bad else "TRƯỢT")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pre", action="store_true")
    ap.add_argument("--probe", help="thư mục câu đọc thử, dùng cùng --pre")
    ap.add_argument("--ids-out", help="nơi ghi mã câu cần đọc thử")
    ap.add_argument("--dir", help="thư mục file câu (mặc định bộ chính của tập)")
    ap.add_argument("--json", help="ghi kết quả ra file")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    ep, lang = os.environ["AE_EP"], os.environ.get("AE_LANG", "vi")
    suf = {"vi": "", "en": "_EN", "ja": "_JA"}[lang]
    sys.path.insert(0, str(HERE))
    import tts_sentences as TS                 # vai đã đổi N → N1/N2 theo edition.py
    items = [dict(id=x["id"], role=x["role"], file="s{}_{}_{:02d}.wav".format(
        *x["id"].split("#")[0].split("."), int(x["id"].split("#")[1]))) for x in TS.plan_items()]
    rmap = rjson(HERE / f"g9_role_map{suf}_t{ep}.json")
    if not items or not rmap:
        print("thiếu kịch bản hoặc bảng gán vai của tập"); return 2
    prs, roles = pairs(items), sorted({x["role"] for x in items})
    cache = rjson(CACHE, {})
    key = lambda r: f"{lang}/{rmap[r]}"
    print(f"Tập {ep} · {lang} · khoảng cách giọng {'TRƯỚC khi sinh' if a.pre else 'trên bản đã sinh'}")

    def store(m, src):
        for r, (f, n) in m.items():
            if n >= MIN_CAU:
                cache[key(r)] = {"f0": round(f, 1), "cau": n, "nguon": src, "ngay": time.strftime("%Y-%m-%d")}
        CACHE.write_text(json.dumps(cache, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")

    if a.pre:
        moi = [x for x in items if key(x["role"]) not in cache]      # chỉ đo vai chưa có số đo
        thu = measure(a.probe, moi)[0] if a.probe else {}
        store(thu, f"đọc thử Tập {ep}")
        thieu = [r for r in roles if key(r) not in cache]
        if thieu:
            ids = [x["id"] for r in thieu for x in [y for y in items if y["role"] == r][:N_THU]]
            if a.ids_out:
                Path(a.ids_out).write_text("\n".join(ids) + "\n", encoding="utf-8")
            print(f"  chưa có số đo: {', '.join(f'{r} ({rmap[r]})' for r in thieu)} ⇒ cần đọc thử {len(ids)} câu")
            return 2 if a.probe else 3
        med, src = {r: cache[key(r)]["f0"] for r in roles}, "số đo đã lưu"
    else:
        d = Path(a.dir) if a.dir else HERE / f"audio_s_higgs{suf}_t{ep}"
        m, n = measure(d, items)
        if n < len(items) or set(roles) - set(m):
            print(f"  chỉ có {n}/{len(items)} file câu, hoặc có vai không đo được ⇒ không kết luận"); return 2
        store(m, f"Tập {ep}")
        med, src = {k: v[0] for k, v in m.items()}, f"{n} câu"
    rows = judge(med, prs, lambda a, b: approved(lang, rmap, a, b))
    ok = show(rows, med, src)
    if a.json:
        Path(a.json).write_text(json.dumps({"dat": ok, "f0": {k: round(v, 1) for k, v in med.items()}, "cap": rows},
                                           ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
