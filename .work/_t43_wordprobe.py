#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3h — phép đo TỪ ĐẦU: audio có BẮT ĐẦU ĐÚNG TỪ ĐẦU TIÊN của kịch bản không?

Vì sao cần (08/12/2026): câu hỏi "âm đầu có bị cắt giữa chừng từ không?" của
model đa phương thức TRẢ LỜI SAI khi lỗi cắt rơi đúng vào RANH GIỚI TỪ:
audio bắt đầu bằng "moment..." thay vì "The moment..." ⇒ nghe vẫn là đầu trọn
vẹn của một từ ⇒ model trả lời "OK" ⇒ lọt vào master.

Phép đo này hỏi thẳng: "từ đầu tiên trong kịch bản có được nghe thấy ở đầu
audio không?" + "từ đầu tiên bạn nghe được là gì?" ⇒ 2 câu hỏi độc lập,
không dựa vào tự đánh giá "bắt đầu giữa từ".

Dùng:  python3 .work/_t43_wordprobe.py <vi|en|ja> <vartag> <ids.txt>
Kết quả: .work/_t43_wordprobe_<lang>_var<vartag>.jsonl
"""
import json
import pathlib
import shutil
import subprocess
import sys
import time
import wave

HERE = pathlib.Path(__file__).resolve().parent
MT = shutil.which("mcode-tools")
LANG = sys.argv[1] if len(sys.argv) > 1 else "en"
VARTAG = sys.argv[2] if len(sys.argv) > 2 else "9"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
TAG = {"vi": "t43", "en": "EN_t43", "ja": "JA_t43"}[LANG]
DIR = HERE / f"audio_s_higgs{SUF}_t43_var{VARTAG}"
OUT = HERE / f"_t43_wordprobe_{LANG}_var{VARTAG}{sys.argv[4] if len(sys.argv) > 4 else ''}.jsonl"
CROP = pathlib.Path(f"/tmp/wordprobe_{LANG}_v{VARTAG}")
CROP_SEC = 2.5
BATCH = 10

PROMPT = {
    "en": ("This is ONLY the FIRST 2.5 SECONDS of a spoken sentence. The sentence is supposed to "
           "BEGIN with the word: «{W}». Listen to the very first sound of this audio.\n"
           "Answer in this exact format:\n"
           "FIRST_WORD: <the very first word you actually hear>\n"
           "HAS_WORD: YES if you clearly hear the word «{W}» spoken at the very beginning, "
           "NO if the audio does not begin with that word (it starts with a different word, or "
           "starts in the middle of a word)\n"
           "ONE_LINE: <one short sentence saying what the audio actually starts with>"),
    "ja": ("この音声は日本語の文の【冒頭 2,5 秒】だけを切り出したものです。この文は「{W}」という"
           "音で始まるはずです。冒頭の最初の音を，注意深く聴いてください。\n"
           "次の形式で答えてください：\n"
           "FIRST_WORD: <実際に冒頭に聞こえる最初の音（かな）>\n"
           "HAS_WORD: 「{W}」の音が冒頭にしっかり聞こえるなら YES、冒頭がその音で始まっていない"
           "（別の音から始まっている、または音節の途中から始まっている）なら NO\n"
           "ONE_LINE: <冒頭に実際に聞こえる音を1文で>"),
    "vi": ("Đây chỉ là phần ĐẦU 2,5 GIÂY của một câu nói. Câu này lẽ ra phải BẮT ĐẦU bằng từ: "
           "«{W}». Hãy lắng nghe kỹ âm đầu tiên của đoạn âm thanh này.\n"
           "Trả lời đúng định dạng:\n"
           "FIRST_WORD: <từ đầu tiên bạn thực sự nghe thấy>\n"
           "HAS_WORD: YES nếu bạn nghe rõ từ «{W}» ngay đầu câu, NO nếu đoạn âm thanh không bắt "
           "đầu bằng từ đó (bắt đầu bằng từ khác, hoặc bắt đầu giữa chừng một từ)\n"
           "ONE_LINE: <một câu ngắn nói âm thanh thực sự bắt đầu bằng gì>"),
}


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


def call(items, tries=8):
    args = {"audio_info": [{"url": u, "mime_type": "audio/wav", "prompt": p}
                           for u, p in items]}
    f = pathlib.Path(f"/tmp/_wordprobe_args_{LANG}_{VARTAG}.json")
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


def parse(desc):
    """Rút FIRST_WORD / HAS_WORD từ mô tả."""
    up = (desc or "").upper()
    fw, hw = "", ""
    for line in (desc or "").splitlines():
        s = line.strip()
        if s.upper().startswith("FIRST_WORD"):
            fw = s.split(":", 1)[-1].strip(" *`「」\"'")
        if s.upper().startswith("HAS_WORD"):
            hw = s.split(":", 1)[-1].strip(" *`「」\"'")
    if not hw:
        hw = "YES" if "YES" in up else ("NO" if "NO" in up else "")
    return fw, hw


def main():
    ids = [x for x in pathlib.Path(sys.argv[3]).read_text().splitlines() if x.strip()]
    man = json.loads((DIR / "higgs_manifest.json").read_text(encoding="utf-8"))
    cer = {r["id"]: r for r in json.loads(
        (HERE / f"higgs_cer_rows_{TAG}.json").read_text(encoding="utf-8"))}
    CROP.mkdir(parents=True, exist_ok=True)
    rec = {}
    for i in range(0, len(ids), BATCH):
        batch = ids[i:i + BATCH]
        items, meta = [], []
        for sid in batch:
            ref = cer.get(sid, {}).get("text", "")
            w = (ref.strip().split(" ")[0] if LANG == "en"
                 else ref.strip()[:3] if LANG == "ja"
                 else ref.strip().split(" ")[0])
            fn = man[sid].get("file")
            dst = CROP / f"{sid}_head.wav"
            try:
                crop(DIR / fn, dst)
                url = upload(dst)
            except Exception as e:
                print(f"  ! {sid}: {e}", flush=True)
                continue
            items.append((url, PROMPT[LANG].replace("{W}", w)))
            meta.append((sid, w))
        if not items:
            continue
        res = call(items)
        if res is None:
            print(f"  ! batch {i} lỗi", flush=True); continue
        for (sid, w), r in zip(meta, res):
            desc = r.get("description", "") if r.get("success") else ""
            fw, hw = parse(desc)
            rec[sid] = {"id": sid, "expect_word": w, "first_word": fw, "has_word": hw,
                        "desc": desc[:700]}
            print(f"  {sid}: expect={w!r} heard={fw!r} HAS_WORD={hw}", flush=True)
        time.sleep(6)
    with OUT.open("w", encoding="utf-8") as fh:
        for sid in sorted(rec):
            fh.write(json.dumps(rec[sid], ensure_ascii=False) + "\n")
    print(f"-> {OUT}")


if __name__ == "__main__":
    main()
