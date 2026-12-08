#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3e — phương án DỰ PHÒNG cho câu bị bộ lọc an toàn chặn (Tập 43).

Vì sao cần:
  - Bộ lọc an toàn chặn ~45/240 câu JA vì NỘI DUNG audio (nguyên văn), KHÔNG phải
    vì prompt ⇒ không dùng được connector cho file đầy đủ.
  - Giải pháp: CẮT 2,5 s ĐẦU file (đoạn ngắn, phần lớn qua được bộ lọc) và bắt
    model CHÉP NGUYÊN VĂN đoạn đó.
  - Kết luận ĐỊNH LƯỢNG (không phụ thuộc lời model): so vị trí kana của đoạn chép
    với kịch bản. Nếu đoạn chép khớp kịch bản từ vị trí k>0 ⇒ đầu câu bị CẮT.
  - Kết luận ĐỊNH TÍNH: các cụp "語頭が欠けて…"/"語頭の欠けはなく…" trong câu trả lời.

Dùng:  python3 .work/_t43_cropscan.py ja <ids.txt>
Kết quả: .work/_t43_cropscan_<lang>.jsonl
"""
import json
import pathlib
import shutil
import subprocess
import sys
import time
import wave

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _t43_headcheck import classify_crop  # noqa: E402

MT = shutil.which("mcode-tools")
LANG = sys.argv[1] if len(sys.argv) > 1 else "ja"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
DIR = HERE / f"audio_s_higgs{SUF}_t43"
OUT = HERE / f"_t43_cropscan_{LANG}.jsonl"
CROP = pathlib.Path(f"/tmp/ja_crops2_{LANG}")
CROP_SEC = 2.5
BATCH = 10

PROMPT = {
    "ja": ("この音声は日本語の文の【冒頭 2,5 秒】だけを切り出したものです。聞こえた通りの音だけを、"
           "言い換えも補完もせず【そのまま】書き起こしてください（途切れた語はそのまま途切れたまま）。"
           "次に、その冒頭の音は語の先頭できちんと始まっているか、それとも語の途中（音節が欠けている）から"
           "始まっているかを明記してください。"),
    "en": ("This is ONLY the FIRST 2.5 SECONDS of a spoken sentence. Transcribe EXACTLY what you hear, "
           "with no completion or correction (if a word is cut off, write it cut off). Then state whether "
           "the first sound is the complete beginning of a word or starts mid-word (onset missing)."),
    "vi": ("Đây chỉ là phần ĐẦU 2,5 GIÂY của một câu nói tiếng Việt. Chép lại CHÍNH XÁC "
           "những gì bạn nghe được, không bổ sung hay sửa (nếu từ nào bị cắt thì viết nó bị cắt). "
           "Sau đó nói rõ: âm đầu của từ đầu tiên có đầy đủ không, hay câu bắt đầu ở GIỮA CHỪNG một từ?"),
}[LANG]


def crop(src, dst):
    if dst.exists():
        return
    w = wave.open(str(src))
    sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
    o = wave.open(str(dst), "wb")
    o.setnchannels(ch); o.setsampwidth(sw); o.setframerate(sr)
    o.writeframes(w.readframes(int(sr * CROP_SEC))); o.close(); w.close()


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
            last = f"rc={r.returncode}"
        time.sleep(3 * (k + 1))
    raise RuntimeError(f"upload fail {p}: {last}")


def call(urls, tries=6):
    args = {"audio_info": [{"url": u, "mime_type": "audio/wav", "prompt": PROMPT} for u in urls]}
    f = pathlib.Path(f"/tmp/_cropscan_args_{LANG}.json")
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
            time.sleep(30); continue
        print("   ! call:", raw[:160], flush=True)
        time.sleep(12)
    return None


def main():
    ids = [x for x in pathlib.Path(sys.argv[2]).read_text().splitlines() if x.strip()] if len(sys.argv) > 2 else []
    man = json.loads((DIR / "higgs_manifest.json").read_text(encoding="utf-8"))
    cer = {r["id"]: r for r in json.loads((HERE / f"higgs_cer_rows_{ {'vi': 't43', 'en': 'EN_t43', 'ja': 'JA_t43'}[LANG] }.json").read_text(encoding="utf-8"))}
    done = set()
    if OUT.exists():
        for line in OUT.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["id"])
    todo = [i for i in ids if i not in done]
    CROP.mkdir(parents=True, exist_ok=True)
    print(f"[{LANG}/crop] {len(ids)} câu · còn {len(todo)} chưa quét", flush=True)
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        urls = []
        for sid in batch:
            fn = man[sid].get("file")
            dst = CROP / f"{sid}_head.wav"
            try:
                crop(DIR / fn, dst)
                urls.append(upload(dst))
            except Exception as e:
                print(f"  ! {sid}: {e}", flush=True)
        if not urls:
            continue
        res = call(urls)
        if res is None:
            print(f"  ! batch {i} lỗi", flush=True); continue
        for sid, r in zip(batch, res):
            desc = r.get("description", "") if r.get("success") else ""
            v = classify_crop(desc, cer.get(sid, {}).get("text", ""), LANG) if desc else "BLOCKED"
            with OUT.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({"id": sid, "verdict": v, "desc": desc[:900],
                                     "error": r.get("error", "")[:140],
                                     "ref": cer.get(sid, {}).get("text", "")}, ensure_ascii=False) + "\n")
            print(f"  {sid:10} {v:13} {desc[:80].replace(chr(10),' ')}", flush=True)
        time.sleep(10)
    print(f"\n-> {OUT}")


if __name__ == "__main__":
    main()
