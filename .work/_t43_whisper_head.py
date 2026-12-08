#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3e — phép đo TẤT ĐỊNH (cục bộ) cho lỗi ĐẦU CÂU BỊ CẮT — Tập 43.

Vì sao không dùng connector:
  - Model đa phương thức TỰ MÂU THUẪN trên cùng một file: 2.06#1 (VI) trả lời
    "bị cắt" ở lần 1 rồi "đầy đủ" ở lần 2; 1.02#1, 1.02#12 cũng đảo ngược.
  - Bộ lọc an toàn chặn ~45/240 câu VI, ~45/240 câu JA ⇒ không phủ được.
  ⇒ Dùng Whisper CHẠY LOCAL trên CROP 2,5 s ĐẦU file:
      (1) cắt 2,5 s đầu;
      (2) Whisper (faster-whisper base, CPU) chép nguyên văn đoạn crop
          ⇒ KHÔNG có ngữ cảnh câu để "đoán bù" từ bị cắt;
      (3) so vị trí của đoạn chép trong kịch bản (bằng bộ chuẩn hoá của ngôn ngữ):
            offset = 0  ⇒ đầu câu đầy đủ
            offset > 0  ⇒ ĐẦU BỊ CẮT MẤT (thiếu `offset` ký tự đầu)
      (4) UNKNOWN nếu không khớp được (đoạn chép rối quá) ⇒ chỉ dùng cho câu đã
          gắn cờ, không dùng để kết luận "sạch".

Dùng:  python3 .work/_t43_whisper_head.py vi|en|ja [ids.txt]
Kết quả: .work/_t43_whisper_head_<lang>.jsonl
"""
import difflib
import json
import pathlib
import sys
import time
import wave

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import vi_cer  # noqa: E402
import en_cer  # noqa: E402
import ja_cer  # noqa: E402

MOD = {"vi": vi_cer, "en": en_cer, "ja": ja_cer}
LANG = sys.argv[1] if len(sys.argv) > 1 else "vi"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
DIR = HERE / f"audio_s_higgs{SUF}_t43"
OUT = HERE / f"_t43_whisper_head_{LANG}.jsonl"
CROP = pathlib.Path(f"/tmp/wh_head_{LANG}")
CROP_SEC = 2.5
MODEL = "base"


def crop(src, dst):
    if dst.exists():
        return
    w = wave.open(str(src))
    sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
    o = wave.open(str(dst), "wb")
    o.setnchannels(ch); o.setsampwidth(sw); o.setframerate(sr)
    o.writeframes(w.readframes(int(sr * CROP_SEC))); o.close(); w.close()


def offset(ref, frag):
    """Vị trí trong kịch bản mà đoạn chép bắt đầu khớp (0 = đầu đầy đủ).

    Căn chỉnh MỜ (difflib) thay vì so khớp chính xác: Whisper hay đổi kanji/kana
    ("保重" thay "放縦", "運信" thay "純真") nên so chính xác thất bại.
    """
    mod = MOD[LANG]
    a = mod.norm_ref(ref or "")
    b = mod.norm_hyp((frag or "").lstrip(" .…·-–—\"“”「"))
    if not a or not b:
        return None
    min_n = 2 if LANG == "ja" else 3
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for i, j, n in sm.get_matching_blocks():
        if n >= min_n:
            return i
    return None


def main():
    ids = [x for x in pathlib.Path(sys.argv[2]).read_text().splitlines() if x.strip()] if len(sys.argv) > 2 else None
    man = json.loads((DIR / "higgs_manifest.json").read_text(encoding="utf-8"))
    cer_p = HERE / f"higgs_cer_rows_{ {'vi': 't43', 'en': 'EN_t43', 'ja': 'JA_t43'}[LANG] }.json"
    cer = {r["id"]: r for r in json.loads(cer_p.read_text(encoding="utf-8"))}
    done = set()
    if OUT.exists():
        for line in OUT.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["id"])
    todo = ids if ids is not None else sorted(man.keys())
    todo = [i for i in todo if i not in done]
    CROP.mkdir(parents=True, exist_ok=True)
    print(f"[{LANG}] {len(todo)} câu cần đo", flush=True)

    import whisper_fast as whisper  # noqa: PLC0415
    model = whisper.load_model(MODEL, device="cpu")
    t0 = time.time()
    for n, sid in enumerate(todo, 1):
        fn = man[sid].get("file")
        dst = CROP / f"{sid}_head.wav"
        crop(DIR / fn, dst)
        res = model.transcribe(str(dst), language={"vi": "vi", "en": "en", "ja": "ja"}[LANG],
                               beam_size=1, without_timestamps=True)
        # whisper_fast trả dict; faster-whisper gốc trả generator
        if isinstance(res, dict):
            segs = res.get("segments", [])
        else:
            segs = list(res)
        frag = " ".join(getattr(s, "text", s.get("text", "") if isinstance(s, dict) else "").strip()
                        for s in segs).strip()
        off = offset(cer.get(sid, {}).get("text", ""), frag)
        v = "UNKNOWN" if off is None else ("CUT" if off >= 2 else "OK")
        with OUT.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"id": sid, "verdict": v, "offset": off, "frag": frag[:120],
                                 "ref": cer.get(sid, {}).get("text", "")[:120]},
                                ensure_ascii=False) + "\n")
        if n % 20 == 0 or v == "CUT":
            print(f"  [{n}/{len(todo)}] {sid:10} {v:8} off={off} frag={frag[:40]!r}", flush=True)
    print(f"xong sau {(time.time()-t0)/60:.1f} phút -> {OUT}")


if __name__ == "__main__":
    main()
