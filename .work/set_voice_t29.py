#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đặt bảng gán vai RIÊNG cho Tập 29 (G14 + G14b) — không đụng bảng gán vai chung.

    python3 .work/set_voice_t29.py

Lý do (G14 — chốt 26/11/2026): giới của vai phụ lấy từ KỊCH BẢN, không phải từ
tên vai N1/N2 hay từ bảng gán vai sẵn có. Tập 29 (hồ sơ Jeffrey Dahmer):

| Vai | Nhân vật | Kịch bản (BẢNG PHÂN VAI) | Giới/độ tuổi | Clip Tập 29 |
|-----|----------|---------------------------|---------------|------------|
| N1  | Tracy Edwards (nhân chứng trốn thoát khỏi căn hộ 213) | "Nam thanh niên, bàng hoàng, dồn dập, run rẩy" | nam · trẻ | W_MALE_YOUNG |
| N2  | Đại diện thân nhân nạn nhân tại phiên tòa Milwaukee | "Nữ trung niên, đau đớn, u uất, đanh thép đòi công lý" | nữ · trung niên | W6_LOW |

Tập 28 dùng CHIỀU NGƯỢC (N1 = nữ trung niên W6_LOW, N2 = nam trẻ W_MALE_YOUNG) ⇒
KHÔNG thể sửa bảng gán vai chung. Vì vậy Tập 29 có bảng riêng:
  .work/g9_role_map_t29.json · g9_role_map_EN_t29.json · g9_role_map_JA_t29.json

G14b — "cùng nhân vật phải là cùng một người" ở cả VI/EN/JA: giữ NGUYÊN prompt
VoxCPM2, chỉ đổi mã ngôn ngữ + quét seed theo F0 (đã đóng gói 26/11/2026):
  N1: W_MALE_YOUNG (VI 177,3 Hz) / _EN 184,7 Hz / _JA 187,3 Hz  → lệch ≤ 1,1 nc
  N2: W6_LOW       (VI 179,7 Hz) / _EN 199,5 Hz / _JA 195,7 Hz  → lệch ≤ 1,8 nc

G9 — dải F0 bắt buộc cho giọng NAM vai phụ: 143–190 Hz (cách Host 120,6 Hz và
Điều tra viên 86,0 Hz mỗi người ≥ 4 nửa cung). W_MALE_YOUNG 177,3 Hz ✅
Nữ trung niên W6_LOW chỉ cách Chuyên gia (C ≈ 205 Hz) ~1,8 nc ⇒ CẤM khi vai phụ
đứng liền C. Tập 29: N2 ở element 4.07, kề 4.06 (H) và 4.09 (D) ⇒ KHÔNG kề C ✅

Lưu ý (L5): nếu file đã tồn tại thì sao lưu vào .work/_cu/t29_<ngày>/ trước khi ghi.
"""
import datetime
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
BACKUP = WORK / "_cu" / ("t29_" + datetime.date.today().strftime("%Y%m%d"))

# tên file bảng gán vai: VI không hậu tố · EN/JA bắt buộc hậu tố (§4.4)
MAPS = {
    "vi": ("g9_role_map.json", "g9_role_map_t29.json"),
    "en": ("g9_role_map_EN.json", "g9_role_map_EN_t29.json"),
    "ja": ("g9_role_map_JA.json", "g9_role_map_JA_t29.json"),
}

# vai phụ Tập 29 — đảo ngược so với Tập 28 theo kịch bản (G14)
T29_N1 = {
    "vi": "W_MALE_YOUNG.wav",
    "en": "W_MALE_YOUNG_EN.wav",
    "ja": "W_MALE_YOUNG_JA.wav",
}
T29_N2 = {
    "vi": "W6_LOW.wav",
    "en": "W6_LOW_EN.wav",
    "ja": "W6_LOW_JA.wav",
}

NOTE = (
    "Tập 29 (hồ sơ Jeffrey Dahmer) — G14: giới vai phụ lấy từ BẢNG PHÂN VAI của kịch bản. "
    "N1 = Tracy Edwards, 'Nam thanh niên' ⇒ giọng NAM trẻ ({n1}). "
    "N2 = Đại diện thân nhân nạn nhân, 'Nữ trung niên' ⇒ giọng NỮ trung niên ({n2}). "
    "CHIỀU NGƯỢC so với Tập 28 (T28: N1 = nữ W6_LOW, N2 = nam W_MALE_YOUNG) ⇒ bảng gán vai "
    "RIÊNG cho tập, KHÔNG sửa bảng chung (giữ nguyên Tập 26–28). "
    "G14b: clip EN/JA sinh từ CÙNG prompt + seed đã quét F0 của bản VI ⇒ cùng một người ở VI/EN/JA. "
    "G9: N1 nam 177 Hz (dải 143–190 Hz ✅); N2 nữ 179,7 Hz — N2 ở element 4.07 kề H (4.06) và "
    "D (4.09), KHÔNG kề Chuyên gia C (≈205 Hz, cách N2 chỉ ~1,8 nc ⇒ cấm) ✅. "
    "Người dùng chốt 26/11/2026."
)


def main():
    BACKUP.mkdir(parents=True, exist_ok=True)
    for lang, (src_name, dst_name) in MAPS.items():
        src = WORK / src_name
        dst = WORK / dst_name
        if not src.exists():
            raise SystemExit(f"Thiếu bảng gán vai gốc: {src}")
        data = json.loads(src.read_text(encoding="utf-8"))
        old_n1, old_n2 = data.get("N1"), data.get("N2")

        if dst.exists():
            bak = BACKUP / (dst.name + ".bak_" + datetime.datetime.now().strftime("%H%M%S"))
            shutil.copy2(dst, bak)
            print(f"  sao lưu: {bak.relative_to(ROOT)}")

        data["N1"] = T29_N1[lang]
        data["N2"] = T29_N2[lang]
        data["_t29_" + datetime.date.today().isoformat()] = NOTE.format(n1=T29_N1[lang], n2=T29_N2[lang])
        data["_scope"] = ("Bảng gán vai RIÊNG cho Tập 29 — bảng chung "
                          f"({src_name}) giữ nguyên cho Tập 26–28.")
        dst.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

        print(f"{dst.name}:")
        print(f"  N1 {old_n1} → {T29_N1[lang]}")
        print(f"  N2 {old_n2} → {T29_N2[lang]}")
    print(f"\nĐã ghi 3 bảng gán vai Tập 29. Sao lưu tại: {BACKUP.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
