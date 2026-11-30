#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đặt bảng gán vai RIÊNG cho Tập 30 (G14 + G14b) — không đụng bảng gán vai chung.

    python3 .work/set_voice_t30.py

Lý do (G14 — chốt 26/11/2026): giới của vai phụ lấy từ KỊCH BẢN, không phải từ
tên vai N1/N2 hay từ bảng gán vai sẵn có.

Tập 30 — hồ sơ Nguyễn Đức Nghĩa (chung cư G4 Trung Hòa, Hà Nội):

| Vai | Nhân vật | Kịch bản (BẢNG PHÂN VAI) | Giới/độ tuổi | Clip Tập 30 |
|-----|----------|---------------------------|---------------|------------|
| N1  | Cư dân chung cư G4 Trung Hòa (Hồi 1, Hồi 5) | "Nam thanh niên, bàng hoàng, run rẩy / trầm lắng, suy tư" | nam · trẻ | W_MALE_YOUNG |
| N2  | Hoàng Thị Yến — bạn gái của đối tượng (Hồi 4) | "Nữ trẻ, run rẩy, giằng xé tội lỗi tột cùng" | nữ · trẻ | W5_HIGH |

G14 — CƠ CHẾ G9 ĐẶC BIỆT CỦA TẬP 30 (KHÁC TẬp 26–29):
  Trong Tập 30, CẢ N1 (1.04→1.05, 5.04→5.05) VÀ N2 (4.04→4.05) đều đứng LIỀN KỀ
  Chuyên gia C. ⇒ mọi cặp N↔C phải ≥ 4 nửa cung (đo trên BẢN ĐỌC của tập).
  F0 đo thật (Tập 28/29): C_VI ≈ 207 Hz · C_EN ≈ 186 Hz · C_JA ≈ 228,6 Hz.
    - N1 = NAM ⇒ không ràng buộc với C; chỉ cần ≥ 4 nc với Host (120,6 Hz) và
      Điều tra viên (86,0 Hz) ⇒ dải F0 an toàn 143–190 Hz ⇒ W_MALE_YOUNG (177,3 Hz) ✅
    - N2 = NỮ ⇒ cần ≥ 4 nc với C ⇒ ở JA phải ≥ 288 Hz (12·log2(288/228,6) = 4,0).
      Trong kho KHÔNG có clip nữ trẻ nào đạt: N2_EN đọc 229,7 Hz (3,63 nc — trượt),
      N2_JA đọc 274,3 Hz (3,34 nc — trượt). ⇒ Sinh bộ mới bằng VoxCPM2 từ CÙNG prompt
      W5_HIGH (`.work/generate_female_young_voice.py`): VI = W5_HIGH.wav (đã có sẵn),
      EN = W5_HIGH_EN.wav, JA = W5_HIGH_JA.wav.

G14b — "cùng nhân vật phải là cùng một người" ở cả VI/EN/JA: giữ NGUYÊN prompt
VoxCPM2, chỉ đổi mã ngôn ngữ + quét seed theo F0 (đã đóng gói 26/11/2026 cho 2 vai
đồng nhất trước; bộ nữ trẻ này sinh theo cùng nguyên tắc).

Lưu ý (L5): nếu file đã tồn tại thì sao lưu vào .work/_cu/t30_<ngày>/ trước khi ghi.
"""
import datetime
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
BACKUP = WORK / "_cu" / ("t30_" + datetime.date.today().strftime("%Y%m%d"))

# tên file bảng gán vai: VI không hậu tố · EN/JA bắt buộc hậu tố (§4.4)
MAPS = {
    "vi": ("g9_role_map.json", "g9_role_map_t30.json"),
    "en": ("g9_role_map_EN.json", "g9_role_map_EN_t30.json"),
    "ja": ("g9_role_map_JA.json", "g9_role_map_JA_t30.json"),
}

# vai phụ Tập 30 — giới lấy từ BẢNG PHÂN VAI của kịch bản (G14)
# T30 — N1 dùng bộ giọng MỚI (26/11/2026): giọng nam trẻ sinh bằng VoxCPM2 từ CÙNG
# prompt W_MALE_YOUNG, quét seed cho F0 mẫu 146–160 Hz ⇒ bản đọc rơi vào dải an toàn
# 143–153,8 Hz (check_vai_phu_gioi.py: MALE_BAND_NEXT_C) khi vai phụ đứng liền kề C.
# LÝ DO BẮT BUỘC: clip cũ W_MALE_YOUNG đọc ra 172,0 Hz ⇒ N1–C chỉ 3,19 nc (TRƯỢT G9)
# vì Ở Tập 30 vai N1 đứng liền kề Chuyên gia (1.04→1.05 · 5.04→5.05).
# Không dùng biến thể PSOLA/phase-vocoder (đã ghi nhận: Higgs đọc sai nội dung).
T30_N1 = {
    "vi": "W_MALE_YOUNG_T30.wav",
    "en": "W_MALE_YOUNG_T30_EN.wav",
    "ja": "W_MALE_YOUNG_T30_JA.wav",
}
T30_N2 = {
    "vi": "W5_HIGH.wav",
    "en": "W5_HIGH_EN.wav",
    "ja": "W5_HIGH_JA.wav",
}

NOTE = (
    "Tập 30 (hồ sơ Nguyễn Đức Nghĩa, chung cư G4 Trung Hòa) — G14: giới vai phụ lấy từ "
    "BẢNG PHÂN VAI của kịch bản. "
    "N1 = cư dân chung cư G4, 'Nam thanh niên' ⇒ giọng NAM trẻ ({n1}). "
    "N2 = Hoàng Thị Yến (bạn gái của đối tượng), 'Nữ trẻ' ⇒ giọng NỮ trẻ ({n2}). "
    "KHÁC Tập 28/29: ở Tập 30 CẢ N1 VÀ N2 đều đứng liền kề Chuyên gia C "
    "(1.04→1.05 · 4.04→4.05 · 5.04→5.05) ⇒ mọi cặp N↔C phải ≥ 4 nửa cung. "
    "G9 ĐO THẬT TRÊN BẢN ĐỌC VI (240/240 câu, .work/g9_f0_t30_vi.json): "
    "H 121,8 · D 87,0 · N1 172,0 · C 206,9 · N2 285,7 Hz ⇒ "
    "N1–C CHỈ 3,19 nc ⇒ TRƯỢT G9 với clip cũ W_MALE_YOUNG (177–180 Hz). "
    "⇒ ĐỔI: N1 dùng bộ giọng MỚI W_MALE_YOUNG_T30 (VoxCPM2, cùng prompt, quét seed "
    "cho F0 mẫu 146–160 Hz ⇒ bản đọc 145–152 Hz, nằm trong dải an toàn 143–153,8 Hz "
    "của giọng nam liền kề C; cách C ≈ 5,5–6,5 nc, cách D ≈ 8 nc). "
    "KHÔNG dùng biến thể PSOLA/phase-vocoder trên clip tham chiếu (đã ghi nhận: "
    "Higgs đọc sai nội dung, CER 8–12 %). Clip cũ giữ nguyên cho Tập 26–29 (VX9). "
    "N2 nữ 285,7 Hz ⇒ cách C_VI (206,9 Hz) = 5,59 nc ✅. "
    "G14b: clip EN/JA sinh từ CÙNG prompt + quét seed theo F0 ⇒ cùng một người ở VI/EN/JA. "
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

        data["N1"] = T30_N1[lang]
        data["N2"] = T30_N2[lang]
        data["_t30_" + datetime.date.today().isoformat()] = NOTE.format(n1=T30_N1[lang], n2=T30_N2[lang])
        data["_scope"] = ("Bảng gán vai RIÊNG cho Tập 30 — bảng chung "
                          f"({src_name}) giữ nguyên cho Tập 26–29.")
        dst.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

        print(f"{dst.name}:")
        print(f"  N1 {old_n1} → {T30_N1[lang]}")
        print(f"  N2 {old_n2} → {T30_N2[lang]}")
    print(f"\nĐã ghi 3 bảng gán vai Tập 30. Sao lưu tại: {BACKUP.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
