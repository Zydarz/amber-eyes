#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng KIT NGHE MÙ cho Tập 29 bản VI (AGENTS Q1/Q2 — người nghe mù, KHÔNG nói trước đáp án).

    python3 .work/build_listen_kit_t29.py

Kit A (câu bị cờ): s4_11_01 + 2 câu H khác → hỏi "cùng một người? có câu nào bị cắt cụt / lặp?"
Kit B (tách bạch vai): 5 vai × 2 câu, XOAY NGẪU NHIÊN có seed cố định, nối cách nhau 0,5 s
                      → hỏi "có mấy người nói? mỗi người nghe thế nào?"
"""
import json
import pathlib
import random
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "audio_s_higgs_t29"
OUT = HERE / "listen_kit_t29"
OUT.mkdir(parents=True, exist_ok=True)
SR = 24000
GAP = 0.5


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

print("Kit A — câu bị cờ M3b + 2 câu H đối chiếu:")
save("A_cau_bi_co.wav", [load("4.11#1"), load("4.11#2"), load("4.11#4")])

print("Kit B — 5 vai × 2 câu, thứ tự xoay ngẫu nhiên (seed 20261126):")
rng = random.Random(20261126)
picks = []
for role in ("H", "D", "C", "N1", "N2"):
    ids = sorted(by_role[role])
    picks += [(role, ids[0]), (role, ids[len(ids) // 2])]
rng.shuffle(picks)
print("   thứ tự:", ", ".join(f"{r}:{s}" for r, s in picks))
save("B_tach_bach_vai.wav", [load(s) for _, s in picks])

json.dump([{"role": r, "id": s} for r, s in picks], (OUT / "B_dap_an_khoa.json").open("w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"\nĐầu ra: {OUT}")
