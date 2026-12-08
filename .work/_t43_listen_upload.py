#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tải file câu lên temp_url + dựng args cho connector__matrix__audios_understand.

Dùng:  python3 .work/_t43_listen_upload.py <lang> <out.json> <id1> [<id2> ...]
Mỗi id dạng "2.05#4" ⇒ file "s2_05_04.wav" trong .work/audio_s_higgs<SUF>_t43/
"""
import json
import pathlib
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
MT = shutil.which("mcode-tools")

LANG = sys.argv[1]
OUT = pathlib.Path(sys.argv[2])
IDS = sys.argv[3:]
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
DIR = HERE / f"audio_s_higgs{SUF}_t43"
# map id -> file theo MANIFEST (tên file có đệm 0: s2_05_04.wav), không tự dựng tên
_MAN = {}
_man_p = DIR / "higgs_manifest.json"
if _man_p.exists():
    _MAN = json.loads(_man_p.read_text(encoding="utf-8"))


def sid_to_file(sid):
    if sid in _MAN and _MAN[sid].get("file"):
        return _MAN[sid]["file"]
    cands = sorted(DIR.glob("s" + sid.replace("#", "_").replace(".", "_") + "*.wav"))
    return cands[0].name if cands else None

PROMPT = {
    "ja": ("この音声を説明してくださいMultipart。日本語で1文だけを滑らかに読んだ声ですか？"
           "それとも、繰り返し・音が壊れている・最後の一文の後に余計な言葉や音がありますか？"
           "途中に1秒以上の長い沈黙はありますか？簡潔に答えてください。余計な言葉があれば引用してください。"),
    "en": ("Describe this audio. Is it ONE clean sentence read by a single voice, or does it contain "
           "repetition, glitchy/garbled syllables, or EXTRA words AFTER the final sentence? "
           "Is there any long silence (>1s) in the middle? Answer concisely; if there are extra words at the end, quote them."),
    "vi": ("Mô tả audio này: có phải MỘT câu nói dỏng dạc bằng một giọng đọc không, hay có LẶP LỮI, "
           "âm thanh bị vỡ, hoặc có TỪ THỪA ở CUỐI câu không? Có khoảng câm dài (>1s) ở giữa không? "
           "Trả lời ngắn gọn; nếu có từ thừa ở cuối thì trích dẫn."),
}[LANG]


def upload(path, tries=4):
    last = ""
    for k in range(tries):
        r = subprocess.run([MT, "upload_temp_url", str(path)], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            try:
                return json.loads(r.stdout)["temp_url"]
            except Exception as e:
                last = f"parse: {e} | {r.stdout[:120]}"
        else:
            last = f"rc={r.returncode} err={r.stderr[:200]}"
        time.sleep(2 * (k + 1))
    raise SystemExit(f"upload thất bại {path}: {last}")


def main():
    audio = []
    for i in IDS:
        fn = sid_to_file(i)
        p = DIR / fn if fn else None
        if not p or not p.exists():
            print(f"  (bỏ qua {i}: không tìm thấy file)")
            continue
        audio.append({"url": upload(p), "mime_type": "audio/wav",
                      "prompt": f"[file {fn} = sentence {i}] {PROMPT}"})
    OUT.write_text(json.dumps({"audio_info": audio}, ensure_ascii=False), encoding="utf-8")
    print(f"-> {OUT}  ({len(audio)} mục)")


if __name__ == "__main__":
    main()
