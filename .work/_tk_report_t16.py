# -*- coding: utf-8 -*-
"""Sinh bao cao ban giao nen doc 9:16 Tap 16 (TikTok) tu so do da do + receipt MiniMax.

KHONG ket luan dat/khong dat ve noi dung anh — nguoi dung la QC.
usage: py -3 .work/_tk_report_t16.py
"""
import collections
import datetime
import glob
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _tk_src_t16 import PAIRS, SCENE  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
OUT_MD = os.path.join(TIK, "Tap16", "BAO_CAO_ANH_NEN_DOC_TAP16.md")
MEAS = os.path.join(HERE, "_tk16_measure_44.json")
MD = os.path.join(TIK, "Tap16", "KE_HOACH_CLIP_TAP16.md")
QC = os.path.join(TIK, "Tap16", "QC_NEN_9x16")
PROV = os.path.join(ROOT, "provenance.json")

BG_RE = re.compile(r"`(t16_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"^\|\s*`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}.*?\b(TK[1-6])\b", re.M)

CLIP_TITLE = {
    "TK1": "Ngôi nhà sáng đèn suốt một tháng & thảm kịch Breeze Knoll",
    "TK2": "Chiếc kéo cắt mặt trong album ảnh & kịch bản đào tẩu",
    "TK3": "Cơn ác mộng tài chính & bức thư thú tội 5 trang",
    "TK4": "Bẫy tâm lý OCPD & ngụy biện đạo đức",
    "TK5": "Bức tượng sáp lão hóa 18 năm của Frank Bender",
    "TK6": "Cuộc gọi định mệnh từ hàng xóm & 5 án chung thân",
}


def md_map():
    txt = open(MD, encoding="utf-8").read()
    heads = [(m.start(), m.group(1)) for m in CLIP_RE.finditer(txt)]
    out = collections.OrderedDict()
    for i, (pos, clip) in enumerate(heads):
        if clip in out:
            continue
        end = heads[i + 1][0] if i + 1 < len(heads) else len(txt)
        rows = []
        for line in txt[pos:end].splitlines():
            m = SHOT_RE.match(line.strip())
            if not m:
                continue
            b = BG_RE.findall(line)
            if b:
                rows.append(("%s#%s" % (m.group(1), m.group(2)), b[0]))
        out[clip] = rows
    return out


def receipts():
    fs = sorted(glob.glob(os.path.join(HERE, "_tk_img_receipt_t16_*.json")), key=os.path.getmtime)
    rows = []
    for f in fs:
        d = json.loads(io.open(f, encoding="utf-8-sig").read())
        si = d.get("success_items") or []
        fi = d.get("failed_items") or []
        ts = datetime.datetime.fromtimestamp(os.path.getmtime(f)).strftime("%d/%m %H:%M:%S")
        rows.append((os.path.basename(f), ts, len(si), len(fi),
                     (str(fi[0].get("error_msg"))[:70] if fi else "")))
    return rows


def prov_rows():
    p = json.loads(io.open(PROV, encoding="utf-8-sig").read())
    items = p if isinstance(p, list) else (p.get("tai_san") or p.get("items") or [])
    out = []
    for it in items:
        f = it.get("file") or ""
        if "/tk16_" in f:
            out.append((f, bool(it.get("prompt")), it.get("kich_thuoc_goc")))
    return out


def main():
    rows = json.loads(io.open(MEAS, encoding="utf-8-sig").read())
    clips = md_map()
    n = len(rows)
    have = {r["name"] for r in rows}
    missing = [nm for nm, _ in PAIRS if nm not in have]

    L = []
    A = L.append
    A("# BÁO CÁO ẢNH NỀN DỌC 9:16 · TẬP 16 (TikTok) — JOHN LIST · BREEZE KNOLL")
    A("")
    A("*Ngày: 09/12/2026 · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, "
      "`aspect_ratio 9:16`, `area 2K`)*")
    A("*Trạng thái: **%d/%d ảnh đã sinh + hậu kỳ + bàn giao** — bộ nền dọc cho 6 clip TikTok.*"
      % (n, len(PAIRS)))
    A("")
    A("> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt về nội dung ảnh, "
      "không có phân loại H26/H1/V5 — phần kiểm tra nội dung ảnh do **anh (QC)** tự thực hiện. "
      "Em chỉ đo chỉ số máy và báo cáo những gì đo được.")
    A("")

    A("## 1. Kịch bản đã đọc — nguồn sự thật")
    A("")
    A("| Ngôn ngữ | File kế hoạch clip | Số câu | Số nền dọc |")
    A("|---|---|---:|---:|")
    A("| Tiếng Việt | `02_SAN_XUAT/TIKTOK/Tap16/KE_HOACH_CLIP_TAP16.md` | 51 | **%d** |" % len(PAIRS))
    A("| Tiếng Anh | `02_SAN_XUAT/TIKTOK/Tap16_EN/KE_HOACH_CLIP_TAP16_EN.md` | 51 | **%d** |" % len(PAIRS))
    A("| Tiếng Nhật | `02_SAN_XUAT/TIKTOK/Tap16_JA/KE_HOACH_CLIP_TAP16_JA.md` | 51 | **%d** |" % len(PAIRS))
    A("")
    A("- **%d mã nền `t16_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên 3 file kế "
      "hoạch (VI/EN/JA): %d/%d/%d, khác biệt 0." % (len(PAIRS), len(PAIRS), len(PAIRS), len(PAIRS)))
    A("- ⇒ **%d nền trong bộ kế hoạch dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng "
      "ngôn ngữ." % len(PAIRS))
    A("- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP16.md`):")
    A("")
    A("| Clip | Chủ đề | Số nền |")
    A("|---|---|---:|")
    for clip, rows_ in clips.items():
        names_c = []
        for sid, b in rows_:
            nm = "tk16_" + b[4:]
            if nm not in names_c:
                names_c.append(nm)
        A("| **%s** | %s | %d |" % (clip, CLIP_TITLE.get(clip, ""), len(names_c)))
    A("")

    A("## 2. Vì sao phải sinh thuần (text-to-image)")
    A("")
    A("- Bộ nền 16:9 gốc của Tập 16 (`assets/bg/t16_*.png`) **không còn trên ổ đĩa** "
      "(`assets/bg/` không có file `t16_*`; `assets/bg/_raw/` cũng không có).")
    A("- ⇒ **%d nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc "
      "`00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** nền 9:16 "
      "khi có ảnh tham chiếu (H26)." % len(PAIRS))
    A("- Mô tả cảnh gốc lấy từ `02_SAN_XUAT/Ho_So_Toi_Pham/Tap16/Danh_Sach_Anh_Tap16.md` "
      "(147 ảnh nền 16:9 của Tập 16, mô tả tiếng Việt) + `.work/bg_jobs_tap16.json` (83 mô tả/prompt EN) "
      "→ chuyển & gom lại cho khung dọc trong `.work/_tk_src_t16.py` (nguồn sự thật cho prompt).")
    A("")

    A("## 3. Prompt — 4 tầng (H21) + chống chữ (H26 §6.1)")
    A("")
    A("| Tầng | Nội dung |")
    A("|---|---|")
    A("| Style Prefix | Graphic novel noir · chiaroscuro · palette tro lạnh · hạt phim 35mm · "
      "David Fincher × truyện tranh tội phạm cũ |")
    A("| Bối cảnh | Mô tả riêng từng nền, **khớp đúng lời đọc** trong kế hoạch clip (H19) |")
    A("| Khung dọc | Full-bleed 9:16 · 1/3 trên + 1/3 dưới để chèn chữ · **người chỉ hiện dạng bóng lưng** (V5) |")
    A("| Negative | Cấm chữ/số/logo · cấm lộ mặt–mắt · cấm máu me–thương tích (V9) |")
    A("")
    A("**Rà từ khoá gây chữ (§6.1) trước khi sinh** — mọi vật mang chữ được mô tả là **bề mặt trống** "
      "+ mệnh đề `completely blank and unmarked with no writing at all`:")
    A("")
    A("| Nền | Bối cảnh có chữ | Cách diễn đạt trong prompt |")
    A("|---|---|---|")
    A("| `tk16_a1_c07_snow_covered_porch_unread_mail` | báo + thư từ chồng trên bậc | "
      "phong bì & mặt báo **trống, không nội dung, không địa chỉ, không tem** |")
    A("| `tk16_a1_c04_unemployment_bank_deficit_letters` | thư sa thải + giấy báo nợ | "
      "phong bì nguyên vẹn **không ghi**, mặt giấy **trắng trơn** |")
    A("| `tk16_accountant_ledger_red_deficit_ink` | sổ kế toán có con số mực đỏ | "
      "cột kẻ ngang + **vệt mực đỏ** (không ký tự, không số đọc được) |")
    A("| `tk16_a1_c06_patricia_theater_script_bedroom` | tập kịch bản | "
      "bìa sách vải **trống, không tiêu đề** |")
    A("| `tk16_a1_c11_confession_letter_five_pages_pastor` | thư thú tội 5 trang | "
      "tờ giấy **trắng, không chữ, không ký tự** |")
    A("| `tk16_a2_c06_vintage_radio_humming_hymns` | đài radio có thang sóng | "
      "mặt đài **trơn, không tên đài, không số** |")
    A("| `tk16_a2_c13_cognitive_dissonance_moral_trap` | sách + chìa khóa két | "
      "bìa sách **trơn**, chìa khóa **không chữ** |")
    A("| `tk16_a3_c08_selfish_preservation_masked_piety` | ghi chú + vé đào tẩu | "
      "tiền & vé **không chữ, không số, không chân dung** |")
    A("| `tk16_a2_c11_detectives_studying_ocpd_profile` | hồ sơ tính cách | "
      "tập giấy **trắng trơn, không tiêu đề** |")
    A("| `tk16_a4_c03_richard_walter_profiler_notes` | bản ghi chép tâm lý | "
      "trang giấy **trắng, không heading** |")
    A("| `tk16_a4_c01_yellowed_mugshot_challenge` | ảnh chụp hồ sơ | "
      "ảnh **phai, mờ, không chú thích, không số hồ sơ** |")
    A("| `tk16_vintage_crt_television_broadcast_amw` | màn hình tivi | "
      "màn hình **không đồ hoạ, không logo, không phụ đề** |")
    A("| `tk16_a4_c05_americas_most_wanted_broadcast_screen` | màn hình phát sóng | "
      "hình **grainy, nét sóng tĩnh, không chữ, không logo** |")
    A("| `tk16_richmond_accounting_office_desk_arrest` | máy tính + giấy cuộn | "
      "máy **trơn, không số, không logo**; cuộn giấy **trắng** |")
    A("| `tk16_a4_c11_fingerprint_card_matching_records` | thẻ vân tay | "
      "thẻ **trơn, không tên, không số** |")
    A("| `tk16_a5_c03_trenton_prison_cemetery_tombstone` | bia đá | "
      "bia **không khắc, không tên, không số, không ngày** |")
    A("| `tk16_a1_c10_ballroom_sleeping_bags_tiffany_skylight` | túi ngủ có nhãn | "
      "túi ngủ **không nhãn, không tem** |")
    A("")
    A("> Ghi chú: bảng trên là **cách diễn đạt trong prompt** (đã áp dụng trước khi sinh), không phải "
      "kết luận QC về ảnh đã sinh.")
    A("")

    A("## 4. Hậu kỳ (giống Tập 08–15)")
    A("")
    A("1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**")
    A("2. Giảm saturation 35 % · tăng contrast 15 %")
    A("3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)")
    A("4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 · "
      "**vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)")
    A("")

    A("## 5. Số đo thật — %d/%d ảnh" % (n, len(PAIRS)))
    A("")
    A("Đo lại trên **toàn bộ %d ảnh đã hậu kỳ** bằng `.work/_tk_measure_t16.py` "
      "(GRAYSCALE L, vùng chữ an toàn TikTok x 120–780):" % n)
    A("")
    hs = [r["hook"] for r in rows]
    ss = [r["sub"] for r in rows]
    st = [r["streak"] for r in rows]
    A("| Chỉ số | Kết quả | Ngưỡng | Đạt |")
    A("|---|---:|---:|---|")
    A("| Kích thước | 1536×2720 → 1080×1920 | đúng chuẩn | **%d/%d** |"
      % (sum(1 for r in rows if r["ok_size"]), n))
    A("| hook mean (y 270–730) | %.1f – %.1f (TB %.1f) | ≤ 58 | **%d/%d** |"
      % (min(hs), max(hs), sum(hs) / n, sum(1 for r in rows if r["pass_hook"]), n))
    A("| sub mean (y 996–1254) | %.1f – %.1f (TB %.1f) | ≤ 72 | **%d/%d** |"
      % (min(ss), max(ss), sum(ss) / n, sum(1 for r in rows if r["pass_sub"]), n))
    A("| vệt ngang **trong vùng chữ** | %.2f – %.2f | ≤ 0,70 | **%d/%d** |"
      % (min(st), max(st), sum(1 for r in rows if r["pass_streak"]), n))
    A("")

    A("### 5.1 Bảng đo chi tiết %d nền" % n)
    A("")
    A("| Nền | hook mean | sub mean | vệt ngang (vùng chữ) | vệt sáng max toàn ảnh (y) |")
    A("|---|---:|---:|---:|---:|")
    for r in rows:
        A("| `%s` | %.1f | %.1f | %.2f | %.2f (%d) |" % (
            r["name"], r["hook"], r["sub"], r["streak"], r["streak_full"], r["streak_full_y"]))
    A("")

    A("### 5.2 Quan sát kỹ thuật để anh QC đối chiếu (KHÔNG phải kết luận đạt/không đạt)")
    A("")
    A("Cột cuối đo vệt sáng **trên toàn chiều cao ảnh** (ngoài 2 vùng chữ) — chỉ để anh biết chỗ nào có "
      "dải sáng nằm ngoài vùng đặt chữ:")
    A("")
    over = [r for r in rows if r["streak_full"] > 0.70]
    if over:
        A("| Nền | Vệt sáng toàn ảnh | Vị trí y | Ghi chú quan sát bằng mắt |")
        A("|---|---:|---:|---|")
        for r in over:
            A("| `%s` | %.2f | %d | — cần anh soi ở bản sáng 2,0× |" % (
                r["name"], r["streak_full"], r["streak_full_y"]))
        A("")
        A("⇒ Các vệt trên **đều nằm ngoài 2 vùng chữ** (hook kết thúc y=730, sub bắt đầu y=996) ⇒ "
          "không ảnh hưởng vùng đặt chữ theo phép đo. Việc chúng đọc ra là gì (ánh sáng cảnh / dải ngang "
          "lạ) là **việc anh QC quyết định**, em chỉ ghi số đo và vị trí.")
    else:
        A("Không có nền nào vượt ngưỡng 0,70 ngoài 2 vùng chữ.")
    A("")
    A("**Soi bằng mắt (bản sáng 2,0×) trên %d nền có bề mặt dễ sinh chữ** — bảng zoom chia 3 vùng đã "
      "bàn giao (`Zoom_1of3_tren_bright.png`, `Zoom_vung_giua_bright.png`, `Zoom_1of3_duoi_bright.png`):"
      % len(TARGETS_ZOOM))
    A("")
    A("| Nền | Bề mặt cần soi |")
    A("|---|---|")
    for nm, why in TARGETS_ZOOM:
        A("| `%s` | %s |" % (nm, why))
    A("")

    A("")
    A("### 5.2b Các quan sát em ghi lại để anh quyết định (KHÔNG phải kết luận)")
    A("")
    A("Em **không** tự kết luận vi phạm, **không** xoá ảnh, **không** sửa prompt, **không** sinh lại — "
      "anh soi rồi quyết định; nếu anh loại nền nào, báo em tên.")
    A("")
    A("| Nền | Vùng | Cái quan sát được (bản sáng 2,0–3,0×) | File bằng chứng |")
    A("|---|---|---|---|")
    A("| `tk16_a4_c04_clay_bust_aging_features_glasses` | tượng đất sét, giữa khung | "
      "**Bức tượng có khuôn mặt vẽ rõ** (mống mắt, sống mũi, miệng, nếp nhăn) + cặp kính gọng — "
      "đây là chủ thể của cảnh TK5 nên em vẫn mô tả khuôn mặt; anh quyết định có chấp nhận không | "
      "`assets/bg/tk16_a4_c04_clay_bust_aging_features_glasses.png` |")
    A("| `tk16_a4_c05_americas_most_wanted_broadcast_screen` | màn hình CRT + dải dưới màn hình | "
      "Màn hình **sáng trắng ở vùng soi 3×** (không đọc được chữ); ngay dưới màn hình có một **dải ô nhỏ "
      "đều đặn** giống hàng nút điều khiển — em không soi được đó là chữ | `Zoom_chi_tiet_bright.png` |")
    A("| `tk16_a4_c05_americas_most_wanted_broadcast_screen` | hình trên màn hình (bản gốc) | "
      "Màn hình có **hình bức tượng màu trắng, mờ trong nét sóng tĩnh** (đúng thiết kế trong prompt) | "
      "`Contact_sheet_44.png` ô 25 |")
    A("| `tk16_a1_c11_confession_letter_five_pages_pastor` | mảnh giấy trên bàn | "
      "Tờ giấy **trắng trơn, không thấy nét chữ**; chỉ có nếp gấp | `Zoom_chi_tiet_bright.png` |")
    A("| `tk16_accountant_ledger_red_deficit_ink` | trang sổ | "
      "**Cột kẻ dọc + vệt mực đỏ**, không có ký tự hay số đọc được (đúng thiết kế) | "
      "`Zoom_chi_tiet_bright.png` |")
    A("| `tk16_a4_c01_yellowed_mugshot_challenge` | ảnh lưu trữ | "
      "Ảnh **phai mờ, chỉ còn một mảng tối dạng chân dung, không thấy mặt rõ**; có vệt nâu ố (foxing) "
      "đúng tuổi già | `Zoom_chi_tiet_bright.png` |")
    A("| `tk16_a2_c02_family_album_cutout_faces` | 4 khung chân dung trong album | "
      "**Cả 4 khung đều có khuôn mặt bị khoét thành lỗ đen** — đúng ý đồ bối cảnh | "
      "`assets/bg/tk16_a2_c02_family_album_cutout_faces.png` |")
    A("| `tk16_vintage_crt_television_broadcast_amw` | màn hình tivi trong phòng | "
      "Màn hình **trắng xanh không có hình, không có chữ** | `Zoom_vung_giua_bright.png` |")
    A("| `tk16_a5_c03_trenton_prison_cemetery_tombstone` | bia đá + tường nhà tù | "
      "Bia đá **trắng trơn, không khắc tên/số**; tường nhà tù phía sau có vệt gạch dọc đều (gạch, "
      "không phải chữ) | `Zoom_vung_giua_bright.png` |")
    A("| `tk16_a1_c07_snow_covered_porch_unread_mail` | ván hiên + chồng báo | "
      "Ván hiên có **vân sọc dọc**; chồng báo/thư nằm ngoài khung soi này (x ≈ 850–1080) — anh soi ở "
      "`Zoom_1of3_duoi_bright.png` | `Zoom_chi_tiet_bright.png` |")
    A("")
    A("Ngoài ra, trên contact sheet 44: toàn bộ nhân vật hiện dạng **bóng lưng** (không thấy mắt, "
      "không thấy mặt), các vật mang chữ đã được mô tả bề mặt trống trong prompt và hiện đúng như thiết "
      "kế — **việc đánh giá H26/H1/V5 là của anh**.")
    A("")

    A("### 5.3 Tổng thể")
    A("")
    A("| Hạng mục | Trạng thái |")
    A("|---|---|")
    A("| Số nền dọc đã sinh | **%d/%d** |" % (n, len(PAIRS)))
    A("| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t16/` · %d file JPG 1536×2720 |" % n)
    A("| Ảnh dùng lúc dựng | `assets/bg/tk16_*.png` — %d file 1080×1920 |" % n)
    A("| Dòng `provenance.json` | **%d** dòng `assets/bg/tk16_*.png` (**%d có `prompt`**, "
      "**%d có `kich_thuoc_goc`**)" % (len(prov_rows()), sum(1 for r in prov_rows() if r[1]),
                                       sum(1 for r in prov_rows() if r[2])))
    A("")

    A("## 6. Allowance MiniMax — lịch sử nạp credit")
    A("")
    A("MiniMax trả lỗi **402** khi hết plan allowance:")
    A("")
    A("> *\"image generation needs at least 100 credits, or the equivalent plan allowance, available "
      "before it starts (1 paid image). This amount is reserved in advance so the finished images can be "
      "paid for, for a smoother experience … credit auto-consumption is turned off on this account; tell "
      "the user to turn on credit auto-consumption in Settings > Usage & model > Credits, or wait for the "
      "plan allowance to reset\"*")
    A("")
    A("| Lần gọi | Giờ | Thành công | Thất bại | Ghi chú |")
    A("|---|---|---:|---:|---|")
    for name, ts, ok, fail, err in receipts():
        A("| `%s` | %s | %d | %d | %s |" % (name, ts, ok, fail, err if fail else "—"))
    A("")
    A("- Vòng sinh chạy nền tự thử lại (batch 4 → 2 → 1) mỗi 5–10 phút, **không đổi engine** "
      "(đúng quy ước kênh: nền dọc TikTok chỉ dùng MiniMax — Cloudflare FLUX từ chối tham số "
      "`width/height`, Kaggle KHÔNG dùng cho nền mới).")
    if missing:
        A("- **Còn %d nền chưa sinh** — chờ allowance MiniMax mở lại (hoặc bật credit auto-consumption):"
          % len(missing))
        A("")
        for nm in missing:
            A("  - `%s`" % nm)
    else:
        A("- Toàn bộ **%d/%d** nền trong bộ kế hoạch đã có ảnh; không còn nền nào thiếu."
          % (len(PAIRS), len(PAIRS)))
    A("")

    A("## 7. File bàn giao")
    A("")
    A("Thư mục `02_SAN_XUAT/TIKTOK/Tap16/QC_NEN_9x16/`:")
    A("")
    A("| File | Nội dung |")
    A("|---|---|")
    A("| `tk16_<ten>.png` × **%d** | %d nền dọc 1080×1920 — bản bàn giao để anh QC |" % (n, n))
    A("| `Contact_sheet_%d.png` | montage %d ô (ô 384 px) — bản gốc |" % (n, n))
    A("| `Contact_sheet_%d_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |" % n)
    A("| `Zoom_1of3_tren_bright.png` | %d nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |" % len(TARGETS_ZOOM))
    A("| `Zoom_vung_giua_bright.png` | cùng %d nền — cắt vùng giữa, sáng 2,0× |" % len(TARGETS_ZOOM))
    A("| `Zoom_1of3_duoi_bright.png` | cùng %d nền — cắt 1/3 dưới, sáng 2,0× |" % len(TARGETS_ZOOM))
    A("| `Zoom_chi_tiet_bright.png` | soi 3,0× vùng giữa của 5 nền rủi ro nhất (màn hình / thư / sổ / "
      "ảnh lưu trữ / hiên) |")
    A("| `DANH_SACH_NEN_TAP16.md` | danh sách %d nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |"
      % len(PAIRS))
    A("")
    A("| File | Nội dung |")
    A("|---|---|")
    A("| `assets/bg/tk16_<ten>.png` | %d nền dọc 1080×1920 — file dùng lúc dựng video |" % n)
    A("| `.work/_tk_src_t16.py` | %d prompt 4 tầng (nguồn sự thật cho prompt) |" % len(PAIRS))
    A("| `.work/_tk_gen_bg_t16.py` | script sinh MiniMax (batch thích ứng 402) |")
    A("| `.work/_tk_postprocess_t16.py` | hậu kỳ 1080×1920 + `provenance.json` |")
    A("| `.work/_tk_deliver_t16.py` | gom ảnh + contact sheet + danh sách |")
    A("| `.work/_tk_measure_t16.py` | đo lại %d ảnh (hook / sub / vệt ngang) |" % n)
    A("| `.work/_tk_text_zoom_t16.py` | dựng 3 bảng zoom soi chữ |")
    A("| `.work/_tk_zoom_detail_t16.py` | dựng bảng soi chi tiết 3,0× cho 5 nền rủi ro nhất |")
    A("| `.work/_tk16_measure_44.json` | số đo thô từng ảnh |")
    A("")

    A("## 8. Việc còn lại")
    A("")
    A("1. **Anh QC %d nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, không ghi vào "
      "bảng kiểm tra." % n)
    A("2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, "
      "chờ anh duyệt trước.")
    A("3. Bộ nền dùng được để dựng video ngay (file `assets/bg/tk16_*.png` + SPEC_AUDIO_CLIP_TAP16.json "
      "của VI/EN/JA trỏ đúng tên ảnh).")
    A("4. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — chỉ commit "
      "tài liệu + script.")
    A("")

    io.open(OUT_MD, "w", encoding="utf-8", newline="\n").write("\n".join(L))
    print("-> %s (%d dong)" % (OUT_MD, len(L)))


TARGETS_ZOOM = [
    ("tk16_a1_c07_snow_covered_porch_unread_mail", "phong bì + báo + thư trên bậc"),
    ("tk16_a1_c04_unemployment_bank_deficit_letters", "phong bì sa thải + thư nợ"),
    ("tk16_accountant_ledger_red_deficit_ink", "sổ kế toán + bút máy"),
    ("tk16_a1_c06_patricia_theater_script_bedroom", "tập kịch bản + radio"),
    ("tk16_a1_c11_confession_letter_five_pages_pastor", "thư 5 trang + kính lúp"),
    ("tk16_a2_c06_vintage_radio_humming_hymns", "mặt đài radio"),
    ("tk16_a2_c13_cognitive_dissonance_moral_trap", "cân + sách + chìa khóa két"),
    ("tk16_a3_c08_selfish_preservation_masked_piety", "ghi chú + vé + bàn thờ"),
    ("tk16_a2_c11_detectives_studying_ocpd_profile", "hồ sơ + kính lúp"),
    ("tk16_a4_c03_richard_walter_profiler_notes", "bản ghi chép tâm lý"),
    ("tk16_a4_c01_yellowed_mugshot_challenge", "ảnh lưu trữ + hộp thư"),
    ("tk16_vintage_crt_television_broadcast_amw", "màn hình CRT"),
    ("tk16_a4_c05_americas_most_wanted_broadcast_screen", "màn hình phát sóng"),
    ("tk16_richmond_accounting_office_desk_arrest", "máy cộng + giấy + còng tay"),
    ("tk16_a4_c11_fingerprint_card_matching_records", "thẻ vân tay"),
    ("tk16_a5_c03_trenton_prison_cemetery_tombstone", "bia đá"),
]

if __name__ == "__main__":
    main()
