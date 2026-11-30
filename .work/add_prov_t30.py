#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghi dòng provenance cho sản phẩm audio Tập 30 (L7).

    python3 .work/add_prov_t30.py

Bao gồm: master mp3/wav + phụ đề của 3 ngôn ngữ, 3 bảng gán vai riêng cho Tập 30
(G14) và 2 clip giọng mẫu NỮ TRẺ mới sinh cho bản EN/JA (VoxCPM2 + TD-PSOLA).
"""
import json
import pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROV = ROOT / "provenance.json"
EP = "30"
NGAY = date.today().isoformat()
DIR = "02_SAN_XUAT/Ho_So_Toi_Pham"

VOICE_FILES = [
    {
        "file": "assets/voice_ref_voxcpm2_en/W5_HIGH_EN.wav",
        "loai": "giọng mẫu tham chiếu N2 (nữ trẻ) — bản tiếng Anh, Tập 30",
        "cong_cu": "VoxCPM2 (openbmb/VoxCPM2) Voice Design, CÙNG prompt W5_HIGH + quét 16 seed · "
                   "take F0 cao nhất nâng TD-PSOLA về F0 bản VI (289,2 Hz) · "
                   ".work/generate_female_young_voice.py + .work/pack_n2_female_voice.py",
        "ngay": NGAY,
        "prompt": "A young woman in her early twenties, soprano and very high-pitched with a bright "
                  "bell-like youthful timbre, conversational and slightly breathy, English Standard, "
                  "neutral and relaxed tone, natural everyday pace",
        "dieu_khoan": "Apache-2.0 (attribution_required=false) — giọng tự tạo bằng mô tả chữ, "
                      "KHÔNG dùng audio người thật / giọng tải (VX1)",
        "kiem_tra_thuong_mai": "đạt (CER Whisper đo trong .work/female_young_voice_report.json)",
    },
    {
        "file": "assets/voice_ref_voxcpm2_ja/W5_HIGH_JA.wav",
        "loai": "giọng mẫu tham chiếu N2 (nữ trẻ) — bản tiếng Nhật, Tập 30",
        "cong_cu": "VoxCPM2 (openbmb/VoxCPM2) Voice Design, CÙNG prompt W5_HIGH + quét 16 seed · "
                   "take F0 cao nhất nâng TD-PSOLA về F0 bản VI (289,2 Hz) · "
                   ".work/generate_female_young_voice.py + .work/pack_n2_female_voice.py",
        "ngay": NGAY,
        "prompt": "A young woman in her early twenties, soprano and very high-pitched with a bright "
                  "bell-like youthful timbre, conversational and slightly breathy, Japanese Standard, "
                  "neutral and relaxed tone, natural everyday pace",
        "dieu_khoan": "Apache-2.0 (attribution_required=false) — giọng tự tạo bằng mô tả chữ, "
                      "KHÔNG dùng audio người thật / giọng tải (VX1)",
        "kiem_tra_thuong_mai": "đạt (CER Whisper đo trong .work/female_young_voice_report.json)",
    },
]

ROLE_MAPS = [
    (".work/g9_role_map_t30.json", "bản VI", "W_MALE_YOUNG.wav / W5_HIGH.wav"),
    (".work/g9_role_map_EN_t30.json", "bản EN", "W_MALE_YOUNG_EN.wav / W5_HIGH_EN.wav"),
    (".work/g9_role_map_JA_t30.json", "bản JA", "W_MALE_YOUNG_JA.wav / W5_HIGH_JA.wav"),
]

MASTERS = []
for suf, lang in (("", "tiếng Việt"), ("_EN", "tiếng Anh"), ("_JA", "tiếng Nhật")):
    MASTERS += [
        {
            "file": f"{DIR}/Tap{EP}{suf}/xuat_ban/Tap{EP}{suf}_master.mp3",
            "loai": f"audio master {lang} (Higgs Audio v3, 240 câu)",
            "cong_cu": "Higgs Audio v3 (bosonai/higgs-audio-v3-tts-4b) trên Apple Silicon MLX · "
                       "giọng mẫu VoxCPM2 · trộn build_audio3.py (voice + BGM, loudnorm 2 lượt −16 LUFS)",
            "ngay": NGAY, "prompt": None,
            "dieu_khoan": "Giọng mẫu tự tạo bằng VoxCPM2 (Apache-2.0) · BGM tự tổng hợp trong "
                          "assets/bgm/ — không dùng tài sản bên thứ ba",
            "kiem_tra_thuong_mai": "đạt (A13/A14/H24 + EBU R128 đo trong báo cáo CanNghe)",
        },
        {
            "file": f"{DIR}/Tap{EP}{suf}/xuat_ban/Tap{EP}{suf}_master.wav",
            "loai": f"audio master {lang} (bản wav 48 kHz stereo)",
            "cong_cu": "build_audio3.py (bản gốc trước khi nén mp3)",
            "ngay": NGAY, "prompt": None,
            "dieu_khoan": "Kênh tự tạo", "kiem_tra_thuong_mai": "đạt",
        },
        {
            "file": f"{DIR}/Tap{EP}{suf}/xuat_ban/Tap{EP}{suf}.srt",
            "loai": f"phụ đề {lang}",
            "cong_cu": f".work/subtitles.py (sinh từ timeline_s{suf}_t{EP}.json đo thật sau khi trộn)",
            "ngay": NGAY, "prompt": None,
            "dieu_khoan": "Kênh tự tạo", "kiem_tra_thuong_mai": "đạt",
        },
    ]

NEW = list(MASTERS) + VOICE_FILES + [
    {
        "file": f".work/g9_role_map_t30.json",
        "loai": "bảng gán vai riêng Tập 30 bản VI (G14 — N1 nam trẻ, N2 nữ trẻ)",
        "cong_cu": ".work/set_voice_t30.py (sinh từ .work/g9_role_map.json + BẢNG PHÂN VAI của kịch bản)",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Trỏ tới clip VoxCPM2 đã có dòng provenance trong file này",
        "kiem_tra_thuong_mai": "đạt (kiểm G14 bằng .work/check_vai_phu_gioi.py --ep 30 --lang vi)",
    },
    {
        "file": f".work/g9_role_map_EN_t30.json",
        "loai": "bảng gán vai riêng Tập 30 bản EN (G14/G14b)",
        "cong_cu": ".work/set_voice_t30.py",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Trỏ tới clip VoxCPM2 bản EN (W_MALE_YOUNG_EN / W5_HIGH_EN) đã có dòng provenance",
        "kiem_tra_thuong_mai": "đạt (kiểm G14 bằng .work/check_vai_phu_gioi.py --ep 30 --lang en)",
    },
    {
        "file": f".work/g9_role_map_JA_t30.json",
        "loai": "bảng gán vai riêng Tập 30 bản JA (G14/G14b)",
        "cong_cu": ".work/set_voice_t30.py",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Trỏ tới clip VoxCPM2 bản JA (W_MALE_YOUNG_JA / W5_HIGH_JA) đã có dòng provenance",
        "kiem_tra_thuong_mai": "đạt (kiểm G14 bằng .work/check_vai_phu_gioi.py --ep 30 --lang ja)",
    },
]


def main():
    data = json.loads(PROV.read_text(encoding="utf-8"))
    have = {x.get("file") for x in data}
    added = 0
    for item in NEW:
        if item["file"] in have:
            continue
        data.append(item)
        added += 1
    if added:
        PROV.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"provenance.json: thêm {added} mục (tổng {len(data)})")


if __name__ == "__main__":
    main()
