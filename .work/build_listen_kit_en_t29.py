#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng KIT NGHE MÙ cho Tập 29 bản EN (AGENTS Q1/Q2 — người nghe mù).

    python3 .work/build_listen_kit_en_t29.py

Kit EN: 5 vai × 2 câu, thứ tự xoay ngẫu nhiên có seed cố định, nối cách nhau 0,7 s
        → hỏi "có mấy người nói? mỗi người nghe thế nào?"
Ghi đáp án khoá ra file riêng (KHÔNG đưa vào prompt).
"""
import json
import pathlib
import random
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "audio_s_higgs_EN_t29"
OUT = HERE / "listen_kit_t29"
OUT.mkdir(parents=True, exist_ok=True)
SR = 24000
GAP = 0.7

# Cùng bộ câu dùng cho kit JA để so sánh chéo 3 ngôn ngữ
IDS = ["1.07#1", "3.03#1", "1.02#1", "4.07#1", "1.10#1",
       "5.05#9", "1.07#7", "5.04#7", "5.03#4", "4.07#8"]


def load(sid):
    ma, k = sid.split("#")
    a, b = ma.split(".")
    p = SRC / f"s{a}_{b}_{int(k):02d}.wav"
    with wave.open(str(p), "rb") as wf:
        d = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    return d.astype(np.float32) / 32768.0


def save(name, chunks):
    n = sum(len(c) for c in chunks) + int(GAP * SR) * (len(chunks) - 1)
    out = np.zeros(n, dtype=np.float32)
    i = 0
    for k, c in enumerate(chunks):
        out[i:i + len(c)] = c
        i += len(c) + int(GAP * SR)
    out = np.clip(out, -1, 1)
    with wave.open(str(OUT / name), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((out * 32767).astype(np.int16).tobytes())
    print(f"  {name}: {len(out)/SR:.1f} s · {len(chunks)} đoạn")


man = json.loads((SRC / "higgs_manifest.json").read_text(encoding="utf-8"))
by_role = {}
for sid, r in man.items():
    by_role.setdefault(r["role"], []).append(sid)

picks = []
for role in ("N1", "C", "H", "N2", "D"):
    ids = sorted(by_role[role])
    # chọn 2 câu đầu theo thứ tự mã, ưu tiên cặp đã dùng ở kit JA nếu có
    ids_j = [i for i in IDS if i in ids]
    chosen = (ids_j[:2] if len(ids_j) >= 2 else ids[:2])
    picks += [(role, chosen[0]), (role, chosen[1])]

rng = random.Random(20261126)
rng.shuffle(picks)
print("Kit EN — 5 vai × 2 câu, thứ tự xoay (seed 20261126):")
print("   thứ tự:", ", ".join(f"{r}:{s}" for r, s in picks))
save("EN_tach_bach.wav", [load(s) for _, s in picks])

json.dump([{"role": r, "id": s} for r, s in picks],
          (OUT / "EN_dap_an_khoa.json").open("w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\nĐầu ra: {OUT}/EN_tach_bach.wav")
