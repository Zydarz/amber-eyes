#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh lại DUY NHẤT câu `TK1.01#5` bằng vai N2 (sau quyết định đổi vai 04/12/2026).

Không chạy lại cả 50 câu (sẽ ghi đè các bản multi-take đã chọn). Cùng công thức seed,
cùng tham số như `generate_higgs_prod_tk13_all.py`; file cũ dời vào `_truoc_doi_vai/`.

    /Users/duonganhhai/ai/.venv/bin/python .work/_tk13_regen_tk1_05_n2.py
"""
import hashlib
import json
import pathlib
import shutil
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generate_higgs_prod_tk13_all as G

TARGET = "TK1.01#5"


def main():
    from mlx_audio.tts.utils import load as load_higgs
    from mlx_audio.audio_io import write as audio_write

    print("[1/3] Nạp Higgs Audio v3...", flush=True)
    model = load_higgs("bosonai/higgs-audio-v3-tts-4b")

    for lang in ("vi", "en", "ja"):
        spec = json.loads(G.SPEC_FILES[lang].read_text(encoding="utf-8"))
        it = next(x for x in G.parse_items(spec) if x["id"] == TARGET)
        assert it["role"] == "N2", f"{lang}: vai chưa đổi ({it['role']})"
        text = G.spoken_text(it["text"], lang)
        wpath, tpath = G.ROLE_MAPS[lang]["N2"]
        ref_text = tpath.read_text(encoding="utf-8").strip()
        codes = model.encode_reference_audio(str(wpath))
        seed = int(hashlib.sha256(f"{TARGET}|N2|{wpath.name}|0.8|0".encode()).hexdigest()[:8], 16)

        out_dir = G.OUT_DIRS[lang]
        dst = out_dir / G.fname(TARGET)
        bak = out_dir / "_truoc_doi_vai"
        bak.mkdir(exist_ok=True)
        if dst.exists():
            shutil.copy2(dst, bak / dst.name)

        raw_out = HERE / "kaggle_higgs" / f"out_higgs_prod_tk13_{lang}"
        raw_out.mkdir(parents=True, exist_ok=True)
        t0 = time.time()
        res = list(model.generate(text=text, ref_audio_codes=codes, ref_text=ref_text,
                                  temperature=0.8, top_p=0.95, seed=seed,
                                  fade_in_ms=30.0, fade_out_ms=15.0))
        raw = raw_out / G.raw_fname(TARGET, "N2", wpath.name, 0)
        audio_write(str(raw), res[0].audio, 24000)
        G.trim_silence_tail(raw)
        shutil.copyfile(str(raw), str(dst))
        print(f"  [{lang}] {TARGET} N2 ({wpath.name}) {time.time()-t0:.1f}s → {dst.name}", flush=True)

        # cập nhật manifest: vai + thời lượng
        mp = out_dir / f"manifest_tk_t13_{lang}.json"
        man = json.loads(mp.read_text(encoding="utf-8"))
        import wave
        with wave.open(str(dst), "rb") as wf:
            dur = wf.getnframes() / wf.getframerate()
        for row in man:
            if row["id"] == TARGET:
                row["vai"] = "N2"
                row["dur"] = round(dur, 3)
                row["sha256"] = hashlib.sha256(dst.read_bytes()).hexdigest()[:16]
        mp.write_text(json.dumps(man, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"     manifest: vai=N2 · dur={dur:.3f}s", flush=True)

    print("[3/3] xong — chạy .work/qc_tk13_sentences.py --langs vi en ja, rồi dựng lại TK1.")


if __name__ == "__main__":
    main()
