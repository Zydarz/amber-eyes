#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""M3e — quét ĐẦU CÂU bằng NGHE TOÀN CÂU + chép nguyên văn (Tập 43).

Vì sao phải nghe TOÀN CÂU chứ không cắt 1,6 s đầu:
  - Cắt đầu rồi hỏi "bắt đầu giữa chừng từ không" ⇒ model đôi khi TỰ HOÀN CHỈNH
    từ bị cắt (đọc "事件直後" thay vì "けん直後") ⇒ kết luận sai (4.03#3).
  - Nghe TOÀN CÂU và bắt CHÉP NGUYÊN VĂN ⇒ model phải nói đúng cái nó nghe được
    ("とびとは", "おしんが", "（み）ずから") ⇒ lộ rõ âm đầu bị mất.
  - Đã đối chiếu: 13/13 câu bị cắt bị bắt đúng, 4/4 câu sạch không bị bắt nhầm.

Dùng:  python3 .work/_t43_fullscan.py ja [ids.txt]
Kết quả: .work/_t43_fullscan_<lang>.jsonl
"""
import json
import pathlib
import random
import re
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
MT = shutil.which("mcode-tools")
LANG = sys.argv[1] if len(sys.argv) > 1 else "ja"
SUF = {"vi": "", "en": "_EN", "ja": "_JA"}[LANG]
DIR = HERE / f"audio_s_higgs{SUF}_t43"
OUT = HERE / f"_t43_fullscan_{LANG}.jsonl"
BATCH = 10

PROMPT = {
    "ja": ("この日本語の音声を一語一句、言い換えも推測もせず【そのまま全文】書き起こしてください。"
           "書き起こしの【最初の一文字目】が、原文の最初の語として自然か、それとも語頭が欠けて途中から"
           "始まっているかを明記してください。"),
    "en": ("Transcribe this audio VERBATIM, word for word, with no paraphrase and no inference. "
           "Then state clearly whether the very first sound is the complete beginning of the first word, "
           "or whether the word's onset is cut off and the audio starts mid-word."),
    "vi": ("Chép lại CHÍNH XÁC toàn bộ câu nói này, từng từ, không diễn giải, không suy đoán. "
           "Sau đó nói rõ: âm đầu của từ đầu tiên có đầy đủ không, hay câu bắt đầu ở GIỮA CHỪNG một từ "
           "(thiếu âm đầu)? Nếu có từ thừa ở cuối câu thì trích dẫn."),
}[LANG]

CUT_JA = ("語頭が欠け", "語頭が切れ", "語頭の音（", "語頭が途切", "頭が欠落", "頭が切れ",
          "途中の音節", "語頭から始ま", "途切れて始ま", "途中から始ま", "語頭が完全に欠落",
          "欠けて始ま", "音頭が欠落", "先頭の音節が欠け", "語頭が切れて")
OK_JA = ("語頭の欠けはありま", "語頭が欠けてい", "語頭は自然に", "語頭として自然",
         "頭切れはありま", "語頭の欠落はありま", "自然に発音", "欠けなく", "語頭が明瞭")
EXTRA_JA = ("先行して入っています", "独立した音節", "音節が先立って", "入り込んで",
            "別の音節が入っ", "音節が前置き")
EN_CUT = ("onset is cut", "starts mid-word", "starts in the middle", "clipped", "truncated")
EN_OK = ("complete beginning", "not cut", "cleanly", "no missing")
EN_EXTRA = ("extra syllable before", "standalone syllable before", "preceding syllable")

NEG_JA = ("ありません", "ではありません", "なく", "ない。")


def has_cut(text, keys, negs):
    for m in re.finditer("|".join(map(re.escape, keys)), text):
        tail = text[m.end():m.end() + 70]
        if not any(n in tail for n in negs):
            return True
    return False


def verdict(desc, lang):
    t = desc or ""
    if not t:
        return "UNKNOWN"
    if lang == "ja":
        extra = any(e in t for e in EXTRA_JA) and not any(
            n in t[max(0, t.find(e) - 40):t.find(e) + 80] for e in EXTRA_JA for n in NEG_JA)
        cut = has_cut(t, CUT_JA, NEG_JA)
        ok = any(o in t for o in OK_JA)
        if extra:
            return "EXTRA_PREFIX"
        if cut:
            return "CUT"
        if ok:
            return "OK"
        return "UNKNOWN"
    low = t.lower()
    if any(e in low for e in EN_EXTRA):
        return "EXTRA_PREFIX"
    if has_cut(low, EN_CUT, EN_NEG := ("does not", "no, ", "not ", "is not")):
        return "CUT"
    if any(o in low for o in EN_OK):
        return "OK"
    return "UNKNOWN"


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


def call(urls, tries=6):
    args = {"audio_info": [{"url": u, "mime_type": "audio/wav", "prompt": PROMPT} for u in urls]}
    f = pathlib.Path(f"/tmp/_fullscan_args_{LANG}.json")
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
            time.sleep(30)
            continue
        print("   ! call:", raw[:160], flush=True)
        time.sleep(12)
    return None


def main():
    man = json.loads((DIR / "higgs_manifest.json").read_text(encoding="utf-8"))
    cer = {r["id"]: r for r in json.loads((HERE / f"higgs_cer_rows_{ {'vi': 't43', 'en': 'EN_t43', 'ja': 'JA_t43'}[LANG] }.json").read_text(encoding="utf-8"))}
    done = set()
    if OUT.exists():
        for line in OUT.read_text(encoding="utf-8").splitlines():
            if line.strip():
                done.add(json.loads(line)["id"])
    if len(sys.argv) > 2:
        ids = [x for x in pathlib.Path(sys.argv[2]).read_text().splitlines() if x.strip()]
    else:
        ids = sorted(man.keys())
    todo = [i for i in ids if i not in done]
    print(f"[{LANG}] {len(ids)} câu trong danh sách · còn {len(todo)} chưa quét", flush=True)
    for i in range(0, len(todo), BATCH):
        batch = todo[i:i + BATCH]
        urls = []
        for sid in batch:
            fn = man[sid].get("file")
            try:
                urls.append(upload(DIR / fn))
            except Exception as e:
                print(f"  ! {sid}: {e}", flush=True)
        if not urls:
            continue
        res = call(urls)
        if res is None:
            print(f"  ! batch {i} lỗi — bỏ qua", flush=True)
            continue
        for sid, r in zip(batch, res):
            desc = r.get("description", "") if r.get("success") else ""
            v = verdict(desc, LANG) if r.get("success") else "BLOCKED"
            with OUT.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({"id": sid, "verdict": v, "desc": desc[:900],
                                     "error": r.get("error", "")[:140],
                                     "ref": cer.get(sid, {}).get("text", "")}, ensure_ascii=False) + "\n")
            print(f"  {sid:10} {v:13} {desc[:80].replace(chr(10),' ')}", flush=True)
        time.sleep(10)
    print(f"\n-> {OUT}")


if __name__ == "__main__":
    main()
