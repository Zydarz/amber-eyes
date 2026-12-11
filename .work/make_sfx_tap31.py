#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh .work/sfx_tap31.json + _EN + _JA — bảng âm thanh stereo của Tập 31.

Tập 31 — hồ sơ Đoàn Văn Sáng (Lạng Sơn / Hưng Yên, 2025). Kịch bản có 3 mốc SFX:
  1.05 — tiếng lật hồ sơ khô khốc + tiếng tích tắc đồng hồ chậm rãi
  2.08 — tiếng chuông điện thoại đổ hồi ngắn, rồi im bặt
  4.04 — tiếng còi xe tuần tra xa xa, tiếng băng rào phong tỏa hiện trường

Cấu trúc sheet theo mẫu Tập 36 (.work/sfx_tap36.json): `ambience` (nền theo hồi) +
`cues` (tiếng động đúng mốc). Mỗi ngôn ngữ MỘT sheet riêng vì mã câu của 3 bản
kịch bản KHÔNG giống nhau (VI/EN 40 lượt nói · JA 29 lượt nói) — build_audio3.py bỏ
qua ambience nếu mã đầu/cuối không tồn tại trong timeline của ngôn ngữ đó.

Mức dB âm hơn = nhỏ hơn (tính theo RMS lời, giống mọi lớp khác).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
SFX = ROOT / "assets" / "sfx"

# nền theo hồi: (file, dB) — file trong assets/sfx/ hoặc assets/sfx/t2/
AMBIENCE_BY_ACT = {
    1: ("t2/amb_winter_wind.wav", -31),    # "Tiếng gió lạnh miền núi phía Bắc"
    2: ("t2/amb_office_night.wav", -31),   # điều tra ban đêm trên mạng
    3: ("t2/amb_basement.wav", -31),       # mổ xẻ cấu trúc nhân cách
    4: ("t2/amb_road_night.wav", -31),     # phong tỏa hiện trường Hữu Lũng
    5: ("t2/amb_office_night.wav", -32),   # suy ngẫm, bài học
}

# tiếng động tại các mốc SFX của kịch bản. Mã mốc KHÁC NHAU giữa 3 bản kịch bản
# (VI/EN: 1.05 · 2.08 · 4.04 — JA: 1.04 · 2.05 · 4.04) nhưng MÔ TẢ GIỐNG NHAU ⇒ ánh xạ
# theo THỨ TỰ các mốc SFX trong kịch bản: slot 1 = lật hồ sơ + đồng hồ,
# slot 2 = chuông điện thoại, slot 3 = còi xe tuần tra + băng rào.
CUES_BY_SLOT = [
    [   # slot 1 — lật hồ sơ khô khốc + tích tắc đồng hồ chậm rãi
        (0.0, "paper_rustle.wav", -25),
        (0.5, "t2/fx_paper_folder.wav", -24),
        (1.2, "clock_tick.wav", -28),
    ],
    [   # slot 2 — chuông điện thoại đổ hồi ngắn, rồi im bặt
        (0.0, "fx_phone_ring_landline_night.wav", -24),
        (1.4, "fx_phone_vibrate.wav", -26),
    ],
    [   # slot 3 — còi xe tuần tra xa xa + băng rào phong tỏa hiện trường
        (0.0, "police_siren_distant.wav", -26),
        (0.8, "amb_alarm_siren_distant.wav", -28),
    ],
]


def act_bounds(script):
    """{hồi: (mã câu đầu, mã câu cuối)} theo script."""
    out = {}
    for e in script:
        if e["kind"] != "LOI" or not e["sentences"]:
            continue
        a = out.get(e["act"])
        if a is None:
            out[e["act"]] = [e["sentences"][0]["id"], e["sentences"][-1]["id"]]
        else:
            a[1] = e["sentences"][-1]["id"]
    return {k: tuple(v) for k, v in out.items()}


def main():
    langs = (("vi", "script_tap31.json", "sfx_tap31.json"),
             ("en", "script_tap31_EN.json", "sfx_tap31_EN.json"),
             ("ja", "script_tap31_JA.json", "sfx_tap31_JA.json"))
    bad = 0
    for lang, sf, af in langs:
        script = json.loads((WORK / sf).read_text(encoding="utf-8"))
        bounds = act_bounds(script)
        ids = {s["id"] for e in script for s in e.get("sentences", [])}
        markers = [e["id"] for e in script if e["kind"] == "SFX"]

        amb = []
        for act in sorted(bounds):
            if act not in AMBIENCE_BY_ACT:
                continue
            name, db = AMBIENCE_BY_ACT[act]
            a, b = bounds[act]
            amb.append([a, b, name, db])

        cues = []
        if len(markers) != len(CUES_BY_SLOT):
            print(f"  !! {lang}: kịch bản có {len(markers)} mốc SFX "
                  f"{markers} nhưng bảng cue có {len(CUES_BY_SLOT)} slot")
            bad += 1
        for mid, slot in zip(markers, CUES_BY_SLOT):
            for off, name, db in slot:
                cues.append([mid, "start", off, name, db])

        # kiểm tra file tồn tại
        for _, _, name, _db in amb:
            if not (SFX / name).exists():
                print(f"  !! {lang}: thiếu file ambience {name}")
                bad += 1
        for _, _, _, name, _db in cues:
            if not (SFX / name).exists():
                print(f"  !! {lang}: thiếu file cue {name}")
                bad += 1

        sheet = {
            "_doc": f"Bảng âm thanh stereo Tập 31 — hồ sơ Đoàn Văn Sáng (Lạng Sơn / Hưng Yên 2025) · {lang.upper()}. "
                    f"Đọc bởi build_audio3.py::place_sheet(). Mọi file đã kiểm tồn tại trong assets/sfx/.",
            "_note": "Nền theo hồi + tiếng động đúng mốc SFX của kịch bản (1.05 · 2.08 · 4.04). "
                     "Mức dB âm hơn = nhỏ hơn; nền hạ thêm 4 dB khi có lời (xem place_sheet). "
                     "Mã câu tính theo script của ĐÚNG ngôn ngữ này.",
            "ambience": amb,
            "cues": cues,
            "music_drop": {"ranges": []},
        }
        (WORK / af).write_text(json.dumps(sheet, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{af:<22}: {len(amb)} nền · {len(cues)} tiếng động · hồi {sorted(bounds)}")
    if bad:
        print(f"!! {bad} lỗi — DỪNG")
        sys.exit(1)


if __name__ == "__main__":
    main()
