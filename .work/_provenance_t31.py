#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thêm dòng provenance cho các tài sản Tập 31 (L7 — mọi tài sản phải có dòng).

Chạy sau khi 3 ngôn ngữ xong master:
    /Users/duonganhhai/ai/.venv/bin/python3 .work/_provenance_t31.py

Không ghi đè dòng cũ: nếu `file` đã có trong provenance.json thì giữ nguyên,
chỉ báo "đã có".
"""
import json
import pathlib
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROV = ROOT / "provenance.json"
NGAY = "2026-12-10"

CONG_CU_TTS = ("Higgs Audio v3 (bosonai/higgs-audio-v3-tts-4b, MLX) clone giọng từ clip VoxCPM2; "
               "QC bằng faster-whisper (CER) + UTMOSv2 (MOS); trộn bằng .work/build_audio3.py; "
               "điều phối bằng .work/run_audio_qc.py")
DIEU_KHOAN = ("Giọng tổng hợp từ mô tả văn bản (VoxCPM2), không clone giọng người thật; "
              "Apache-2.0, thương mại tự do; nhạc/SFX kho của dự án")

# (file, loai, cong_cu, dieu_khoan, kiem_tra)
MAU = [
    # ---------------------------------------------------------------- master VI
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31/xuat_ban/Tap31_master.mp3",
     "master audio tập 31 — Tiếng Việt · 242 câu · 2249s · Higgs Audio v3 + giọng mẫu VoxCPM2",
     CONG_CU_TTS, DIEU_KHOAN,
     "đạt (A13/A14/A17/H24 · G9 đạt · CER median 9,19 % · UTMOS 2,61)"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31/xuat_ban/Tap31_master.wav",
     "master audio (WAV 44,1 kHz stereo) tập 31 — Tiếng Việt · 242 câu · 2249s · Higgs Audio v3 + giọng mẫu VoxCPM2",
     CONG_CU_TTS, DIEU_KHOAN,
     "đạt (A13/A14/A17/H24 · G9 đạt · CER median 9,19 % · UTMOS 2,61)"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31/xuat_ban/Tap31.srt",
     "phụ đề bản tiếng việt Tập 31",
     "Tạo bằng .work/subtitles.py từ timeline_s_t31.json dựng bởi .work/generate_higgs_prod_t31.py",
     "Phụ đề tự sinh từ kịch bản đã khai báo quyền sử dụng trong hồ sơ tập", "đạt"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31/xuat_ban/CanNghe_Tap31_VI_higgs.md",
     "bảng nghe kiểm Tập 31 (VI) — 208 câu (CER > 15 % hoặc MOS < 3,0) · lỗi cứng còn lại 131 (chủ yếu cờ đầu câu) · 2 UNKNOWN",
     ".work/run_audio_qc.py + qc_head_gate.py + qc_voice_sentence.py + qc_intro_gate.py",
     "giọng mẫu tự tạo bằng VoxCPM2 (Apache-2.0) · BGM tự tổng hợp trong assets/bgm/ — không dùng tài sản bên thứ ba",
     "đạt (A13/A14/H24 + A4.4 nhạc intro kênh)"),
    # ---------------------------------------------------------------- master EN
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_EN/xuat_ban/Tap31_EN_master.mp3",
     "master audio tập 31 — Tiếng Anh · 249 câu · 2263s · Higgs Audio v3 + giọng mẫu VoxCPM2",
     CONG_CU_TTS, DIEU_KHOAN,
     "đạt (A13/A14/A17/H24 · CER median 0,00 % · UTMOS 3,42 · hạn chế G9: N1→C 0,53 nc)"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_EN/xuat_ban/Tap31_EN_master.wav",
     "master audio (WAV 44,1 kHz stereo) tập 31 — Tiếng Anh · 249 câu · 2263s · Higgs Audio v3 + giọng mẫu VoxCPM2",
     CONG_CU_TTS, DIEU_KHOAN,
     "đạt (A13/A14/A17/H24 · CER median 0,00 % · UTMOS 3,42 · hạn chế G9: N1→C 0,53 nc)"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_EN/xuat_ban/Tap31_EN.srt",
     "phụ đề bản tiếng anh Tập 31",
     "Tạo bằng .work/subtitles.py từ timeline_s_EN_t31.json dựng bởi .work/generate_higgs_prod_t31.py",
     "Phụ đề tự sinh từ kịch bản đã khai báo quyền sử dụng trong hồ sơ tập", "đạt"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_EN/xuat_ban/CanNghe_Tap31_EN_higgs.md",
     "bảng nghe kiểm Tập 31 (EN) — 59 câu (CER > 2 % hoặc MOS < 3,0) · lỗi cứng còn lại 23 · 4 UNKNOWN",
     ".work/run_audio_qc.py + qc_head_gate.py + qc_voice_sentence.py + qc_intro_gate.py",
     "giọng mẫu tự tạo bằng VoxCPM2 (Apache-2.0) · BGM tự tổng hợp trong assets/bgm/ — không dùng tài sản bên thứ ba",
     "đạt (A13/A14/H24 + A4.4 nhạc intro kênh)"),
    # ---------------------------------------------------------------- master JA
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_JA/xuat_ban/Tap31_JA_master.mp3",
     "master audio tập 31 — Tiếng Nhật · 279 câu · 2658,0 s · bản kể lại 29 lượt nói (không có vai chuyên gia C) · Higgs Audio v3 + giọng mẫu VoxCPM2",
     CONG_CU_TTS, DIEU_KHOAN,
     "đạt (A13/A14/A17/H24 · G9 đạt · CER median 7,25 % · UTMOS 2,93) · hạn chế đã chốt 10/12/2026: 3 câu REGEN M3b (1.02#13, 2.03#21, 5.06#10) được chấp nhận, không sinh lại vòng 4"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_JA/xuat_ban/Tap31_JA_master.wav",
     "master audio (WAV 44,1 kHz stereo) tập 31 — Tiếng Nhật · 279 câu · 2658,0 s · Higgs Audio v3 + giọng mẫu VoxCPM2",
     CONG_CU_TTS, DIEU_KHOAN,
     "đạt (A13/A14/A17/H24 · G9 đạt · CER median 7,25 % · UTMOS 2,93) · hạn chế đã chốt 10/12/2026: 3 câu REGEN M3b (1.02#13, 2.03#21, 5.06#10) được chấp nhận, không sinh lại vòng 4"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_JA/xuat_ban/Tap31_JA.srt",
     "phụ đề bản tiếng nhật Tập 31",
     "Tạo bằng .work/subtitles.py từ timeline_s_JA_t31.json dựng bởi .work/generate_higgs_prod_t31.py",
     "Phụ đề tự sinh từ kịch bản đã khai báo quyền sử dụng trong hồ sơ tập", "đạt"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_JA/xuat_ban/CanNghe_Tap31_JA_higgs.md",
     "bảng nghe kiểm Tập 31 (JA) — 180 câu (CER > 15 % hoặc MOS < 3,0) · lỗi cứng còn lại 35 (30 cờ đầu câu + 3 REGEN M3b + 2 UNKNOWN)",
     ".work/run_audio_qc.py + qc_head_gate.py + qc_voice_sentence.py + qc_intro_gate.py",
     "giọng mẫu tự tạo bằng VoxCPM2 (Apache-2.0) · BGM tự tổng hợp trong assets/bgm/ — không dùng tài sản bên thứ ba",
     "đạt (A13/A14/H24 + A4.4 nhạc intro kênh)"),
    # ---------------------------------------------------------------- cấu hình tập
    (".work/acting_tap31.json",
     "file diễn xuất & nhịp nghỉ Tập 31 (VI) — 242 câu, 100 % câu có khoảng nghỉ 0,45–0,9 s",
     ".work/make_acting_tap31.py", "A13 (mỗi ngôn ngữ một file riêng) · G3/G4/G5", "đạt (qc_pause_gate.py --pre)"),
    (".work/acting_tap31_EN.json",
     "file diễn xuất & nhịp nghỉ Tập 31 (EN) — 249 câu, 100 % câu có khoảng nghỉ 0,45–0,9 s",
     ".work/make_acting_tap31.py", "A13 (mỗi ngôn ngữ một file riêng) · G3/G4/G5", "đạt (qc_pause_gate.py --pre)"),
    (".work/acting_tap31_JA.json",
     "file diễn xuất & nhịp nghỉ Tập 31 (JA) — 279 câu, 100 % câu có khoảng nghỉ 0,45–0,9 s",
     ".work/make_acting_tap31.py", "A13 (mỗi ngôn ngữ một file riêng) · G3/G4/G5", "đạt (qc_pause_gate.py --pre)"),
    (".work/sfx_tap31.json",
     "bảng âm thanh Tập 31 (VI) — 5 nền theo hồi + 7 tiếng động tại mốc SFX 1.05/2.08/4.04",
     ".work/make_sfx_tap31.py", "SFX tự tổng hợp trong assets/sfx/ — không dùng tài sản bên thứ ba", "đạt (mọi file SFX tồn tại)"),
    (".work/sfx_tap31_EN.json",
     "bảng âm thanh Tập 31 (EN) — 5 nền theo hồi + 7 tiếng động tại mốc SFX",
     ".work/make_sfx_tap31.py", "SFX tự tổng hợp trong assets/sfx/ — không dùng tài sản bên thứ ba", "đạt (mọi file SFX tồn tại)"),
    (".work/sfx_tap31_JA.json",
     "bảng âm thanh Tập 31 (JA) — 5 nền theo hồi + 7 tiếng động tại mốc SFX (mã mốc theo kịch bản JA)",
     ".work/make_sfx_tap31.py", "SFX tự tổng hợp trong assets/sfx/ — không dùng tài sản bên thứ ba", "đạt (mọi file SFX tồn tại)"),
    (".work/g9_role_map_EN_t31.json",
     "bảng gán vai riêng Tập 31 bản EN (G14/G14b) — cập nhật 09/12/2026: ghi nhận hạn chế G9, KHÔNG đổi giọng",
     ".work/set_voice_t31.py (bảng có sẵn từ 27/11/2026, chỉ ghi chú quyết định)",
     "Giọng mẫu EN: H_EN · D_EN · C_EN · W_MALE_YOUNG_EN (N1) · W5_HIGH_EN (N2) — bộ riêng EN, không trộn với VI",
     "hạn chế G9 1 cặp N1→C = 0,53 nc (người dùng chốt 09/12/2026: giữ nguyên giọng, ghi hạn chế)"),
    (".work/generate_higgs_prod_t31.py",
     "script sinh audio Tập 31 (VI/EN/JA) — có --phase gen|asr|pick|utmos|finalize cho bộ điều phối run_audio_qc.py",
     ".work/generate_higgs_prod_t31.py", "M1/M2/M3/M4/M7 · G9 đo trên bản đã sinh",
     "đạt (242/249/279 câu · 3 ngôn ngữ · 3 vòng multi-take)"),
    (".work/make_acting_tap31.py",
     "script sinh file diễn xuất Tập 31 cho 3 ngôn ngữ (mã câu khác nhau giữa 3 kịch bản)",
     ".work/make_acting_tap31.py", "A13 · G3/G4/G5", "đạt (0 mã lạ · 100 % câu có nghỉ)"),
    (".work/make_sfx_tap31.py",
     "script sinh bảng âm thanh Tập 31 cho 3 ngôn ngữ (ánh xạ mốc SFX theo thứ tự)",
     ".work/make_sfx_tap31.py", "A2 · SFX kho của dự án", "đạt (mọi file SFX tồn tại)"),
    ("90_LUU_TRU/BaoCao_Audio_Tap31_20261210.md",
     "báo cáo sản xuất audio Tập 31 (VI/EN/JA) — số đo QC, hạn chế, quyết định",
     ".work/run_audio_qc.py + các cổng QC", "L6 — ghi lại mọi quyết định trong lượt làm", "đạt"),
    ("90_LUU_TRU/Quyet_Dinh_Tap31_20261209.md",
     "quyết định & bài học lượt sản xuất audio Tập 31",
     "ghi tay trong lượt làm", "L6", "đạt"),
    ("90_LUU_TRU/Quy_Trinh_San_Xuat_Audio_Tap31_20261210.md",
     "tài liệu quy trình sản xuất audio Tập 31 (VI/EN/JA) — 8 bước, thời gian thực tế, phân tích lỗi, 4 đề xuất tối ưu",
     "ghi tay trong lượt làm", "L6 — ghi lại mọi quyết định trong lượt làm", "đạt"),
    (".work/_fix_ja_stage_dirs_t31_20261210.md",
     "ghi chú sửa lỗi tách JSON kịch bản JA — bỏ 4 chỉ dẫn sân khấu [Pause] khỏi tập lời đọc, 0 câu thoại bị đổi lời/vai",
     ".work/_fix_ja_stage_dirs_t31.py", "L6 · bản gốc sao lưu .work/_cu/t31_20261210/", "đạt"),
    (".work/g9_role_map_t31.json",
     "bảng gán vai riêng Tập 31 bản VI (G14) — H=H.wav · D=D_NEW_subbass-husky_t02.wav · C=C_NEW_alto-brisk_t03.wav · N1=W5_HIGH.wav · N2=M_MID.wav",
     "bảng có sẵn từ 27/11/2026", "Giọng mẫu VI tự tạo bằng VoxCPM2 (Apache-2.0) — không dùng tài sản bên thứ ba",
     "đạt (G9 đạt toàn bộ 10 cặp vai liền kề)"),
    (".work/g9_role_map_JA_t31.json",
     "bảng gán vai riêng Tập 31 bản JA (G14) — N1=W_MALE_YOUNG_JA.wav · N2=W5_HIGH_JA.wav",
     "bảng có sẵn từ 27/11/2026", "Giọng mẫu JA tự tạo bằng VoxCPM2 (Apache-2.0) — không dùng tài sản bên thứ ba",
     "đạt (G9 đạt toàn bộ 6 cặp vai liền kề)"),
    ("02_SAN_XUAT/Ho_So_Toi_Pham/Tap31_xuat_ban_3_ngon_ngu_20261210.zip",
     "gói nén 3 thư mục thành phẩm Tập 31 (VI/EN/JA) — 15 file · 1,23 GiB · giữ cấu trúc Tap31*/xuat_ban/",
     "zip -r -X (macOS) từ 02_SAN_XUAT/Ho_So_Toi_Pham/",
     "chỉ chứa tài sản đã khai báo quyền sử dụng ở các dòng provenance phía trên",
     "đạt (unzip -t: No errors detected · 15/15 mục CRC OK)"),
]


def main():
    prov = json.loads(PROV.read_text(encoding="utf-8"))
    co = {e.get("file") for e in prov}
    them = 0
    for f, loai, cc, dk, kt in MAU:
        if f in co:
            print(f"  = đã có: {f}")
            continue
        p = ROOT / f
        if not p.exists():
            print(f"  !! THIẾU FILE: {f} — bỏ qua")
            continue
        prov.append({"file": f, "loai": loai, "cong_cu": cc, "ngay": NGAY,
                     "prompt": None, "dieu_khoan": dk, "kiem_tra_thuong_mai": kt})
        co.add(f)
        them += 1
        print(f"  + thêm: {f}")
    PROV.write_text(json.dumps(prov, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"provenance.json: {len(prov)} dòng (thêm {them})")


if __name__ == "__main__":
    main()
