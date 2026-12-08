#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3g — kiểm tra take MỚI bằng NGHE 2 LẦN, chỉ nhận khi CẢ HAI lần đều sạch (Tập 43).

Vì sao 2 lần: model đa phương thức TỰ MÂU THUẪN trên cùng một file (2.06#1 VI:
lần 1 "bị cắt" → lần 2 "đầy đủ"). ⇒ chỉ giữ kết luận mà 2 lần độc lập CÙNG KHUYẾN.

Phương pháp: CẮT 2,5 s ĐẦU take → chép nguyên văn + hỏi đầu có bị cắt không.
Dùng crop vì model nhìn thấy MẤT ÂM ĐẦU thì buộc phải chép ra phần vần
("…しんが", "…ưới", "…uing") — không có ngữ cảnh câu để đoán bù.

Dùng:  python3 .work/_t43_take_check.py <lang> <vartag> <ids.txt>
        (vartag = 9, 10, ...) — đọc take trong .work/audio_s_higgs<SUF>_t43_var<vartag>/
Kết quả: .work/_t43_takecheck_<lang>_var<vartag>.jsonl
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
VARTAG = sys.argv[2] if len(sys.argv) > 2 else "9"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
DIR = HERE / f"audio_s_higgs{SUF}_t43_var{VARTAG}"
OUT = HERE / f"_t43_takecheck_{LANG}_var{VARTAG}.jsonl"
CROP = pathlib.Path(f"/tmp/takecheck_{LANG}_v{VARTAG}")
CROP_SEC = 2.5
BATCH = 10
ROUNDS = 2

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


def call(urls, tries=8):
    args = {"audio_info": [{"url": u, "mime_type": "audio/wav", "prompt": PROMPT} for u in urls]}
    f = pathlib.Path(f"/tmp/_takecheck_args_{LANG}_{VARTAG}.json")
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
    ids = [x for x in pathlib.Path(sys.argv[3]).read_text().splitlines() if x.strip()]
    man = json.loads((DIR / "higgs_manifest.json").read_text(encoding="utf-8"))
    cer_p = HERE / f"higgs_cer_rows_{ {'vi': 't43', 'en': 'EN_t43', 'ja': 'JA_t43'}[LANG] }.json"
    cer = {r["id"]: r for r in json.loads(cer_p.read_text(encoding="utf-8"))}
    CROP.mkdir(parents=True, exist_ok=True)
    rec = {}
    for rd in range(1, ROUNDS + 1):
        for i in range(0, len(ids), BATCH):
            batch = ids[i:i + BATCH]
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
                print(f"  ! batch lần {rd} lỗi", flush=True); continue
            for sid, r in zip(batch, res):
                desc = r.get("description", "") if r.get("success") else ""
                v = classify_crop(desc, cer.get(sid, {}).get("text", ""), LANG) if desc else "BLOCKED"
                rec.setdefault(sid, {})[f"r{rd}"] = v
                rec[sid][f"desc_r{rd}"] = desc[:500]
            print(f"  lần {rd}: xong batch {i}", flush=True)
            time.sleep(8)
    with OUT.open("w", encoding="utf-8") as fh:
        for sid, d in rec.items():
            vs = [d.get("r1"), d.get("r2")]
            ok = all(v == "OK" for v in vs)
            fh.write(json.dumps({"id": sid, "v1": vs[0], "v2": vs[1], "accept": ok,
                                 "desc": d.get("desc_r1", "")[:900],
                                 "desc2": d.get("desc_r2", "")[:900]}, ensure_ascii=False) + "\n")
    acc = [s for s, d in rec.items() if all(d.get(k) == "OK" for k in ("r1", "r2"))]
    print(f"\n[{LANG}/var{VARTAG}] {len(ids)} take · 2 lần đều sạch: {len(acc)} → .work/_t43_accept_{LANG}_var{VARTAG}.txt")
    (HERE / f"_t43_accept_{LANG}_var{VARTAG}.txt").write_text("\n".join(sorted(acc)) + ("\n" if acc else ""),
                                                              encoding="utf-8")
    print(f"-> {OUT}")


if __name__ == "__main__":
    main()
