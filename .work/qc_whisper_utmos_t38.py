#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo Whisper CER + UTMOSv2 MOS (device='cpu', M5) cho Tập 38 (VI, EN, JA)."""
import json
import pathlib
import re
import unicodedata
import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel
import utmosv2

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

LANGS = [
    ("vi", "vi", WORK / "audio_s_higgs_t38", WORK / "kaggle_higgs/higgs_payload_t38.json"),
    ("en", "en", WORK / "audio_s_higgs_EN_t38", WORK / "kaggle_higgs/higgs_payload_EN_t38.json"),
    ("ja", "ja", WORK / "audio_s_higgs_JA_t38", WORK / "kaggle_higgs/higgs_payload_JA_t38.json"),
]


def norm_text(s, lang):
    s = unicodedata.normalize("NFC", s).lower()
    if lang == "ja":
        s = re.sub(r"[^\w\u3040-\u30ff\u4e00-\u9fff]", "", s)
    else:
        s = re.sub(r"[^\w\s]", " ", s)
        s = re.sub(r"\s+", " ", s).strip()
    return s


def cer(ref, hyp):
    if not ref:
        return 0.0
    m, n = len(ref), len(hyp)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev, dp[0] = dp[0], i
        for j in range(1, n + 1):
            cur = dp[j]
            cost = 0 if ref[i - 1] == hyp[j - 1] else 1
            dp[j] = min(dp[j] + 1, dp[j - 1] + 1, prev + cost)
            prev = cur
    return dp[n] / m


def main():
    print("Loading Whisper base (cpu, int8)...")
    w_model = WhisperModel("base", device="cpu", compute_type="int8")
    print("Loading UTMOSv2 (device='cpu', M5)...")
    u_model = utmosv2.create_model(pretrained=True, device="cpu")

    report_lines = [
        "# BÁO CÁO QC AUDIO HIGGS V3 — TẬP 38 (VI / EN / JA)",
        "",
        "Kiểm định độc lập bằng **Whisper Base (CER)** và **UTMOSv2 (MOS, device='cpu')**.",
        "",
        "| Ngôn ngữ | Số câu | CER trung bình | Câu CER > 2% | UTMOS trung bình | UTMOS min | UTMOS max |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]

    details = []
    for code, wlang, adir, ppath in LANGS:
        payload = json.loads(ppath.read_text(encoding="utf-8"))
        items = payload["items"] if isinstance(payload, dict) else payload
        cers = []
        mos_list = []
        high_cer = []
        print(f"=== QC {code.upper()} ({len(items)} cau) ===")
        for idx, it in enumerate(items, 1):
            sid = it["id"]
            ma, k = sid.split("#")
            wav_p = adir / f"s{ma.replace('.', '_')}_{int(k):02d}.wav"
            ref = norm_text(it.get("text_plain", it["text"]), code)
            segs, _ = w_model.transcribe(str(wav_p), language=wlang, beam_size=1)
            hyp = norm_text(" ".join(s.text for s in segs), code)
            c = cer(ref, hyp)
            cers.append(c)
            if c > 0.02:
                high_cer.append((sid, it["role"], round(c * 100, 2)))

            mos = float(u_model.predict(input_path=str(wav_p), device="cpu"))
            mos_list.append(mos)
            if idx % 60 == 0:
                print(f"  [{idx}/{len(items)}] avg CER={np.mean(cers)*100:.2f}%, avg MOS={np.mean(mos_list):.3f}")

        avg_cer = np.mean(cers) * 100
        avg_mos = np.mean(mos_list)
        min_mos = np.min(mos_list)
        max_mos = np.max(mos_list)
        report_lines.append(
            f"| **{code.upper()}** | {len(items)} | {avg_cer:.2f}% | {len(high_cer)} | {avg_mos:.3f} | {min_mos:.3f} | {max_mos:.3f} |"
        )
        high_cer.sort(key=lambda x: -x[2])
        details.append(f"## {code.upper()} — Top câu CER > 2% ({len(high_cer)}/{len(items)})")
        for sid, role, pct in high_cer[:10]:
            details.append(f"- `{sid}` ({role}): {pct}%")
        details.append("")

    out_md = ROOT / "02_SAN_XUAT/Ho_So_Toi_Pham/Tap38/BaoCao_QC_Audio_Higgs_Tap38.md"
    out_md.write_text("\n".join(report_lines + [""] + details), encoding="utf-8")
    print(f"Saved report: {out_md}")


if __name__ == "__main__":
    main()
