#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Nghe kiểm bằng model đa phương thức (MiniMax audios_understand) các câu bị Whisper gắn lỗi.

A15: CER tiếng Việt đo bằng Whisper là CẬN TRÊN — phải kiểm bằng phép độc lập trước khi
kết luận "audio hỏng" ⇒ sinh lại hàng loạt. Phép độc lập ở đây: NGHE THẬT.

Dùng:  python3 .work/_t43_listen.py <file1.wav> [<file2.wav> ...]
"""
import json
import subprocess
import sys
import pathlib

PROMPT = (
    "Nghe kỹ đoạn giọng nói tiếng Việt trong file này. Hãy (1) chép lại NGUYÊN VĂN mọi "
    "từ bạn nghe được, giữ đúng dấu tiếng Việt; (2) đánh giá âm thanh có rõ ràng, tự nhiên, "
    "đầy đủ không, hay bị nhiễu/nói dở/câm đoạn. Trả lời ngắn gọn: 'LỜI ĐỌC: ...' rồi 'CHẤT LƯỢNG: ...'."
)


def upload(path):
    r = subprocess.run(["mcode-tools", "upload_temp_url", str(path)],
                       capture_output=True, text=True, timeout=300)
    r.check_returncode()
    return json.loads(r.stdout)["temp_url"]


def main():
    files = sys.argv[1:]
    if not files:
        raise SystemExit("cần ít nhất 1 file wav")
    audio_info = []
    for f in files:
        p = pathlib.Path(f)
        url = upload(p)
        audio_info.append({"url": url, "prompt": PROMPT, "mime_type": "audio/wav"})
        print(f"uploaded {p.name}", flush=True)
    args = {"audio_info": audio_info}
    args_p = pathlib.Path(".work/_t43_listen/_args.json")
    args_p.write_text(json.dumps(args, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run(["mcode-tools", "connector", "call",
                        "connector__matrix__audios_understand", "--args-file", str(args_p)],
                       capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        print("ERROR:", r.stdout[-2000:], r.stderr[-2000:])
        sys.exit(1)
    out = json.loads(r.stdout)
    # đối chiếu theo thứ tự file đã gửi
    res = out.get("data") or out.get("results") or out
    try:
        items = res.get("audio_info") or res.get("results") or []
    except Exception:
        items = []
    print("\n===== KẾT QUẢ NGHE =====")
    for i, f in enumerate(files):
        print(f"\n--- {pathlib.Path(f).name} ---")
        try:
            print(json.dumps(items[i], ensure_ascii=False, indent=1)[:2500])
        except Exception:
            print(json.dumps(out, ensure_ascii=False)[:3000])
            break


if __name__ == "__main__":
    main()
