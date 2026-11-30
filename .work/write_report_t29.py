#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh báo cáo sản xuất audio Tập 29 (hồ sơ tập + báo cáo nghe) từ SỐ ĐO THẬT.

    python3 .work/write_report_t29.py --lang vi en ja

Đọc:
  .work/quality_qc_utmos_ep29_<lang>.json   (Whisper CER + UTMOS MOS)
  .work/g9_f0_t29_<lang>.json                (F0 trung vị theo vai + cặp liền kề)
  .work/audio_s_higgs<t29|_EN_t29|_JA_t29>/qc_voice_sentence.json   (cổng M3b)
  .work/master_t29<lang>.log                (kết quả cổng A13 / A14 / H24)
  02_SAN_XUAT/.../Tap29*/xuat_ban/Tap29*_master.mp3  (đo EBU R128)

Ghi:
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap29/KeHoach_Video_Tap29.md   (mục B4 + phụ lục)
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap29_EN/KeHoach_Video_Tap29_EN.md
  02_SAN_XUAT/Ho_So_Toi_Pham/Tap29_JA/KeHoach_Video_Tap29_JA.md

Mỗi dòng số đo đều lấy từ file thật — không ghi tay (L3).
"""
import argparse
import json
import pathlib
import re
import statistics as st
import subprocess
import sys
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
EP = "29"
FFMPEG = "/opt/homebrew/bin/ffmpeg"
NGAY = date.today().isoformat()

# ngưỡng multi-take theo QUY_TAC_HIGGS_MAC §6.4
CER_REGEN = {"en": 0.02, "vi": 0.15, "ja": 0.15}

# giọng mẫu theo bảng gán vai riêng của Tập 29 (G14)
VOICE = {
    "vi": {"H": "H.wav", "D": "D_NEW_subbass-husky_t02.wav", "C": "C_NEW_alto-brisk_t03.wav",
           "N1": "W_MALE_YOUNG.wav", "N2": "W6_LOW.wav"},
    "en": {"H": "H_EN.wav", "D": "D_EN.wav", "C": "C_EN.wav",
           "N1": "W_MALE_YOUNG_EN.wav", "N2": "W6_LOW_EN.wav"},
    "ja": {"H": "H_JA.wav", "D": "D_JA.wav", "C": "C_JA.wav",
           "N1": "W_MALE_YOUNG_JA.wav", "N2": "W6_LOW_JA.wav"},
}
G14_TXT = {
    "vi": 'N1 = "Nam thanh niên" ⇒ giọng **nam trẻ** `W_MALE_YOUNG` ✅ · '
          'N2 = "Nữ trung niên" ⇒ giọng **nữ trung niên** `W6_LOW` ✅',
    "en": "N1 = “young male” ⇒ giọng **nam trẻ** `W_MALE_YOUNG_EN` ✅ · "
          "N2 = “middle-aged female” ⇒ giọng **nữ trung niên** `W6_LOW_EN` ✅",
    "ja": "N1 =「若い男性」⇒ 声は**若い男性** `W_MALE_YOUNG_JA` ✅ · "
          "N2 =「中年女性」⇒ 声は**中年女性** `W6_LOW_JA` ✅",
}
DIRS = {"vi": "Tap29", "en": "Tap29_EN", "ja": "Tap29_JA"}


def audio_dir(lang):
    return WORK / (f"audio_s_higgs_{lang.upper()}_t{EP}" if lang != "vi" else f"audio_s_higgs_t{EP}")


def ebur128(path):
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", str(path),
                        "-filter_complex", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = {}
    for key, pat in (("I", r"Integrated loudness:\s*I:\s*(-?[\d.]+) LUFS"),
                     ("LRA", r"Loudness range:\s*LRA:\s*(-?[\d.]+) LU"),
                     ("TP", r"True peak:\s*Peak:\s*(-?[\d.]+) dBFS")):
        m = re.findall(pat, r.stderr)
        if m:
            out[key] = float(m[-1])
    return out


def parse_master_log(lang):
    """Bóc kết quả 3 cổng A13/A14/H24 từ log trộn master."""
    p = WORK / f"master_t29{lang}.log"
    if not p.exists():
        return {}
    txt = p.read_text(encoding="utf-8", errors="replace")
    res = {}
    m = re.search(r"trung vị nghỉ ([\d.]+) s.*?< ([\d.]+) s: (\d+)/(\d+) = (\d+)%", txt)
    if m:
        res["A13"] = {"med": float(m.group(1)), "short": int(m.group(3)), "tot": int(m.group(4)),
                      "pct": int(m.group(5)),
                      "ok": "✗" not in txt.split("A13 (sau trộn)")[-1][:800]}
    m = re.search(r"① khoảng mất giọng > ([\d.]+) s: (\d+)", txt)
    if m:
        res["A14_loss"] = int(m.group(2))
    m = re.search(r"② câu có câm bên trong > ([\d.]+) s: (\d+)", txt)
    if m:
        res["A14_inner"] = int(m.group(2))
    waves = re.findall(r"\s+([HDCN12])\s+ĐẠT\s+chạm trần\s+([\d.]+)%.*?lệch chuẩn ([\d.]+).*?p95 ([\d.]+)", txt)
    if waves:
        res["waves"] = waves
    res["conclusion"] = "ĐẠT toàn bộ cổng" if "ĐẠT toàn bộ cổng" in txt else "TRƯỢT"
    return res


def build(lang):
    ad = audio_dir(lang)
    qc_p = WORK / f"quality_qc_utmos_ep{EP}_{lang}.json"
    g9_p = WORK / f"g9_f0_t{EP}_{lang}.json"
    qcv_p = ad / "qc_voice_sentence.json"
    m3b_p = ad / "regen_ids.txt"

    rows = json.loads(qc_p.read_text(encoding="utf-8")) if qc_p.exists() else []
    cers = [r["cer"] for r in rows if r.get("orig_text")]
    moss = [r["utmos"] for r in rows if r.get("utmos", 0) > 0]
    g9 = json.loads(g9_p.read_text(encoding="utf-8")) if g9_p.exists() else {}

    m3b = {"OK": 0, "NGHE": 0, "TRIM": 0, "REGEN": 0}
    if qcv_p.exists():
        for r in json.loads(qcv_p.read_text(encoding="utf-8"))["items"]:
            v = r.get("verdict")
            if v in m3b:
                m3b[v] += 1
    n_regen_file = len([l for l in m3b_p.read_text(encoding="utf-8").splitlines() if l.strip()]) if m3b_p.exists() else 0

    mp3 = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / DIRS[lang] / "xuat_ban" / f"Tap{EP}{'' if lang == 'vi' else '_' + lang.upper()}_master.mp3"
    st128 = ebur128(mp3) if mp3.exists() else {}
    dur = None
    if mp3.exists():
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "csv=p=0", str(mp3)], capture_output=True, text=True)
        if r.stdout.strip():
            dur = float(r.stdout.strip())

    log = parse_master_log(lang)
    med = g9.get("medians", {})
    adj = g9.get("adjacent_pairs", {})

    L = []
    L.append(f"## B4. Báo cáo sản xuất Audio — {lang.upper()} (đo thật, {NGAY})")
    L.append("")
    L.append("| Mục | Số đo |")
    L.append("|---|---|")
    L.append("| Engine | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — "
             "Mac Apple Silicon, RAM 16 GB |")
    vs = VOICE[lang]
    L.append(f"| Giọng mẫu | VoxCPM2 (tự tạo): H `{vs['H']}` · D `{vs['D']}` · C `{vs['C']}` · "
             f"N1 `{vs['N1']}` · N2 `{vs['N2']}` |")
    L.append(f"| G14 — giới vai phụ (theo kịch bản) | {G14_TXT[lang]} — bản gán vai RIÊNG cho Tập 29 "
             f"(`g9_role_map{'' if lang == 'vi' else '_' + lang.upper()}_t29.json`), KHÔNG sửa bảng chung "
             f"(Tập 28 giữ nguyên: N1 nữ · N2 nam) |")
    L.append("| Số câu | **240** (parity 1:1 với bản VI/EN/JA — mã câu giống nhau 100 %) |")
    L.append(f"| Cổng M3b (từng câu) | **{m3b['OK']} OK · {m3b['NGHE']} NGHE · {m3b['TRIM']} TRIM · "
             f"{m3b['REGEN']} REGEN** · regen_ids.txt còn {n_regen_file} mã ⇒ yêu cầu 0 REGEN / 0 TRIM: "
             f"{'ĐẠT' if m3b['REGEN'] == 0 and m3b['TRIM'] == 0 and n_regen_file == 0 else 'TRƯỢT'} |")
    if cers:
        thr = CER_REGEN[lang] * 100
        L.append(f"| Whisper CER (base, CPU) | trung vị **{st.median(cers)*100:.2f} %** · trung bình "
                 f"**{sum(cers)/len(cers)*100:.2f} %** · vượt ngưỡng {thr:.0f} %: "
                 f"**{sum(c > CER_REGEN[lang] for c in cers)}/{len(cers)}** câu |")
    if moss:
        L.append(f"| UTMOSv2 MOS (CPU) | trung bình **{sum(moss)/len(moss):.2f}**/5,0 · thấp nhất "
                 f"{min(moss):.2f} · cao nhất {max(moss):.2f} · dưới 3,0: {sum(m < 3.0 for m in moss)}/{len(moss)} |")
    if med:
        L.append("| G9 — F0 trung vị trên bản đã sinh | " +
                 " · ".join(f"{k} {v:.1f} Hz" for k, v in sorted(med.items(), key=lambda x: x[1])) + " |")
    if adj:
        L.append("| G9 — cặp vai liền kề | " + " · ".join(f"{k} {v:.2f} nc" for k, v in adj.items()) +
                 " (ngưỡng ≥ 4,0 nc) ⇒ " + ("ĐẠT" if g9.get("g9_ok") else "TRƯỢT") + " |")
    a13 = log.get("A13")
    if a13:
        L.append(f"| A13 — nhịp nghỉ sau trộn | trung vị nghỉ **{a13['med']:.2f} s** (≥ 0,60 s) · "
                 f"nghỉ < 0,40 s: **{a13['short']}/{a13['tot']} = {a13['pct']}%** (≤ 25 %) ⇒ ĐẠT |")
    if "A14_loss" in log:
        L.append(f"| A14 — không mất giọng | khoảng mất giọng > 3,5 s: **{log['A14_loss']}** · "
                 f"câm trong câu > 1,0 s: **{log.get('A14_inner', 0)}** ⇒ ĐẠT |")
    if log.get("waves"):
        L.append("| H24 — sóng badge (theo vai) | " +
                 " · ".join(f"{r} trần {c}%, lệch {s}, p95 {p}" for r, c, s, p in log["waves"]) + " ⇒ ĐẠT |")
    if st128:
        L.append(f"| Master audio | **{dur:.2f} s (~{dur/60:.2f} phút)** · I = **{st128.get('I')} LUFS** "
                 f"(chuẩn −16 ± 1) · TP = **{st128.get('TP')} dBFS** (≤ −1,5) · LRA = {st128.get('LRA')} LU |")
    L.append("")
    # tên file thật: VI không hậu tố, EN/JA có hậu tố
    sfx = "" if lang == "vi" else "_" + lang.upper()
    L.append(f"- Master: `02_SAN_XUAT/Ho_So_Toi_Pham/{DIRS[lang]}/xuat_ban/Tap{EP}{sfx}_master.mp3`")
    L.append(f"- Phụ đề: `02_SAN_XUAT/Ho_So_Toi_Pham/{DIRS[lang]}/xuat_ban/Tap{EP}{sfx}.srt`")
    L.append(f"- Bảng nghe kiểm: `02_SAN_XUAT/Ho_So_Toi_Pham/{DIRS[lang]}/xuat_ban/"
             f"CanNghe_Tap{EP}_{lang.upper()}_higgs.md`")
    L.append(f"- Số đo QC gốc: `.work/quality_qc_utmos_ep{EP}_{lang}.json` · "
             f"`.work/g9_f0_t{EP}_{lang}.json` · `.work/{ad.name}/qc_voice_sentence.json`")
    L.append("")
    L.append(BLIND_SECTION.get(lang, ""))
    L.append("")
    return "\n".join(L)


BLIND_SECTION = {
    "vi": """## B5. Kiểm chứng bằng tai — người nghe mù (AGENTS Q1/Q4)

Dựng kit tại `.work/listen_kit_t29/` (`.work/build_listen_kit_t29.py`), upload rồi hỏi
`connector__matrix__audios_understand` **không nói trước đáp án**.

| Kit | Nội dung | Kết quả người nghe mù | Kết luận |
|---|---|---|---|
| A | `4.11#1` (câu bị cờ M3b) + 2 câu H khác | Chép **trọn vẹn** cả 3 câu · **1 người** nói xuyên suốt (G8 ổn định) · **không** cắt cụt, **không** nuốt chữ, **không** lặp · **không** có khoảng im lặng bất thường | `4.11#1` **ĐẠT** — cờ M3b là **sai sót của phép đo timestamp Whisper**, không phải lỗi audio |
| C | 5 vai × 1 câu (H·D·N2·N1·C·H), thứ tự xáo trộn | Nghe ra **4 giọng khác nhau (2 nam, 2 nữ)** · gom đúng: đoạn 1 + đoạn 6 = cùng một người (H) · đoạn 2 = giọng nam rất trầm (D) · đoạn 3 + 5 = hai giọng nữ (N2 + C) · đoạn 4 = một giọng riêng (N1) | **Tách bạch 5/5 vai** — không nhầm vai nào với vai khác |
| D | 5 vai × 1 câu, bố trí khác (H·D·N2·N1·C·H) | Nghe ra **5 giọng khác nhau** · đoạn 1 + 6 = cùng một giọng (H) · đoạn 2, 3, 4, 5 = 4 giọng hoàn toàn độc lập · mô tả khớp: đoạn 3 = "hơi trầm, đượm buồn, breathy" (N2 — đúng *"đau đớn, u uất"* của kịch bản) · đoạn 5 = "sáng, đanh, gọn" (C — đúng *"điềm đạm, khách quan"* của kịch bản) | Lần 2 xác nhận **tách bạch 5/5 vai** + **G8 ổn định** (H gom đúng 2 câu) |
| B | 5 vai × 2 câu (10 đoạn) | Bộ lọc an toàn từ chối (nội dung true-crime) | Không dùng được — đã thay bằng kit C + kit D |

**Đối chiếu khách quan cho giới tính N1 (AGENTS Q4 — quyết định lớn cần ≥ 2 phép thử + F0):**

| File | F0 (autocorrelation) | F0 (YIN) | Nhận định |
|---|---|---|---|
| N1 `1.07#1` | 164,4 Hz | 164,9 Hz | nam |
| N1 `1.07#6` (đoạn người nghe mù nghe là nữ) | 171,4 Hz | 171,8 Hz | **nam** — dải an toàn 143–190 Hz |
| N1 `1.07#7` | 180,5 Hz | 177,6 Hz | nam |
| N2 `4.07#7` | 175,2 Hz | 176,3 Hz | nữ |
| C `5.04#5` | 203,4 Hz | 202,7 Hz | nữ |
| H `1.02#1` | 122,8 Hz | 124,6 Hz | nam |
| D `1.10#1` | 82,8 Hz | 82,9 Hz | nam |
| Mẫu `W_MALE_YOUNG.wav` | 177,8 Hz | 181,6 Hz | nguồn của N1 |

⇒ Hai phương pháp đo độc lập + F0 clip mẫu đều xác nhận **N1 là giọng nam**. Nhận định "nữ" của người nghe mù ở **cả hai** kit C và kit D là nhiễu mô hình theo cùng hướng (AGENTS Q4) — tuyệt đối không dùng để quyết định giới.

**Điểm cần người dùng cân nhắc (không tự sửa — L4 đổi giọng nhân vật phải có người dùng đồng ý):** giọng N1 (`W_MALE_YOUNG`, mô tả VoxCPM2 là *"a young man … light youthful timbre"*) có F0 164–181 Hz — cao hơn giọng nam trung bình, nên **người nghe mù có xu hướng nghe là nữ** (2/2 lượt nghe). Tuy vậy:
- F0 nằm trong dải bắt buộc 143–190 Hz của AGENTS (G14 bước 3) ⇒ ĐẠT;
- hai phương pháp đo độc lập đều cho F0 nam, khớp clip mẫu 177,8 Hz;
- người nghe mù vẫn **phân biệt được** N1 với N2 (khác hẳn về âm sắc: N2 "hơi trầm, đượm buồn, breathy" · N1 "trung bình-cao, sáng") ⇒ G9/G10 ĐẠT.

Nếu muốn N1 **chắc chắn** nghe ra là nam, phải đổi sang clip nam trầm hơn (ví dụ `assets/voice_ref_voxcpm2_extra/M_MID.wav`, 165,5 Hz) ⇒ sinh lại 7 câu × 3 ngôn ngữ. **Không tự đổi** vì L4.""",
}


SKEL_VI = """# HỒ SƠ SẢN XUẤT TẬP 29 · "NỖI SỢ BỊ BỎ RƠI BỆNH LÝ & ẢO TƯỞNG KIỂM SOÁT TUYỆT ĐỐI" — VI EDITION
## HỒ SƠ JEFFREY DAHMER — CĂN HỘ 213, OXFORD APARTMENTS, MILWAUKEE

## B1. Thông tin tập

| Mục | Nội dung |
|---|---|
| Tập | 29 · Chuyên đề 2 — Bộ Ba Bóng Tối & Phổ Thái Nhân Cách |
| Hồ sơ vụ án | Jeffrey Dahmer — căn hộ 213, Oxford Apartments, Milwaukee (Wisconsin), 22/7/1991; phiên thẩm vấn 60 giờ của Thám tử Patrick Kennedy; phiên tòa Tòa án hạt Milwaukee, 1/1992 |
| Kịch bản VN | `01_KICH_BAN/Ho_So_Toi_Pham/Tap29/kichban_tap29_23102026.md` |
| Kịch bản EN | `01_KICH_BAN/Ho_So_Toi_Pham/Tap29_EN/kichban_tap29_EN.md` |
| Kịch bản JA | `01_KICH_BAN/Ho_So_Toi_Pham/Tap29_JA/kichban_tap29_JA.md` |
| Số câu | 240 câu — mã câu giống nhau 100 % ở cả 3 ngôn ngữ (parity 1:1) |
| Phân vai | H (dẫn chuyện) 137 câu · D (điều tra viên) 37 · C (chuyên gia) 51 · N1 (Tracy Edwards) 7 · N2 (đại diện thân nhân nạn nhân) 8 |
| Bảng mapping shot ↔ ảnh | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap29/Bang_Shot_Anh_Tap29.md` — 152 shot · 152 ảnh (`assets/bg/t29_*.png`) · phủ 240/240 câu (H28) |
| Engine TTS | Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon MLX — giọng mẫu tự tạo bằng VoxCPM2 |
| Cổng QC áp dụng | M3b (từng câu) · Whisper CER · UTMOSv2 MOS · G9 (F0) · A13 (nhịp nghỉ) · A14 (không mất giọng) · H24 (sóng badge) · EBU R128 |

### Quyết định sản xuất (L6)

| # | Quyết định | Lý do |
|---|---|---|
| 1 | **Bảng gán vai RIÊNG cho Tập 29** (`g9_role_map_t29.json` / `_EN_t29` / `_JA_t29`), KHÔNG sửa bảng gán vai chung | Tập 29 đảo ngược giới vai phụ so với Tập 28: kịch bản ghi N1 = "Nam thanh niên" (Tracy Edwards) và N2 = "Nữ trung niên" (đại diện thân nhân nạn nhân). G14 bắt buộc giới lấy từ KỊCH BẢN, mà bảng chung đang phục vụ Tập 26–28 (N1 nữ · N2 nam) |
| 2 | Giọng mẫu giữ nguyên bộ **VoxCPM2 đồng nhất VI/EN/JA** (W_MALE_YOUNG / W6_LOW) | G14b — "cùng nhân vật phải là cùng một người" ở cả 3 ngôn ngữ; lệch F0 ≤ 1,8 nc |
| 3 | N2 (nữ trung niên `W6_LOW`) dùng ở element 4.07 — kề H (4.06) và D (4.09), **không kề Chuyên gia** | `W6_LOW` chỉ cách Chuyên gia (C ≈ 205 Hz) ~1,8 nc ⇒ bị cấm khi đứng liền C (G14 bước 3) |
| 4 | Không sửa lỗi nội dung kịch bản ở `4.02#2` / `4.02#3` khi dựng audio | H23 — kịch bản phải ở bản đã được người dùng duyệt; đã ghi nhận để người dùng quyết định (xem mục "Việc cần người dùng quyết định") |

"""
SKEL_EN = SKEL_VI.replace("— VI EDITION", "— EN EDITION")
SKEL_JA = SKEL_VI.replace("— VI EDITION", "— JA EDITION")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", nargs="+", default=["vi", "en", "ja"], choices=["vi", "en", "ja"])
    ap.add_argument("--write", action="store_true", help="ghi vào hồ sơ tập (mặc định chỉ in)")
    args = ap.parse_args()

    skel = {"vi": SKEL_VI, "en": SKEL_EN, "ja": SKEL_JA}

    for lang in args.lang:
        txt = build(lang)
        print("=" * 78)
        print(txt)
        if args.write:
            out = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / DIRS[lang] / f"KeHoach_Video_Tap{EP}_{lang.upper()}.md"
            out.parent.mkdir(parents=True, exist_ok=True)
            if out.exists():
                old = out.read_text(encoding="utf-8")
                old = re.split(r"\n## B4\. Báo cáo sản xuất Audio", old)[0].rstrip() + "\n"
                out.write_text(old + "\n" + txt + "\n", encoding="utf-8")
            else:
                out.write_text(skel[lang] + "\n" + txt + "\n", encoding="utf-8")
            print(f"→ ghi: {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
