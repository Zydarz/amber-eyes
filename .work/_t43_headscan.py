#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quét ĐẦU CÂU của toàn bộ bộ audio Tập 43 (JA) bằng NGHE THẬT (M3e).

Vì sao phải nghe:
  - Whisper TỰ ĐIỀN CHỈNH từ bị cắt (ngữ cảnh Nhật) ⇒ CER 0 %, M3b OK ⇒
    KHÔNG có phép đo văn bản nào bắt được lỗi này.
  - Đã xác nhận 6/21 câu nghe thật bị cắt đầu (2.05#4, 1.04#6, 2.04#9,
    2.09#2, 2.04#1, 4.03#3) ⇒ lỗi HỆ THỐNG, không phải lỗi rơi rải.

Cách làm:
  1. Cắt 1,6 s ĐẦU mỗi câu → /tmp/ja_heads/<id>_head.wav
  2. Upload + gọi connector__matrix__audios_understand (tối đa 10/lần)
  3. Hỏi: đoạn này bắt đầu GIỮA CHỪNG một từ (thiếu âm đầu) hay bắt đầu sạch?
  4. Ghi kết quả từng câu vào .work/_t43_headscan_<lang>.jsonl

Dùng:  python3 .work/_t43_headscan.py ja
"""
import json
import pathlib
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
MT = shutil.which("mcode-tools")
LANG = sys.argv[1] if len(sys.argv) > 1 else "ja"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
DIR = HERE / f"audio_s_higgs{SUF}_t43"
CROP = pathlib.Path(f"/tmp/ja_heads_{LANG}")
OUT = HERE / f"_t43_headscan_{LANG}.jsonl"
BATCH = 10
CROP_SEC = 1.6

PROMPT = {
    "ja": ("この音声は日本語の文の【冒頭 1.6 秒】だけを切り出したものです。聞こえた 그대로書き起こしてください。"
           "この音は【語の途中（最初の音節が欠けている）】で始まっていますか、それとも【語の先頭できちんと】始まっていますか。"
           "また、本文の前にStandaloneな音や不成 слово，有没有独立的音節が先に出ていますか？簡潔に答えてください。"),
    "en": ("This is the FIRST 1.6 seconds of a spoken sentence. Transcribe exactly what you hear. "
           "Does it start IN THE MIDDLE OF A WORD (first syllable missing) or cleanly at a word start? "
           "Is there any standalone syllable before the main phrase? Answer briefly."),
}[LANG]


def make_crops():
    import wave
    CROP.mkdir(parents=True, exist_ok=True)
    man = json.loads((DIR / "higgs_manifest.json").read_text(encoding="utf-8"))
    for sid, v in man.items():
        fn = v.get("file")
        if not fn:
            continue
        src = DIR / fn
        dst = CROP / f"{sid}_head.wav"
        if dst.exists():
            continue
        try:
            w = wave.open(str(src))
            sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
            w2 = wave.open(str(dst), "wb")
            w2.setnchannels(ch); w2.setsampwidth(sw); w2.setframerate(sr)
            w2.writeframes(w.readframes(int(sr * CROP_SEC))); w2.close(); w.close()
        except Exception as e:
            print(f"  ! crop fail {sid}: {e}")
    return sorted(CROP.glob("*_head.wav"))


def upload(p, tries=4):
    last = ""
    for k in range(tries):
        r = subprocess.run([MT, "upload_temp_url", str(p)], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            try:
                return json.loads(r.stdout)["temp_url"]
            except Exception as e:
                last = f"parse {e}"
        else:
            last = f"rc={r.returncode} {r.stderr[:120]}"
        time.sleep(3 * (k + 1))
    raise RuntimeError(f"upload fail {p}: {last}")


def call(urls, tries=5):
    args = {"audio_info": [{"url": u, "mime_type": "audio/wav", "prompt": PROMPT} for u in urls]}
    f = pathlib.Path(f"/tmp/_headscan_args_{LANG}.json")
    f.write_text(json.dumps(args, ensure_ascii=False), encoding="utf-8")
    for k in range(tries):
        r = subprocess.run([MT, "connector", "call", "connector__matrix__audios_understand",
                            "--args-file", str(f)], capture_output=True, text=True)
        raw = r.stdout.strip()
        try:
            d = json.loads(raw)
        except Exception:
            d = None
        if d and d.get("results") is not None:
            return d["results"]
        if "rate limit" in raw.lower():
            time.sleep(25)
            continue
        print("   ! call:", raw[:200])
        time.sleep(10)
    return None


def verdict(desc):
    if not desc:
        return "UNKNOWN"
    t = desc.lower()
    cut = ("mid-word", "middle of a word", "missing", "clipped", "cut off", "truncated",
           "途中", "欠けて", "途中から")
    ok = ("starts cleanly", "cleanly", "先の頭", "きchein", "properly", "start clean")
    if any(k in t for k in cut) and not any(k in t for k in ("does not", "no, ", "not start")):
        return "CUT"
    for k in ok:
        if k in t:
            return "OK"
    if any(k in t for k in cut):
        return "CUT?"
    return "UNKNOWN"


def main():
    crops = make_crops()
    done = set()
    if OUT.exists():
        for line in OUT.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["id"])
    todo = [p for p in crops if p.name[:-len("_head.wav")] not in done]
    print(f"[{LANG}] {len(crops)} câu · còn {len(todo)} chưa quét", flush=True)
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        urls = []
        for p in batch:
            try:
                urls.append(upload(p))
            except Exception as e:
                print(f"  ! {p.name}: {e}")
        if not urls:
            continue
        res = call(urls)
        if res is None:
            print(f"  ! batch {i} thất bại — bỏ qua", flush=True)
            continue
        for p, r in zip(batch, res):
            sid = p.name[:-len("_head.wav")]
            desc = r.get("description", "") if r.get("success") else ""
            v = verdict(desc) if r.get("success") else "BLOCKED"
            with OUT.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({"id": sid, "verdict": v, "desc": desc[:600],
                                     "error": r.get("error", "")[:120]}, ensure_ascii=False) + "\n")
            print(f"  {sid:10} {v:8} {desc[:90]}", flush=True)
        time.sleep(12)
    print(f"\n-> {OUT}")


if __name__ == "__main__":
    main()
