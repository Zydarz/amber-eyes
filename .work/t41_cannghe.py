#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh CanNghe_<dir>_higgs.md từ timeline THẬT + báo cáo CER/MOS (sau khi dựng master).

    AE_EP=41 AE_LANG=vi python3 .work/t41_cannghe.py
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import edition as ED  # noqa: E402

LANG = os.environ.get("AE_LANG", "vi").strip().lower()
EP = ED.EPN
QC = HERE / f"quality_qc_utmos_ep{EP}_{LANG}.json"
TL = json.loads(ED.w("timeline_s.json").read_text(encoding="utf-8"))
rows = json.loads(QC.read_text(encoding="utf-8"))

TXT = {
    "vi": dict(title="# Câu cần nghe — Tập {ep} (Higgs Audio v3) — {date}\n",
               head="Dự kiến Master: `{master}` · {total:.1f} s (~{mins:.1f} min) · {n} câu · lời đầu {first} s · lời cuối {last:.1f} s",
               cols="| Mốc | Câu | Vai | CER | MOS | Câu gốc | ASR nghe được | Ghi chú |",
               note="Nghe xác nhận"),
    "en": dict(title="# Lines to check — Episode {ep} (Higgs Audio v3) — {date}\n",
               head="Target master: `{master}` · {total:.1f} s (~{mins:.1f} min) · {n} cues · first voice {first} s · last voice {last:.1f} s",
               cols="| Time | ID | Role | CER | MOS | Source line | ASR heard | Note |",
               note="Listen to confirm"),
    "ja": dict(title="# 確認が必要な文 — 第{ep}話 JA (Higgs Audio v3) — {date}\n",
               head="マスター目標: `{master}` · {total:.1f} 秒 (~{mins:.1f} 分) · {n} cues · 最初の声 {first} 秒 · 最後の声 {last:.1f} 秒",
               cols="| 時間 | ID | 役割 | CER | MOS | 原文 | ASR認識結果 | 備考 |",
               note="要確認"),
}
t = TXT[LANG]
times = {it["id"]: it["start"] for it in TL["items"]}
CER_SEL = 0.02 if LANG == "en" else 0.15   # ngưỡng multi-take theo QUY_TAC_HIGGS_MAC §6.4
# UTMOSv2 chấm tiếng Việt/Nhật thấp có hệ thống trên bộ giọng này (VI TB 2,65 · JA TB 3,06
# so với EN 3,38; mọi tập VI trước đây đều 2,56–2,63) ⇒ với VI/JA chỉ lọc MOS rất thấp (<2,2)
MOS_SEL = 3.0 if LANG == "en" else 2.2
sel = [r for r in rows if r.get("cer", 0) > CER_SEL or r.get("utmos", 0) < MOS_SEL]
# M3b gắn NGHE (dài bất thường nhưng không câm) cũng phải vào danh sách nghe
qc_p = Path(__file__).resolve().parent / (f"audio_s_higgs_{LANG.upper()}_t{EP}" if LANG != "vi"
                                         else f"audio_s_higgs_t{EP}") / "qc_voice_sentence.json"
if qc_p.exists():
    items = json.loads(qc_p.read_text(encoding="utf-8"))["items"]
    # JA: M3b ước lượng thời lượng theo số TỪ (tiếng Nhật không có dấu cách ⇒ words=2) nên
    # mọi câu đều bị gắn NGHE "dài …/dự kiến …" — đó là lỗi của phép ước lượng, không phải
    # tín hiệu chất lượng ⇒ bỏ khỏi danh sách nghe (đã ghi rõ trong báo cáo QC).
    nghe = {r["id"] for r in items if r["verdict"] == "NGHE"
            and not (LANG == "ja" and any("dự kiến" in w for w in r.get("why", [])))}
    have = {r["id"] for r in sel}
    sel += [r for r in rows if r["id"] in nghe and r["id"] not in have]
sel.sort(key=lambda r: times.get(r["id"], 0))
out = [t["title"].format(ep=EP, date=__import__("time").strftime("%d/%m/%Y" if LANG != "en" else "%Y/%m/%d"))]
out.append(t["head"].format(master=str(ED.OUT_DIR / (ED.MASTER + ".mp3")), total=TL["total"],
                            mins=TL["total"] / 60, n=len(TL["items"]),
                            first=TL["items"][0]["start"], last=TL["items"][-1]["end"]))
out += [t["cols"], "|---|---|---|---:|---:|---|---|---|"]
for r in sel:
    s = times.get(r["id"], 0.0)
    ts = f"{int(s // 60)}:{s % 60:05.2f}"
    out.append("| {ts} | {id} | {role} | {cer:.1f}% | {mos:.2f} | {orig} | {asr} | {note} |".format(
        ts=ts, id=r["id"], role=r.get("role", ""), cer=r.get("cer", 0) * 100,
        mos=r.get("utmos", 0), orig=r.get("orig_text", "").replace("|", r"\|"),
        asr=r.get("asr_text", "").replace("|", r"\|"), note=t["note"]))
p = ED.OUT_DIR / f"CanNghe_{ED.EP['dir']}_higgs.md"
p.write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"{len(sel)}/{len(rows)} câu -> {p}")
