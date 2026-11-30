#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sửa lỗi LẶP ẢNH ở t31: a2_10c bị gán cho 2 shot rời nhau (2-049 và 2-051).

Nguyên nhân: a2_10c gán "2.05#11,2.05#13" nhưng #12 nằm giữa (do a2_07b chiếm)
-> thuật toán tách thành 2 shot, cùng dùng 1 ảnh => vi phạm H28 (1 ảnh = 1 shot).

Sửa: gán lại theo các đoạn LIÊN TIẾP, vẫn đúng ngữ nghĩa:
  a2_10c  -> 2.05#11          (khớp khóa bệnh lý — ổ khóa + chìa khóa)
  a2_07b  -> 2.05#12, 2.05#13 (đa số dừng lại; chỉ một người tách ra đồng ý)
"""
import json
import shutil
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"

FIX = {
    "t31_a2_10c_pathological_lock_and_key": {
        "sentences": "2.05#11",
        "desc": "Chiếc ổ khóa sắt cổ và chiếc chìa khóa khớp vào nhau dưới ánh sáng xanh xám lạnh, "
                "biểu tượng cho hiện tượng khớp khóa bệnh lý giữa hai tâm trí lệch lạc.",
    },
    "t31_a2_07b_rejected_messages_dark_screen": {
        "sentences": "2.05#12,2.05#13",
        "desc": "Hàng loạt bóng người tối cùng giơ tay từ chối, chỉ một bóng người tách ra phía trước, "
                "biểu tượng cho phần lớn người dừng lại vì ranh giới đạo đức và nỗi sợ pháp luật — "
                "chỉ một người đồng ý để hai nửa lệch lạc khớp vào nhau.",
    },
}


def main():
    path = WORK / "bg_jobs_tap31.json"
    bak_dir = WORK / "_cu_20261130"
    bak_dir.mkdir(parents=True, exist_ok=True)
    bak = bak_dir / f"bg_jobs_tap31_{time.strftime('%Y%m%d_%H%M')}_fix_lap_anh.json"
    shutil.copy2(path, bak)
    print("backup:", bak.name)

    jobs = json.loads(path.read_text(encoding="utf-8"))
    for j in jobs:
        if j["name"] in FIX:
            j.update(FIX[j["name"]])
            print(f"  {j['name']} -> {j['sentences']}")
    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2), encoding="utf-8")
    print("da ghi bg_jobs_tap31.json")


if __name__ == "__main__":
    main()
