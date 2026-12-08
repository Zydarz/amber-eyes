#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đo UTMOS cho MỌI wav trong 1 hoặc nhiều thư mục take (Rule M5: device="cpu").

Dùng cho lô G14(b) — cần MOS từng take để chọn take vừa đạt F0 vừa giữ chất lượng.
Không nạp Higgs (M2) — chạy sau phase gen, trước phase pick.

    python3 .work/_utmos_dir_t42.py .work/g9fix_JA_t42_t10 .work/g9fix_JA_t42_t11
→ ghi <dir>/utmos_rows.json  [{file, utmos}, ...]
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def main(dirs):
    # chấp nhận cả dạng danh sách phân tách bằng dấu phẩy (driver truyền "$DIRS")
    flat = []
    for d in dirs:
        flat.extend(x.strip() for x in str(d).split(",") if x.strip())
    dirs = flat
    if not dirs:
        print("!! không có thư mục nào")
        return
    import utmosv2
    model = utmosv2.create_model(pretrained=True)
    for d in dirs:
        d = pathlib.Path(d)
        if not d.exists():
            print(f"  !! {d} không tồn tại — bỏ qua")
            continue
        rows = []
        wavs = sorted(d.glob("*.wav"))
        if not wavs:
            print(f"  !! {d} không có wav — bỏ qua")
            continue
        for i, w in enumerate(wavs):
            try:
                s = float(model.predict(input_path=str(w), device="cpu", verbose=False))
            except Exception as e:
                print(f"  !! {w.name}: {e}", flush=True)
                s = 0.0
            rows.append({"file": w.name, "utmos": round(s, 4)})
            if (i + 1) % 25 == 0:
                print(f"  {d.name}: {i+1}/{len(wavs)}", flush=True)
        (d / "utmos_rows.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
        vals = [r["utmos"] for r in rows if r["utmos"] > 0]
        print(f"{d.name}: {len(rows)} file · UTMOS TB {sum(vals)/max(len(vals),1):.3f} "
              f"(min {min(vals) if vals else 0:.3f}, max {max(vals) if vals else 0:.3f})", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
