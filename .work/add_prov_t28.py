#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghi dòng provenance cho sản phẩm audio Tập 28 (L7).

    python3 .work/add_prov_t28.py
"""
import json
import pathlib
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROV = ROOT / "provenance.json"
EP = "28"
NGAY = date.today().isoformat()

NEW = [
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}/xuat_ban/Tap{EP}_master.mp3",
        "loai": "audio master tiếng Việt (Higgs Audio v3, 240 câu)",
        "cong_cu": "Higgs Audio v3 (bosonai/higgs-audio-v3-tts-4b) trên Apple Silicon MLX · "
                   "giọng mẫu VoxCPM2 · trộn build_audio3.py (voice + BGM + SFX, loudnorm 2 lượt −16 LUFS)",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Giọng mẫu tự tạo bằng VoxCPM2 (Apache-2.0, attribution_required=false) · "
                      "SFX/BGM tự tổng hợp trong assets/ — không dùng tài sản bên thứ ba",
        "kiem_tra_thuong_mai": "đạt (A13/A14/H24 + EBU R128 đo trong báo cáo CanNghe)",
    },
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}/xuat_ban/Tap{EP}_master.wav",
        "loai": "audio master tiếng Việt (bản wav 48 kHz stereo)",
        "cong_cu": "build_audio3.py (bản gốc trước khi nén mp3)",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Kênh tự tạo", "kiem_tra_thuong_mai": "đạt",
    },
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}/xuat_ban/Tap{EP}.srt",
        "loai": "phụ đề tiếng Việt",
        "cong_cu": ".work/subtitles.py (sinh từ timeline_s_t28.json đo thật sau khi trộn)",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Kênh tự tạo", "kiem_tra_thuong_mai": "đạt",
    },
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}_EN/xuat_ban/Tap{EP}_EN_master.mp3",
        "loai": "audio master tiếng Anh (Higgs Audio v3, 240 câu)",
        "cong_cu": "Higgs Audio v3 trên MLX · giọng mẫu VoxCPM2 bản EN (dataset_voxcpm2_en) · build_audio3.py",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Giọng mẫu tự tạo bằng VoxCPM2 · không dùng tài sản bên thứ ba",
        "kiem_tra_thuong_mai": "đạt (A13/A14/H24 + EBU R128 đo trong báo cáo CanNghe)",
    },
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}_EN/xuat_ban/Tap{EP}_EN_master.wav",
        "loai": "audio master tiếng Anh (bản wav 48 kHz stereo)",
        "cong_cu": "build_audio3.py (bản gốc trước khi nén mp3)",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Kênh tự tạo", "kiem_tra_thuong_mai": "đạt",
    },
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}_EN/xuat_ban/Tap{EP}_EN.srt",
        "loai": "phụ đề tiếng Anh",
        "cong_cu": ".work/subtitles.py (sinh từ timeline_s_EN_t28.json đo thật sau khi trộn)",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Kênh tự tạo", "kiem_tra_thuong_mai": "đạt",
    },
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}_JA/xuat_ban/Tap{EP}_JA_master.mp3",
        "loai": "audio master tiếng Nhật (Higgs Audio v3, 240 câu)",
        "cong_cu": "Higgs Audio v3 trên MLX · giọng mẫu VoxCPM2 bản JA (dataset_voxcpm2_ja) · build_audio3.py",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Giọng mẫu tự tạo bằng VoxCPM2 · không dùng tài sản bên thứ ba",
        "kiem_tra_thuong_mai": "đạt (A13/A14/H24 + EBU R128 đo trong báo cáo CanNghe)",
    },
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}_JA/xuat_ban/Tap{EP}_JA_master.wav",
        "loai": "audio master tiếng Nhật (bản wav 48 kHz stereo)",
        "cong_cu": "build_audio3.py (bản gốc trước khi nén mp3)",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Kênh tự tạo", "kiem_tra_thuong_mai": "đạt",
    },
    {
        "file": f"02_SAN_XUAT/Ho_So_Toi_Pham/Tap{EP}_JA/xuat_ban/Tap{EP}_JA.srt",
        "loai": "phụ đề tiếng Nhật",
        "cong_cu": ".work/subtitles.py (sinh từ timeline_s_JA_t28.json đo thật sau khi trộn)",
        "ngay": NGAY, "prompt": None,
        "dieu_khoan": "Kênh tự tạo", "kiem_tra_thuong_mai": "đạt",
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
