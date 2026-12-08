#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Xac minh noi dung giong doc bang ASR (cua so ngan) cho master audio TikTok JH.

H30: ASR tren file dai (>55 s) co the bo duoi => dung CUA SO 20,5 s, overlap 4 s,
     cua so cuoi neo vao cuoi file, gia lap theo (text, moc) < 0,6 s.
Kiem tra: so cau ASR nhan duoc vs so cau trong timeline; in cau bi thieu.

Usage: py -3 .work/_qc_tk_jh_asr.py [vi|en|ja]
"""
import json
import os
import pathlib
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = pathlib.Path(__file__).resolve().parent.parent
B = pathlib.Path(os.environ.get("AE_TK_JH_OUT") or
                 (ROOT / "02_SAN_XUAT" / "TIKTOK" / "TinNong_JensenHuang"))
WIN, OVERLAP = 20.5, 4.0
MIN_CHARS = 8
MODEL = os.environ.get("AE_ASR_MODEL", "base")
LOG = ROOT / ".work" / "_jh_asr_log.txt"


def log(msg):
    print(msg, flush=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(msg + "\n")


def read_pcm(path, sr=16000):
    p = subprocess.run([str(sorted((ROOT / ".work" / "ffmpeg").glob("*/bin/ffmpeg.exe"))[0]),
                        "-v", "error", "-i", str(path), "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"],
                       capture_output=True, check=True)
    import numpy as np
    return np.frombuffer(p.stdout, dtype=np.float32).copy()


def norm(s):
    keep = [c for c in s.lower() if c.isalnum() or c.isspace()]
    return " ".join("".join(keep).split())


def transcribe(model, seg):
    segments, _ = model.transcribe(seg, language=None, vad_filter=False,
                                   condition_on_previous_text=False, beam_size=5)
    return [(s.start, s.end, s.text.strip()) for s in segments]


def merge(parts):
    """Ghep cac doan cua so -> loai trung (text, moc) < 0,6 s."""
    out = []
    for st, en, tx in sorted(parts):
        n = norm(tx)
        if not n:
            continue
        dup = False
        for o in out:
            if abs(o["start"] - st) < 0.6 and norm(o["text"]) == n:
                dup = True
                break
        if not dup:
            out.append({"start": st, "end": en, "text": tx})
    return out


def main():
    langs = sys.argv[1:] or ["vi", "en", "ja"]
    from faster_whisper import WhisperModel
    log(f"=== bat dau ASR · model={MODEL} · {langs} ===")
    model = WhisperModel(MODEL, device="cpu", compute_type="int8", cpu_threads=2)
    grand_bad = 0
    for lang in langs:
        for k in range(1, 9):
            mp3 = B / lang / f"TK{k}_master_audio.mp3"
            tl = json.loads((B / lang / f"TK{k}_timeline.json").read_text(encoding="utf-8"))
            n_exp = len(tl["sentences"])
            audio = read_pcm(mp3)
            sr = 16000
            total = len(audio) / sr
            parts = []
            step = WIN - OVERLAP
            t = 0.0
            while t < total:
                end = min(total, t + WIN)
                seg = audio[int(t * sr):int(end * sr)]
                for st, en, tx in transcribe(model, seg):
                    parts.append((t + st, t + en, tx))
                if end >= total:
                    break
                t += step
            segs = merge(parts)
            n_asr = len(segs)
            log(f"{lang}/TK{k}: total={total:.2f}s  cau_timeline={n_exp}  cau_ASR={n_asr}"
                f"  {'OK' if n_asr >= n_exp else 'THIEU ' + str(n_exp - n_asr)}")
            if n_asr < n_exp:
                grand_bad += 1
                for s in segs:
                    log(f"    [{s['start']:6.2f}] {s['text'][:90]}")
    log(f"CLIP THIEU CAU: {grand_bad}")


if __name__ == "__main__":
    main()
