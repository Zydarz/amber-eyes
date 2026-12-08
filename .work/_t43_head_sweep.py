#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CỔNG QC CUỐI (M3h) — quét đầu câu của TOÀN BỘ master (240 câu × mỗi ngôn ngữ).

Vì sao: các danh sách "đầu câu bị cắt" trước đây chỉ phủ những câu bị gắn cờ;
khoảng 25 % câu bị bộ lọc an toàn chặn khi nghe ⇒ **đầu câu của chúng chưa từng
được kiểm chứng**. Cổng này quét LẠI tất cả, trên file đã nhập master.

Vòng 1: hỏi cả 2 câu (HAS_WORD = từ đầu tiên của kịch bản có mặt không,
ONSET = âm đầu có bị cắt giữa từ không) cho 240 câu.
Vòng 2: chỉ chạy lại các câu VƯỢT NGƯỠNG để xác nhận (2 lần phải cùng kết luận).

Dùng:  python3 .work/_t43_head_sweep.py <vi|en|ja>
Kết quả: .work/_t43_headsweep_<lang>.jsonl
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
TAG = {"vi": "t43", "en": "EN_t43", "ja": "JA_t43"}[LANG]
DIR = HERE / f"audio_s_higgs{SUF}_t43"
OUT = HERE / f"_t43_headsweep_{LANG}.jsonl"
CROP = pathlib.Path(f"/tmp/headsweep_{LANG}")
CROP_SEC = 2.5
BATCH = 10

PROMPT = {
    "ja": ("この音声は日本語の文の【冒頭 2,5 秒】だけを切り出したものです。聞こえた通りの音だけを、"
           "言い換えも補完もせず【そのまま】書き起こしてください（途切れた語はそのまま途切れたまま）。"
           "この文は「{W}」の音で始まるはずです。次の4項目を順番に答えてください：\n"
           "1) 書き起こし: <冒頭で聞こえた音だけをそのまま>\n"
           "2) FIRST_WORD: <実際に冒頭に聞こえる最初の音>\n"
           "3) HAS_WORD: 「{W}」の音が冒頭にしっかり聞こえるなら YES、冒頭がその音で始まっていない"
           "（別の音から始まっている、または音節の途中から始まっている）なら NO\n"
           "4) ONSET: 最初の音が語の先頭できちんと始まっているなら OK、語の中途（音節が欠けて）"
           "から始まっているなら CUT"),
    "en": ("This is ONLY the FIRST 2.5 SECONDS of a spoken sentence. Transcribe EXACTLY what you "
           "hear, with no completion or correction (if a word is cut off, write it cut off). The "
           "sentence is supposed to BEGIN with the word «{W}». Answer these 4 items in order:\n"
           "1) TRANSCRIPTION: <exactly what you hear at the start>\n"
           "2) FIRST_WORD: <the very first word you actually hear>\n"
           "3) HAS_WORD: YES if you clearly hear the word «{W}» spoken at the very beginning, NO if "
           "the audio does not begin with that word (it starts with a different word, or starts in "
           "the middle of a word)\n"
           "4) ONSET: OK if the first sound is the complete beginning of a word; CUT if it starts "
           "mid-word (some syllables are missing)"),
    "vi": ("Đây chỉ là phần ĐẦU 2,5 GIÂY của một câu nói tiếng Việt. Chép lại CHÍNH XÁC những gì "
           "bạn nghe được, không bổ sung hay sửa (nếu từ nào bị cắt thì viết nó bị cắt). Câu này lẽ ra "
           "phải BẮT ĐẦU bằng từ «{W}». Trả lời 4 mục theo thứ tự:\n"
           "1) CHÉP: <đúng những gì nghe được ở đầu>\n"
           "2) FIRST_WORD: <từ đầu tiên thực sự nghe thấy>\n"
           "3) HAS_WORD: YES nếu nghe rõ từ «{W}» ngay đầu câu, NO nếu đoạn âm thanh không bắt đầu "
           "bằng từ đó (bắt đầu bằng từ khác, hoặc bắt đầu giữa chừng một từ)\n"
           "4) ONSET: OK nếu âm đầu của từ đầu tiên đầy đủ, CUT nếu bắt đầu ở giữa chừng một từ "
           "(thiếu âm đầu)"),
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
    f = pathlib.Path(f"/tmp/_headsweep_args_{LANG}.json")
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


def _field(desc, names):
    for line in (desc or "").splitlines():
        s = line.strip()
        for nm in names:
            if s.upper().startswith(nm.upper()):
                return s.split(":", 1)[-1].strip(" *`「」\"'")
    return ""


def parse(desc):
    up = (desc or "").upper()
    onset = _field(desc, ("ONSET",))
    if not onset:
        onset = "OK" if " ONSET: OK" in up else ("CUT" if "ONSET: CUT" in up else "")
    has = _field(desc, ("HAS_WORD",))
    if not has:
        has = "YES" if "HAS_WORD: YES" in up else ("NO" if "HAS_WORD: NO" in up else "")
    return _field(desc, ("FIRST_WORD",)), has, onset


def main():
    man = json.loads((DIR / "higgs_manifest.json").read_text(encoding="utf-8"))
    cer = {r["id"]: r for r in json.loads(
        (HERE / f"higgs_cer_rows_{TAG}.json").read_text(encoding="utf-8"))}
    ids = sorted(man.keys())
    CROP.mkdir(parents=True, exist_ok=True)
    rec = {}

    def sweep(subset, rnd):
        for i in range(0, len(subset), BATCH):
            batch = subset[i:i + BATCH]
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
                print(f"  ! batch {i} (vòng {rnd}) lỗi", flush=True); continue
            for (sid, w), r in zip(meta, res):
                desc = r.get("description", "") if r.get("success") else ""
                fw, has, onset = parse(desc)
                vm = classify_crop(desc, cer.get(sid, {}).get("text", ""), LANG)
                if vm not in ("OK", "CUT"):
                    vm = onset if onset in ("OK", "CUT") else "UNKNOWN"
                rec.setdefault(sid, {})[f"r{rnd}"] = vm
                rec[sid][f"has_r{rnd}"] = has
                rec[sid][f"fw_r{rnd}"] = fw
                rec[sid][f"expect"] = w
                rec[sid][f"desc_r{rnd}"] = desc[:600]
            print(f"  vòng {rnd}: xong batch {i} ({len(batch)} câu)", flush=True)
            time.sleep(6)

    print(f"[{LANG}] quét đầu câu toàn bộ {len(ids)} câu — vòng 1", flush=True)
    sweep(ids, 1)
    bad = [s for s in ids if rec.get(s, {}).get("r1") != "OK"
           or rec.get(s, {}).get("has_r1") != "YES"]
    print(f"[{LANG}] vòng 1: {len(bad)} câu vượt ngưỡng → chạy vòng 2 xác nhận", flush=True)
    if bad:
        sweep(bad, 2)
    with OUT.open("w", encoding="utf-8") as fh:
        for sid in sorted(rec):
            d = rec[sid]
            fh.write(json.dumps({"id": sid, "expect_word": d.get("expect", ""),
                                 "r1": d.get("r1"), "has_r1": d.get("has_r1"),
                                 "r2": d.get("r2"), "has_r2": d.get("has_r2"),
                                 "fw_r1": d.get("fw_r1"), "fw_r2": d.get("fw_r2"),
                                 "desc_r1": d.get("desc_r1", ""),
                                 "desc_r2": d.get("desc_r2", "")},
                                ensure_ascii=False) + "\n")
    fail = [s for s in ids if s in rec and
            (rec[s].get("r1") != "OK" or rec[s].get("has_r1") != "YES")
            and (rec[s].get("r2") != "OK" or rec[s].get("has_r2") != "YES")]
    unk = [s for s in ids if s in rec and rec[s].get("r2") is None
           and (rec[s].get("r1") != "OK" or rec[s].get("has_r1") != "YES")]
    print(f"\n[{LANG}] quét {len(ids)} câu · XÁC NHẬN lỗi đầu câu (2 lần cùng kết luận): {len(fail)}")
    print(f"[{LANG}]  · chưa xác nhận (thiếu vòng 2): {len(unk)}")
    print(f"[{LANG}]  → {', '.join(fail) if fail else '(không có)'}")
    pathlib.Path(f".work/_t43_headfail_{LANG}.txt").write_text(
        "\n".join(fail) + ("\n" if fail else ""), encoding="utf-8")


if __name__ == "__main__":
    main()
