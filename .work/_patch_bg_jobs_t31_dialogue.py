#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bổ sung ảnh cho kịch bản Tập 31 đã thêm câu thoại (30/11/2026).

Kịch bản mới (kichban_tap31_27112026.md) có element 2.05 dài 16 câu (cũ 8 câu).
8 câu mới #9..#16 chưa có ảnh. Ba job do phiên trước thêm vào thiếu metadata
(act/sentences/desc) nên mapping không dùng được → gán lại + bổ sung 2 job mới.

Bản gồm:
  a2_08b_fragile_glass_threads_dark   -> 2.05#5 , 2.05#6   (sợi dây neo đứt gãy, xói mòn bản thân)
  a2_09_echo_chamber_dark_room        -> 2.05#9 , 2.05#10  (buồng vang ẩn danh, bình thường hóa)
  a2_10c_pathological_lock_and_key    -> 2.05#11, 2.05#13  (khớp khóa bệnh lý)
  a2_07b_rejected_messages_dark_screen-> 2.05#12           (đa số từ chối, chỉ một người đồng ý)
  a2_11_moral_neutralization_self_deception (MỚI) -> 2.05#14 (tự huyễn, triệt tiêu tội lỗi)
  a2_12_inviolable_life_no_bargain      (MỚI) -> 2.05#15, 2.05#16 (ranh giới bất khả xâm phạm)

Prompt mới viết theo chuẩn T37-39: bỏ hẳn cơ hội vẽ chữ (bề mặt trơn, vật thể cụ thể).
"""
import json
import shutil
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".work"

PATCH = {
    "t31_a2_08b_fragile_glass_threads_dark": {
        "act": 2,
        "sentences": "2.05#5,2.05#6",
        "desc": "Sợi dây đỏ mảnh bị đứt trong bóng tối bên cạnh chiếc mặt nạ sứ trắng nứt, "
                "ẩn dụ cho sợi dây neo giữ đời thực bị đứt gãy và giá trị bản thân bị xói mòn.",
    },
    "t31_a2_09_echo_chamber_dark_room": {
        "act": 2,
        "sentences": "2.05#9,2.05#10",
        "desc": "Căn phòng kín với bốn bức tường gương tối phản chiếu vô tận, ẩn dụ cho hiệu ứng "
                "buồng vang của hội nhóm ẩn danh nơi ý nghĩ lệch lạc được cổ súy và bình thường hóa.",
    },
    "t31_a2_10c_pathological_lock_and_key": {
        "act": 2,
        "sentences": "2.05#11,2.05#13",
        "desc": "Chiếc ổ khóa sắt cổ và chiếc chìa khóa khớp vào nhau dưới ánh sáng xanh xám lạnh, "
                "biểu tượng cho hiện tượng khớp khóa bệnh lý giữa hai tâm trí lệch lạc.",
    },
    "t31_a2_07b_rejected_messages_dark_screen": {
        "act": 2,
        "sentences": "2.05#12",
        "desc": "Hàng loạt bóng người tối cùng giơ tay từ chối, chỉ một bóng người tách ra phía trước, "
                "biểu tượng cho phần lớn người dừng lại vì ranh giới đạo đức và nỗi sợ pháp luật.",
        # bỏ "smartphone screens" — màn hình là cơ hội vẽ chữ (bài học T37-39)
        "prompt": "Deep noir graphic novel illustration, a row of dark silhouetted figures each with one hand "
                  "raised in refusal, one lone silhouette set apart from them reaching forward, cold blue "
                  "lamplight, deep shadows, symbolic metaphor of many people refusing and only one agreeing, "
                  "moody chiaroscuro lighting, 16:9",
    },
}

NEW_JOBS = [
    {
        "name": "t31_a2_11_moral_neutralization_self_deception",
        "act": 2,
        "sentences": "2.05#14",
        "desc": "Bóng người trong chiếc áo khoác trắng trơn, một tay rỗng đưa ra như nhận món quà vô hình, "
                "cổ đầu thay bằng một khối bầu dục trơn không nét mặt, biểu tượng cho tự huyễn rằng mình chỉ "
                "đang đáp ứng một yêu cầu có sẵn để triệt tiêu cảm giác tội lỗi.",
        "prompt": "Deep noir graphic novel illustration, a dark silhouetted figure in a plain undecorated white coat "
                  "with one empty hand held out palm-up, the head a smooth featureless blank oval, cold blue rim "
                  "light from one side, deep shadows, symbolic metaphor of self-deception and neutralizing guilt, "
                  "moody chiaroscuro lighting, 16:9",
    },
    {
        "name": "t31_a2_12_inviolable_life_no_bargain",
        "act": 2,
        "sentences": "2.05#15,2.05#16",
        "desc": "Bàn tay trần đặt trên mặt đá lạnh, một đường sáng trắng sắc cạnh chia làm hai bên sáng và tối, "
                "biểu tượng cho ranh giới bất khả xâm phạm — sự đồng thuận không bao giờ hợp pháp hóa hành vi.",
        "prompt": "Deep noir graphic novel illustration, close-up of a bare human hand resting flat on a cold stone "
                  "surface, a hard line of white light dividing the lit stone from deep shadow, plain bare wall "
                  "behind, symbolic metaphor of an inviolable boundary that cannot be traded away, "
                  "moody chiaroscuro lighting, 16:9",
    },
]


def main():
    path = WORK / "bg_jobs_tap31.json"
    bak_dir = WORK / "_cu_20261130"
    bak_dir.mkdir(parents=True, exist_ok=True)
    bak = bak_dir / f"bg_jobs_tap31_{time.strftime('%Y%m%d_%H%M')}_them_dialogue.json"
    shutil.copy2(path, bak)
    print("backup:", bak.name)

    jobs = json.loads(path.read_text(encoding="utf-8"))
    by_name = {j["name"]: j for j in jobs}

    for nm, upd in PATCH.items():
        if nm not in by_name:
            print(f"  !! KHONG TON TAI: {nm}")
            continue
        before = by_name[nm].get("prompt", "")[:60]
        by_name[nm].update(upd)
        flag = "  <-- doi prompt" if "prompt" in upd and upd["prompt"][:60] != before else ""
        print(f"  cap nhat {nm} -> {upd['sentences']}{flag}")

    have = {j["name"] for j in jobs}
    added = 0
    for nj in NEW_JOBS:
        if nj["name"] in have:
            print(f"  !! da co: {nj['name']} (bo qua)")
            continue
        jobs.append(nj)
        added += 1
        print(f"  them moi {nj['name']} -> {nj['sentences']}")

    path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nTong job: {len(jobs)} (them {added})")


if __name__ == "__main__":
    main()
