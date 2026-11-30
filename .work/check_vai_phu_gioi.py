#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""G14 — kiểm giới tính giọng vai phụ (N1/N2) có THEO KỊCH BẢN không, và G9 có đạt không.

Luật: AGENTS.md §4b (G14) · 00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md §3.3.

    python3 .work/check_vai_phu_gioi.py --ep 28 --lang vi
    python3 .work/check_vai_phu_gioi.py --ep 28 --lang vi --episodes

Exit 0 = đạt · Exit 1 = TRƯỢT (sai giới, hoặc cặp vai liền kề < 4 nửa cung) ⇒ DỪNG, không sinh audio.
Exit 2 = thiếu dữ liệu (không tìm thấy kịch bản / bảng gán vai / file F0).

Nguồn sự thật cho giới/tuổi: cột "Đặc điểm giọng đọc" trong BẢNG PHÂN VAI của file kịch bản.
Không suy giới từ tên vai (N1/N2) và không suy từ clip đang gán.
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

# --------------------------------------------------------------------------
# Kho giọng phụ: clip -> (giới, tuổi, F0 mẫu Hz, F0 bản đọc T28 Hz hoặc None)
# Số đo lấy từ .work/g9_f0_t28_*.json và assets/voice_ref_voxcpm2_extra/refs.json.
# Thêm clip mới => thêm dòng ở đây + cập nhật bảng trong AGENTS.md §4b.
# --------------------------------------------------------------------------
VOICE_LIB = {
    "H.wav": ("nam", "trung niên", 109.4, 120.6),
    "D_NEW_subbass-husky_t02.wav": ("nam", "trầm", 89.1, 86.0),
    "C_NEW_alto-brisk_t03.wav": ("nữ", "trung niên", 209.6, 205.1),
    "W6_LOW.wav": ("nữ", "trung niên", 179.7, 184.6),
    "W5_HIGH.wav": ("nữ", "trẻ", 292.3, None),
    "M_LOW.wav": ("nam", "trầm", 96.2, None),
    "W_MALE_YOUNG.wav": ("nam", "trẻ", 177.3, 173.3),
    "M_MID.wav": ("nam", "trung niên", 172.3, None),
    # Bộ giọng phụ ĐỒNG NHẤT VI/EN/JA (26/11/2026) — sinh từ cùng prompt, seed quét
    # theo F0 bản VI (xem .work/unified_voice_report.json).
    "W6_LOW_EN.wav": ("nữ", "trung niên", 199.5, None),
    "W_MALE_YOUNG_EN.wav": ("nam", "trẻ", 184.7, None),
    "W6_LOW_JA.wav": ("nữ", "trung niên", 195.7, None),
    "W_MALE_YOUNG_JA.wav": ("nam", "trẻ", 187.3, None),
    # Bộ giọng NỮ TRẺ đồng nhất VI/EN/JA cho vai N2 Tập 30 (26/11/2026) — sinh từ
    # CÙNG prompt W5_HIGH + quét seed, nâng TD-PSOLA về đúng F0 bản VI.
    "W5_HIGH_EN.wav": ("nữ", "trẻ", 296.3, None),
    "W5_HIGH_JA.wav": ("nữ", "trẻ", 296.3, None),
}
# Clip đóng gói riêng cho tập EN/JA/KO: tên không lộ giới => khai tường minh.
# Nguồn: assets/voice_ref_voxcpm2_en2 (N1←W6_LOW_enctrl_t01, N2←W5_HIGH_enctrl_t01),
#         assets/voice_ref_voxcpm2_ja3 (N1←W6_LOW_huskycontralto, N2←W6_LOW_deepalto).
VOICE_ALIAS = {
    "H_EN.wav": ("nam", "trung niên"), "D_EN.wav": ("nam", "trầm"), "C_EN.wav": ("nữ", "trung niên"),
    "N1_EN.wav": ("nữ", "trung niên"), "N2_EN.wav": ("nữ", "trẻ"),
    "H_JA.wav": ("nam", "trung niên"), "D_JA.wav": ("nam", "trầm"), "C_JA.wav": ("nữ", "trung niên"),
    "N1_JA.wav": ("nữ", "trung niên"), "N2_JA.wav": ("nữ", "trung niên"),
    "H_KO.wav": ("nam", "trung niên"), "D_KO.wav": ("nam", "trầm"), "C_KO.wav": ("nữ", "trung niên"),
    "N1_KO.wav": ("nữ", "trung niên"), "N2_KO.wav": ("nữ", "trung niên"),
}

# Vai chính — giới cố định, không đổi theo tập.
MAIN_ROLES = {"H": "nam", "D": "nam", "C": "nữ"}
GUEST_ROLES = ("N1", "N2")

# F0 vai chính (đo trên bản đọc Tập 28) — dùng để kiểm dải an toàn khi thiếu file F0.
F0_MAIN_FALLBACK = {"H": 120.6, "D": 86.0, "C": 205.1}

# Dải F0 bắt buộc cho giọng NAM vai phụ (G14 bước 3).
MALE_BAND = (143.0, 190.0)
MALE_BAND_NEXT_C = (143.0, 153.8)   # khi vai phụ đứng liền kề Chuyên gia
NC_MIN = 4.0


def nc(f1: float, f2: float) -> float:
    """Khoảng cách nửa cung giữa 2 tần số."""
    return abs(12.0 * math.log2(f2 / f1))


# --------------------------------------------------------------------------
# 1. Tìm file kịch bản
# --------------------------------------------------------------------------
LANG_SUFFIX = {"vi": "", "en": "_EN", "ja": "_JA", "ko": "_KO"}

# Nhận diện cột mô tả giọng + từ khóa giới/tuổi, RIÊNG theo ngôn ngữ kịch bản.
# (kịch bản EN/JA dùng bảng vai dịch — cùng cấu trúc, khác từ khóa)
LANG_CFG = {
    "vi": {
        "hdr": ["đặc điểm", "giọng đọc"],
        "male": r"\bNam\b",
        "female": r"\bNữ\b",
        "age": [("vị thành niên", "trẻ"), ("thiếu niên", "trẻ"), ("trẻ", "trẻ"),
                ("trung niên", "trung niên"), ("lớn tuổi", "già"), ("già", "già")],
    },
    "en": {
        "hdr": ["voice characteristic"],
        "male": r"\bmale\b",
        "female": r"\bfemale\b",
        "age": [("middle-aged", "trung niên"), ("middle aged", "trung niên"),
                ("teen", "trẻ"), ("young", "trẻ"),
                ("elderly", "già"), ("old", "già")],
    },
    "ja": {
        "hdr": ["声の特性", "特性"],
        "male": r"男性|男子|少年|男",
        "female": r"女性|女子|少女|女",
        "age": [("中年", "trung niên"), ("年轻", "trung niên"),
                ("少年", "trẻ"), ("少女", "trẻ"), ("若い", "trẻ"), ("若年", "trẻ"),
                ("高齢", "già"), ("老人", "già")],
    },
    "ko": {
        "hdr": ["목소리", "특징"],
        "male": r"남성|남자|남성자",
        "female": r"여성|여자",
        "age": [("중년", "trung niên"), ("젊은", "trẻ"), ("청소년", "trẻ"), ("노인", "già")],
    },
}


def find_script(ep: str, lang: str) -> pathlib.Path | None:
    suffix = LANG_SUFFIX[lang]
    pats = [
        f"01_KICH_BAN/Ho_So_Toi_Pham/Tap{ep}{suffix}/kichban_tap{ep}{suffix}*.md",
        f"01_KICH_BAN/**/Tap{ep}{suffix}/kichban_tap{ep}{suffix}*.md",
    ]
    cands: list[pathlib.Path] = []
    for pat in pats:
        for p in glob.glob(str(ROOT / pat), recursive=True):
            pp = pathlib.Path(p)
            name = pp.name
            if name.startswith("REVIEW_") or name.startswith("NghienCuu"):
                continue
            if lang == "vi" and re.search(r"_(EN|JA|KO)\.md$", name):
                continue
            cands.append(pp)
    if not cands:
        return None
    # Ưu tiên file trong Ho_So_Toi_Pham, rồi file không có đuôi ngày.
    cands.sort(key=lambda p: (0 if "Ho_So_Toi_Pham" in str(p) else 1,
                              1 if re.search(r"_\d{6,8}\.md$", p.name) else 0,
                              p.stat().st_mtime))
    return cands[0]


# --------------------------------------------------------------------------
# 2. Đọc BẢNG PHÂN VAI -> giới + tuổi từ cột "Đặc điểm giọng đọc"
# --------------------------------------------------------------------------
AGE_WORDS = [
    ("trẻ", "trẻ"), ("thiếu niên", "trẻ"), ("vị thành niên", "trẻ"),
    ("trung niên", "trung niên"), ("trung niên", "trung niên"),
    ("già", "già"), ("lớn tuổi", "già"), ("tứ thế", "già"),
]


def parse_role_table(text: str, lang: str = "vi") -> dict[str, dict]:
    """Trả về {vai: {'desc': ..., 'gioi': ..., 'tuoi': ...}} cho các vai trong bảng."""
    cfg = LANG_CFG.get(lang, LANG_CFG["vi"])
    lines = text.splitlines()
    out: dict[str, dict] = {}
    col_desc = None
    for i, line in enumerate(lines):
        if not line.strip().startswith("|"):
            col_desc = None
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        # Hàng tiêu đề: tìm cột mô tả giọng
        if any(any(k.lower() in c.lower() for k in cfg["hdr"]) for c in cells):
            for j, c in enumerate(cells):
                low = c.lower().replace("**", "")
                if any(k.lower() in low for k in cfg["hdr"]):
                    col_desc = j
                    break
            continue
        if not cells:
            continue
        role = cells[0].replace("**", "").strip()
        if role not in ("H", "D", "C", "N1", "N2"):
            continue
        # Cột mô tả: theo header nếu có, nếu không thì tự dò ô nào chứa từ khóa giới
        desc = ""
        if col_desc is not None and col_desc < len(cells):
            desc = cells[col_desc].replace("**", "").strip()
        if not desc:
            for c in cells[1:]:
                cc = c.replace("**", "").strip()
                if re.search(cfg["male"], cc, re.IGNORECASE) or re.search(cfg["female"], cc, re.IGNORECASE):
                    desc = cc
                    break
        if not desc:
            continue
        gioi = detect_gender(desc, lang)
        tuoi = detect_age(desc, lang)
        out[role] = {"desc": desc, "gioi": gioi, "tuoi": tuoi, "line": i + 1}
    return out


def detect_gender(s: str, lang: str = "vi") -> str | None:
    cfg = LANG_CFG.get(lang, LANG_CFG["vi"])
    if re.search(cfg["female"], s, re.IGNORECASE):
        return "nữ"
    if re.search(cfg["male"], s, re.IGNORECASE):
        return "nam"
    return None


def detect_age(s: str, lang: str = "vi") -> str | None:
    cfg = LANG_CFG.get(lang, LANG_CFG["vi"])
    low = s.lower()
    for kw, age in cfg["age"]:
        if kw.lower() in low:
            return age
    return None


# --------------------------------------------------------------------------
# 3. Bảng gán vai + clip -> giới
# --------------------------------------------------------------------------
ROLE_MAP_FILE = {"vi": "g9_role_map.json", "en": "g9_role_map_EN.json",
                 "ja": "g9_role_map_JA.json", "ko": "g9_role_map_KO.json"}


def clip_gender(clip: str) -> tuple[str | None, str | None, str]:
    """(giới, tuổi, nguồn) của 1 clip theo kho VOICE_LIB / VOICE_ALIAS."""
    name = os.path.basename(clip)
    if name in VOICE_LIB:
        g, age, _, _ = VOICE_LIB[name]
        return g, age, "VOICE_LIB"
    if name in VOICE_ALIAS:
        g, age = VOICE_ALIAS[name]
        return g, age, "VOICE_ALIAS"
    # Suy theo tên: H/D = nam, C = nữ, W* = nữ (trừ W_MALE...), M* = nam
    if "MALE" in name.upper():
        return "nam", None, "suy tên"
    if re.match(r"^[MW]", name):
        if name.upper().startswith("M"):
            return "nam", None, "suy tên"
        return "nữ", None, "suy tên"
    return None, None, "không rõ"


# --------------------------------------------------------------------------
# 4. Kiểm G9
# --------------------------------------------------------------------------
def check_g9(medians: dict, adjacent: dict) -> list[str]:
    errs = []
    for pair, dist in adjacent.items():
        try:
            d = float(dist)
        except (TypeError, ValueError):
            continue
        if d < NC_MIN:
            errs.append(f"G9 TRƯỢT: cặp liền kề {pair} chỉ cách {d:.2f} nc (< {NC_MIN})")
    return errs


def main() -> int:
    ap = argparse.ArgumentParser(description="G14 — kiểm giới giọng vai phụ theo kịch bản + G9")
    ap.add_argument("--ep", required=True, help="số tập, ví dụ 28")
    ap.add_argument("--lang", default="vi", choices=["vi", "en", "ja", "ko"])
    ap.add_argument("--episodes", action="store_true", help="kiểm các ngôn ngữ còn lại của cùng tập")
    args = ap.parse_args()

    langs = ["vi", "en", "ja", "ko"] if args.episodes else [args.lang]
    rc = 0
    for lang in langs:
        print(f"\n{'='*78}\nTẬP {args.ep} · ngôn ngữ {lang.upper()}\n{'='*78}")
        rc = max(rc, check_one(args.ep, lang))
    print()
    if rc == 1:
        print("⇒ TRƯỢT G14/G9 — DỪNG, không sinh audio.")
    elif rc == 2:
        print("⇒ THIẾU DỮ LIỆU — cần bổ sung file kịch bản / bảng gán vai / file F0.")
    else:
        print("⇒ ĐẠT.")
    return rc


def check_one(ep: str, lang: str) -> int:
    # --- kịch bản ---
    script = find_script(ep, lang)
    if script is None:
        print(f"[THIẾU] Không tìm thấy kịch bản tập {ep} ({lang}).")
        return 2
    roles = parse_role_table(script.read_text(encoding="utf-8", errors="replace"), lang)
    print(f"Kịch bản: {script.relative_to(ROOT)}")
    if not roles and lang != "vi":
        # Bản dịch EN/JA/KO thường chỉ có bảng "Voices" dạng văn xuôi, KHÔNG có bảng
        # "Đặc điểm giọng đọc" như bản VN. G14 bước 6 yêu cầu GIỚI phải KHỚP giữa
        # các bản ngôn ngữ ⇒ nguồn sự thật là BẢNG PHÂN VAI của bản VN.
        vi_script = find_script(ep, "vi")
        if vi_script is not None:
            roles = parse_role_table(vi_script.read_text(encoding="utf-8", errors="replace"), "vi")
            if roles:
                print(f"[G14] Bản {lang.upper()} không có bảng 'Đặc điểm giọng đọc' — "
                      f"dùng BẢNG PHÂN VAI của bản VN: {vi_script.relative_to(ROOT)}")
    if not roles:
        print("[THIẾU] Không đọc được BẢNG PHÂN VAI (cột 'Đặc điểm giọng đọc').")
        return 2

    # --- bảng gán vai ---
    # Ưu tiên bảng gán vai RIÊNG theo tập (g9_role_map[_EN|_JA]_tXX.json) khi có —
    # giới N1/N2 có thể đảo ngược giữa các tập theo kịch bản (G14) mà bảng gán
    # vai chung vẫn giữ nguyên cho các tập đã sản xuất.
    mp_ep = WORK / (ROLE_MAP_FILE[lang].replace(".json", f"_t{ep}.json"))
    mp = mp_ep if mp_ep.exists() else (WORK / ROLE_MAP_FILE[lang])
    if not mp.exists():
        print(f"[THIẾU] Không có bảng gán vai {mp.name}.")
        return 2
    role_map = json.loads(mp.read_text(encoding="utf-8"))
    print(f"Bảng gán vai: {mp.relative_to(ROOT)}")

    # --- F0 ---
    f0_path = WORK / f"g9_f0_t{ep}_{lang}.json"
    medians, adjacent = {}, {}
    if f0_path.exists():
        d = json.loads(f0_path.read_text(encoding="utf-8"))
        medians = d.get("medians", {}) or {}
        adjacent = d.get("adjacent_pairs", {}) or {}
        print(f"Số đo F0: {f0_path.relative_to(ROOT)}")
    else:
        print(f"[CẢNH BÁO] Chưa có {f0_path.name} — không đo được G9 trên bản đọc. "
              f"Hãy chạy phép đo F0 của tập rồi chạy lại script này.")

    errors: list[str] = []
    warns: list[str] = []

    # --- vai chính: giới cố định ---
    for role, gioi in MAIN_ROLES.items():
        if role in roles and roles[role]["gioi"] and roles[role]["gioi"] != gioi:
            errors.append(f"Vai chính {role}: kịch bản ghi '{roles[role]['desc']}' ({roles[role]['gioi']}) "
                          f"nhưng vai này cố định là {gioi} — kiểm lại kịch bản.")

    # --- vai phụ ---
    print("\n--- Vai phụ (N1/N2) ---")
    for role in GUEST_ROLES:
        if role not in roles:
            warns.append(f"{role}: kịch bản không ghi rõ đặc điểm giọng đọc — không kiểm được giới.")
            continue
        want = roles[role]["gioi"]
        want_age = roles[role]["tuoi"]
        clip = role_map.get(role)
        if not clip:
            errors.append(f"{role}: bảng gán vai chưa gán clip — phải gán theo G14 bước 2.")
            continue
        got, got_age, src = clip_gender(clip)
        ok = (want is not None and got == want)
        flag = "OK " if ok else "SAI"
        print(f"[{flag}] {role}: kịch bản = {want or '?'}"
              f"{' (' + want_age + ')' if want_age else ''} | clip = {clip}"
              f" ({got or '?'}{' · ' + got_age if got_age else ''} · {src})")
        if want and got and want != got:
            errors.append(f"{role}: kịch bản ghi {want} nhưng clip {clip} là {got} "
                          f"— đổi clip theo G14 (không được sửa kịch bản để hợp giọng).")
        if want and got == want and want_age and got_age and want_age != got_age:
            warns.append(f"{role}: kịch bản ghi '{want_age}' nhưng clip là '{got_age}' — xem lại nếu tuổi quan trọng.")

    # --- G9 ---
    print("\n--- G9 (cặp vai liền kề, ngưỡng ≥ 4.0 nc) ---")
    if adjacent:
        for pair, dist in adjacent.items():
            try:
                d = float(dist)
            except (TypeError, ValueError):
                continue
            mark = "OK " if d >= NC_MIN else "TRUOT"
            print(f"[{mark}] {pair}: {d:.2f} nc")
    else:
        print("[CẢNH BÁO] Chưa có danh sách cặp liền kề để đo.")
    errors += check_g9(medians, adjacent)

    # --- audio đã xuất có khớp bảng gán vai hiện tại không ---
    stale_roles: set[str] = set()
    if medians:
        print("\n--- Audio đã xuất vs bảng gán vai hiện tại ---")
        for role in list(MAIN_ROLES) + list(GUEST_ROLES):
            f0 = medians.get(role)
            clip = role_map.get(role)
            if not f0 or not clip:
                continue
            exp = VOICE_LIB.get(os.path.basename(clip))
            if not exp:
                continue
            ref = exp[2]
            if abs(f0 - ref) > 20:
                stale_roles.add(role)
                warns.append(
                    f"{role}: audio đã xuất có F0 {f0:.1f} Hz nhưng bảng gán vai hiện tại là "
                    f"'{clip}' (F0 mẫu {ref} Hz) ⇒ audio cũ dùng clip khác — cần dựng lại "
                    f"(nếu đã chốt để sau thì bỏ qua, xem bảng 'Tồn đọng đã biết' trong AGENTS.md).")
        if not stale_roles:
            print("[OK ] audio đã xuất khớp bảng gán vai hiện tại.")

    # --- dải F0 giọng nam vai phụ ---
    print("\n--- Dải F0 giọng NAM vai phụ (143–190 Hz; 143–153,8 Hz nếu liền kề Chuyên gia) ---")
    for role in GUEST_ROLES:
        if role not in roles or roles[role]["gioi"] != "nam":
            continue
        clip = role_map.get(role) or ""
        clip_g, _, _ = clip_gender(clip)
        if clip_g == "nữ":
            # Clip đang gán vốn là nữ => lỗi sai giới đã báo ở trên, không kiểm dải nam.
            print(f"[--] {role}: kịch bản cần NAM nhưng clip {os.path.basename(clip)} là nữ "
                  f"— chọn lại clip nam theo G14 (bước 2).")
            continue
        f0 = medians.get(role)
        if f0 is None:
            warns.append(f"{role}: nam nhưng chưa có F0 đo trên bản đọc — chưa kiểm được dải an toàn.")
            continue
        lo, hi = MALE_BAND
        # nếu vai phụ liền kề C thì phải nằm dưới 153,8 Hz
        next_c = any(pair.split("-")[0] == role and pair.split("-")[1] == "C" for pair in adjacent)
        if next_c:
            lo, hi = MALE_BAND_NEXT_C
        inside = lo <= f0 <= hi
        mark = "OK " if inside else "TRUOT"
        print(f"[{mark}] {role}: F0 {f0:.1f} Hz (dải {lo:.0f}–{hi:.0f} Hz"
              f"{' · liền kề C ⇒ dải hẹp' if next_c else ''})")
        if not inside:
            msg = (f"{role}: F0 {f0:.1f} Hz nằm ngoài dải an toàn {lo:.0f}–{hi:.0f} Hz "
                   f"(≥ 4 nc với Host/Điều tra viên{' và Chuyên gia' if next_c else ''}).")
            if role in stale_roles:
                # audio đã xuất từ trước khi đổi bảng gán vai ⇒ không phải lỗi mới
                warns.append(msg + " — nhưng đây là audio ĐÃ XUẤT từ clip cũ (xem cảnh báo ở trên).")
            else:
                errors.append(msg)
        for main, fm in F0_MAIN_FALLBACK.items():
            d = nc(fm, f0)
            if d < NC_MIN:
                warns.append(f"{role} ({f0:.1f} Hz) cách {main} ({fm} Hz) chỉ {d:.2f} nc "
                             f"— vi phạm G9 nếu đứng liền kề {main}.")

    # --- tổng kết ---
    if errors:
        print("\nLỖI:")
        for e in errors:
            print("  ✗", e)
    if warns:
        print("\nCẢNH BÁO:")
        for w in warns:
            print("  !", w)
    if errors:
        return 1
    if not f0_path.exists():
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
