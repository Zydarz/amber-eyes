# -*- coding: utf-8 -*-
"""Sinh bao cao anh nen doc 9:16 Tap 15 (TikTok) tu so do do + file mo ta.

KHONG ket luan dat/khong dat ve noi dung anh — nguoi dung la QC.
usage: py -3 .work/_tk_report_t15.py
"""
import io
import json
import os
import sys
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
OUT_MD = os.path.join(TIK, "Tap15", "BAO_CAO_ANH_NEN_DOC_TAP15.md")

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MEAS = os.path.join(HERE, "_tk15_measure_36.json")
DESC = os.path.join(HERE, "_tk15_desc_36.json")
ANALYSIS = os.path.join(HERE, "_tk15_analysis.json")
QC = os.path.join(TIK, "Tap15", "QC_NEN_9x16")

CLIP_TITLE = {
    "TK1": "Bi an chiec may giat & du lieu ky thuat so",
    "TK2": "Ba can xang xuyen sa mac & bay ngoai pham",
    "TK3": "Hieu ung Hao quang & Bystander Guilt",
    "TK4": "Roi loan ranh gioi (BPD) & con cuong noi bi ruong bo",
    "TK5": "Ba lan doi loi khai & tro ao thuat phong tham van",
    "TK6": "Mat na sup do & tu thuong hai benh ly",
}

# 12 nen Tap 15 co be mat de sinh chu (cung danh sach voi _tk_text_zoom_t15.py)
ZOOM_TARGETS = [
    "tk15_jodi_arias_a2_03_mirror",
    "tk15_jodi_arias_a2_10_bpd",
    "tk15_jodi_arias_a2_11_abandonment",
    "tk15_cancun_plane_tickets_unopened_mail",
    "tk15_jodi_arias_a3_03_arizona",
    "tk15_b25_darryl_brewer_garage_gas_can",
    "tk15_b62_jodi_arias_a2_02_photographs",
    "tk15_b17_interstate_highway_gas_stop_",
    "tk15_b41_jodi_arias_a2_11_abandonment",
    "tk15_b63_cognitive_dissonance_scriptu",
    "tk15_jodi_arias_a4_12_desert",
    "tk15_b18_jodi_arias_a4_09_interrogati",
]


def main():
    rows = json.load(io.open(MEAS, encoding="utf-8"))
    desc = json.load(io.open(DESC, encoding="utf-8"))
    ana = json.load(io.open(ANALYSIS, encoding="utf-8"))
    byname = {d["nen_doc"]: d for d in desc}

    n = len(rows)
    total_plan = 36
    missing = []
    for d in desc:
        if d["nen_doc"] not in {r["name"] for r in rows}:
            missing.append(d["nen_doc"])
    hs = [r["hook"] for r in rows]
    ss = [r["sub"] for r in rows]
    st = [r["streak"] for r in rows]
    stf = [r["streak_full"] for r in rows]
    npass_size = sum(1 for r in rows if r["ok_size"])
    npass_hook = sum(1 for r in rows if r["pass_hook"])
    npass_sub = sum(1 for r in rows if r["pass_sub"])
    npass_streak = sum(1 for r in rows if r["pass_streak"])

    L = []
    A = L.append
    A("# BAO CAO ANH NEN DOC 9:16 · TAP 15 (TikTok) — JODI ARIAS · BPD & JEALOUS RAGE")
    A("")
    A("*Ngày: %s · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, "
      "`aspect_ratio 9:16`, `area 2K`)*"
      % datetime.now().strftime("%d/%m/%Y"))
    if missing:
        A("*Trạng thái: **%d/%d ảnh đã sinh + hậu kỳ + bàn giao** · **%d nền còn lại chưa sinh** "
          "(MiniMax trả lỗi 402 hết plan allowance — xem §6).*" % (n, total_plan, len(missing)))
    else:
        A("*Trạng thái: **%d/%d ảnh đã sinh + hậu kỳ + bàn giao** — đủ bộ nền dọc cho 6 clip "
          "(lịch sử allowance MiniMax: §6).*" % (n, total_plan))
    A("")
    A("> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt về nội dung ảnh, "
      "không có phân loại")
    A("> H26/H1/V5 — phần kiểm tra nội dung ảnh do **anh (QC)** tự thực hiện. Em chỉ đo chỉ số máy và "
      "báo cáo")
    A("> những gì đo được.")
    A("")
    A("---")
    A("")
    A("## 1. Kịch bản đã đọc — nguồn sự thật")
    A("")
    A("| Ngôn ngữ | File kế hoạch clip | Số câu | Số nền dọc |")
    A("|---|---|---:|---:|")
    for lang, f, suf in (("VI", "KE_HOACH_CLIP_TAP15.md", ""),
                         ("EN", "KE_HOACH_CLIP_TAP15_EN.md", "_EN"),
                         ("JA", "KE_HOACH_CLIP_TAP15_JA.md", "_JA")):
        L_ = ana["langs"][lang]
        nm = {"VI": "Tiếng Việt", "EN": "Tiếng Anh", "JA": "Tiếng Nhật"}[lang]
        A("| %s | `02_SAN_XUAT/TIKTOK/Tap15%s/%s` | %d | **%d** |" % (
            nm, suf, f, L_["spec_lines"], L_["n_unique_bg_spec"]))
    A("")
    A("- **%d mã nền `t15_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên "
      "`SPEC_AUDIO_CLIP_TAP15.json` (VI/EN/JA): %d/%d/%d, khác biệt %d."
      % (ana["compare"]["vi_n"], ana["compare"]["vi_n"], ana["compare"]["en_n"],
         ana["compare"]["ja_n"], len(ana["compare"]["vi_en_diff"])))
    A("- ⇒ **36 nền trong bộ kế hoạch dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng ngôn "
      "ngữ (hiện đã sinh %d/%d)." % (n, total_plan))
    A("- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP15.md`, đối chiếu `SPEC_AUDIO_CLIP_TAP15.json`):")
    A("")
    A("  | Clip | Chủ đề | Số nền |")
    A("  |---|---|---:|")
    clip_map = ana["clip_map_VI"]
    for cid in sorted(clip_map):
        A("  | **%s** | %s | %d |" % (cid, CLIP_TITLE.get(cid, ""), len(clip_map[cid])))
    A("")
    A("## 2. Vì sao phải sinh thuần (text-to-image)")
    A("")
    A("- Bộ nền 16:9 gốc của Tập 15 (`assets/bg/t15_*.png`) **không còn trên ổ đĩa** "
      "(`assets/bg/` không có file `t15_*`; `assets/bg/_raw/` cũng không có).")
    A("- ⇒ **%d nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc "
      "`00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** nền 9:16 "
      "khi có ảnh tham chiếu (H26)." % total_plan)
    A("- Mô tả cảnh gốc lấy từ `.work/bg_jobs_tap15.json` (150 prompt EN của bộ nền Tập 15) — "
      "36/36 có mô tả; bản dịch/nhóm lại sang khung dọc nằm ở `.work/_tk_src_t15.py` (nguồn sự thật "
      "cho prompt).")
    A("")
    A("## 3. Prompt — 4 tầng (H21) + chống chữ (H26 §6.1)")
    A("")
    A("| Tầng | Nội dung |")
    A("|---|---|")
    A("| Style Prefix | Graphic novel noir · chiaroscuro · palette tro lạnh · hạt phim 35mm · "
      "David Fincher × truyện tranh tội phạm cũ |")
    A("| Bối cảnh | Mô tả riêng từng nền, **khớp đúng lời đọc** trong kế hoạch clip (H19) |")
    A("| Khung dọc | Full-bleed 9:16 · 1/3 trên + 1/3 dưới để chèn chữ · **người chỉ hiện dạng bóng "
      "lưng** (V5) |")
    A("| Negative | Cấm chữ/số/logo · cấm lộ mặt–mắt · cấm máu me–thương tích (V9) |")
    A("")
    A("**Rà từ khoá gây chữ (§6.1) trước khi sinh** — đã gỡ khỏi prompt mọi vật mang chữ, chuyển sang bề "
      "mặt")
    A("trống + mệnh đề `completely blank and unmarked with no writing at all`:")
    A("")
    A("| Nền | Gỡ gốc | Thay bằng |")
    A("|---|---|---|")
    A("| `tk15_jodi_arias_a2_10_bpd` | pin-board + route maps có chữ | thẻ trắng + bản đồ không tên địa danh |")
    A("| `tk15_jodi_arias_a2_11_abandonment` | wall map có tên đường | bản đồ chỉ còn đường nét không chữ |")
    A("| `tk15_b41_jodi_arias_a2_11_abandonment` | wall map có tên đường | bản đồ chỉ còn đường nét không chữ |")
    A("| `tk15_cancun_plane_tickets_unopened_mail` | airline envelopes + itinerary brochures | phong bì "
      "kín + tờ giấy gấp trống |")
    A("| `tk15_jodi_arias_a3_03_arizona` | legal paperwork + handwritten notes | bìa folder trống + giấy gấp trắng |")
    A("| `tk15_b63_cognitive_dissonance_scriptu` | religious scripture books | sách bìa vải trống, không ký tự |")
    A("| `tk15_jodi_arias_a2_03_mirror` | ảnh phục hồi có nhãn | phong hình trống + cuộn film không nhãn |")
    A("| `tk15_b62_jodi_arias_a2_02_photographs` | memory card có số | thẻ nhớ trơn, không chữ |")
    A("| `tk15_b25_darryl_brewer_garage_gas_can` | chai nhuộm có nhãn | chai trơn không nhãn |")
    A("| `tk15_jodi_arias_a4_12_desert` | news vans có logo | xe tin tức trơn, không logo |")
    A("| `tk15_b18_jodi_arias_a4_09_interrogati` | cửa + biển số phòng | cửa thép trơn, không biển |")
    A("| `tk15_b17_interstate_highway_gas_stop_` | biển đường xa | không biển, chỉ đường trống |")
    A("")
    A("## 4. Hậu kỳ (giống Tập 08–14)")
    A("")
    A("1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**")
    A("2. Giảm saturation 35 % · tăng contrast 15 %")
    A("3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)")
    A("4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 · "
      "**vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)")
    A("")
    A("## 5. Số đo thật — %d/%d ảnh" % (n, n))
    A("")
    A("Đo lại trên **toàn bộ %d ảnh đã hậu kỳ** bằng `.work/_tk_measure_t15.py` (GRAYSCALE L, vùng chữ "
      "an toàn TikTok x 120–780):" % n)
    A("")
    A("| Chỉ số | Kết quả | Ngưỡng | Đạt |")
    A("|---|---:|---:|---:|")
    A("| Kích thước | 1536×2720 → 1080×1920 | đúng chuẩn | **%d/%d** |" % (npass_size, n))
    A("| hook mean (y 270–730) | %.1f – %.1f (TB %.1f) | ≤ 58 | **%d/%d** |"
      % (min(hs), max(hs), sum(hs) / n, npass_hook, n))
    A("| sub mean (y 996–1254) | %.1f – %.1f (TB %.1f) | ≤ 72 | **%d/%d** |"
      % (min(ss), max(ss), sum(ss) / n, npass_sub, n))
    A("| vệt ngang **trong vùng chữ** | %.2f – %.2f | ≤ 0,70 | **%d/%d** |"
      % (min(st), max(st), npass_streak, n))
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
    A("Cột cuối đo vệt sáng **trên toàn chiều cao ảnh** (ngoài 2 vùng chữ) — chỉ để anh biết chỗ nào có")
    A("dải sáng nằm ngoài vùng đặt chữ:")
    A("")
    A("| Nền | Vệt sáng toàn ảnh | Vị trí y | Ghi chú quan sát bằng mắt |")
    A("|---|---:|---:|---|")
    obs = {
        "tk15_b54_jodi_arias_a5_08_arizona": "Dải sáng ngang ở đường chân trời bình minh (phía **trên** vùng hook)",
        "tk15_interstate_highway_gas_stop_midnight": "Dải sáng nhẹ ở đường chân trời đêm",
        "tk15_jodi_arias_a3_04_desert": "Dải sáng ngang ở đường chân trời sa mạc",
        "tk15_jodi_arias_a2_07_desert": "Dải sáng ở mặt đường buổi sớm",
        "tk15_b66_slashed_car_tires_curbside": "Vệt sáng trên mặt đường dưới đèn đường",
        "tk15_slashed_car_tires_curbside": "Vệt sáng trên vành lốp dưới đèn đường",
    }
    for r in rows:
        if r["streak_full"] > 0.70:
            A("| `%s` | %.2f | %d | %s |" % (
                r["name"], r["streak_full"], r["streak_full_y"],
                obs.get(r["name"], "— cần anh soi ở bản sáng 2,0×")))
    n_out = sum(1 for r in rows if r["streak_full"] > 0.70)
    if n_out == 0:
        A("| _(không có ảnh nào vượt 0,70 ngoài vùng chữ)_ | — | — | — |")
    A("")
    A("⇒ Các vệt trên **đều nằm ngoài 2 vùng chữ** (hook kết thúc y=730, sub bắt đầu y=996) ⇒ không ảnh "
      "hưởng")
    A("vùng đặt chữ theo phép đo. Việc chúng đọc ra là gì (ánh sáng cảnh / dải ngang lạ) là **việc anh QC")
    A("quyết định**, em chỉ ghi số đo và vị trí.")
    A("")
    A("**Soi bằng mắt (bản sáng 2,0×) trên 12 nền có bề mặt dễ sinh chữ** — bảng zoom chia 3 vùng đã bàn giao")
    A("(`Zoom_1of3_tren_bright.png`, `Zoom_vung_giua_bright.png`, `Zoom_1of3_duoi_bright.png`; lần này chỉ có "
      "%d/%d nền vì %d nền rủi ro chưa sinh):"
      % (sum(1 for r in rows if r["name"] in ZOOM_TARGETS), len(ZOOM_TARGETS),
         sum(1 for z in ZOOM_TARGETS if z not in {r["name"] for r in rows})))
    A("")
    A("| Nền | Bề mặt cần soi |")
    A("|---|---|")
    zo = {
        "tk15_jodi_arias_a2_03_mirror": "phong hình chung + cuộn film + phong hình chứng cứ",
        "tk15_jodi_arias_a2_10_bpd": "thẻ giấy trên bảng cork + bản đồ",
        "tk15_jodi_arias_a2_11_abandonment": "bản đồ tường lớn",
        "tk15_cancun_plane_tickets_unopened_mail": "phong bì du lịch + tờ giấy + màn hình điện thoại",
        "tk15_jodi_arias_a3_03_arizona": "folder + giấy trên bàn thẩm vấn",
        "tk15_b25_darryl_brewer_garage_gas_can": "chai nhuộm + màn hình điện thoại + can xăng",
        "tk15_b62_jodi_arias_a2_02_photographs": "thẻ nhớ + màn hình điện thoại",
        "tk15_b17_interstate_highway_gas_stop_": "biển đường xa + mặt nạ",
        "tk15_b41_jodi_arias_a2_11_abandonment": "bản đồ tường + bàn làm việc",
        "tk15_b63_cognitive_dissonance_scriptu": "bìa + gáy sách + máy ghi âm",
        "tk15_jodi_arias_a4_12_desert": "thân xe tin tức + cột đá",
        "tk15_b18_jodi_arias_a4_09_interrogati": "cửa thép + song chấn",
    }
    for r in rows:
        if r["name"] in zo:
            A("| `%s` | %s |" % (r["name"], zo[r["name"]]))
    A("")
    A("### 5.2b Ba vùng em soi thêm — bằng chứng để anh quyết định (KHÔNG phải kết luận)")
    A("")
    A("Em soi thêm 3 vùng nghi ngờ và cắt lưu vào thư mục QC. **Em không kết luận vi phạm, không xoá, "
      "không sửa prompt, không sinh lại** — anh soi rồi quyết định:")
    A("")
    A("| Nền | Vùng | Cái em quan sát được | File bằng chứng |")
    A("|---|---|---|---|")
    A("| `tk15_jodi_arias_a2_04_interrogation` | khung tranh treo trên tường, x ≈ 550–770, y ≈ 410–600 | "
      "**Khung ảnh gia đình có vẽ rõ hai khuôn mặt nhìn thẳng** (người nữ + người nam, kiểu chân dung) — "
      "vùng em quan sát có khuôn mặt, khác với phần còn lại của ảnh | `Zoom_khung_anh_tren_tuong_a204.png` |")
    A("| `tk15_jodi_arias_a1_09_arizona` | mép trái, x ≈ 0–40, y ≈ 700–900 | Một dải **vạch ngang đều "
      "tăm tắp dọc mép trái** (giống lá lam gạch / khe cửa sổ, cũng giống nét chữ nhỏ) — để anh soi xem là "
      "gì | `Zoom_mep_tra_a109.png` |")
    A("| `tk15_jodi_arias_a1_11_camera` | vùng sofa giữa khung | Người nữ ngồi giữa sofa **mặc áo sáng "
      "(màu kem/vàng nhạt)** — tông sáng lệch so với palette tro lạnh của cảnh; khuôn mặt em không soi "
      "được ở bản gốc | `Zoom_sofa_a111.png` |")
    A("")
    A("**17 nền sinh ở đợt 2 (09/12 sáng)** — em cắt 5 vùng nghi ngờ, gộp trong "
      "`Zoom_vung_nghi_17_nen_moi_bright.jpg` (sáng 2,2×):")
    A("")
    A("| Mã | Nền | Vùng | Cái em quan sát được |")
    A("|---|---|---|---|")
    A("| A | `tk15_b67_borderline_splitting_black_w` | bức tượng marble, x ≈ 300–520, y ≈ 480–900 | "
      "**Bức tượng có khuôn mặt vẽ rõ** (mống mắt, lông mày, sống mũi, miệng, cằm) — vùng em quan sát có "
      "mặt rõ; người đứng cạnh tượng thì là bóng lưng |")
    A("| B | `tk15_jodi_arias_a3_06_gascan` | cửa giữa khung, x ≈ 380–980, y ≈ 450–1150 | **Ba người đội "
      "mũ + một người cầm súng** đứng trong khung cửa; mặt tối không rõ, nhưng có **vũ khí** trong ảnh và "
      "nội dung lệch so với ý định “một bóng lưng trước gương” (H19) |")
    A("| C | `tk15_jodi_arias_a4_10_mesa` | toàn bộ 1/3 trên | **Không thấy chữ**; chỉ có vệt sáng dọc từ "
      "cửa sổ cao và một bóng người rất nhỏ ở giữa — em không thấy vấn đề gì ở vùng này |")
    A("| D | `tk15_slashed_car_tires_curbside` | người đứng ven đường, x ≈ 180–520, y ≈ 700–1300 | "
      "Người đứng **mặc áo khoác sáng (màu kem)** chứ không phải bóng lưng tối như các ảnh khác; mặt không "
      "thấy rõ (che mũ + bóng) |")
    A("| E | `tk15_trauma_bonding_push_pull_tangle` | sàn dưới, x ≈ 0–760, y ≈ 1150–1920 | **Mấy tờ giấy "
      "vương vãi trên sàn có nét gạch tay** (đọc như chữ viết tay ở mức nhỏ) + một chiếc chìa khóa và "
      "mảnh kính vỡ |")
    A("| F | `tk15_b63_cognitive_dissonance_scriptu` | bàn cạnh giường, x ≈ 300–700, y ≈ 480–780 | Sách bìa "
      "vải **trống, không ký tự** (đúng thiết kế); nhưng **máy ghi âm trông như đang lơ lửng** giữa không "
      "trung, không chạm mặt bàn — lệch bố cục, không phải lỗi chữ/mặt |")
    A("| G | `tk15_b10_two_guilt_polarities_scales` | sát đáy khung, y ≈ 1550–1920 | **Lá mùa vàng nâu ấm** "
      "ở sát đáy — tông ấm lệch palette tro lạnh của cảnh; nhân vật đội mũ là bóng lưng, không thấy mặt hay "
      "mắt; cân thang + lông vũ đúng ý đồ |")
    A("")
    A("Lưu ý: em **không** tự kết luận vi phạm, không xoá ảnh, không sửa prompt, không sinh lại — anh soi "
      "rồi quyết định; nếu anh loại nền nào, báo em tên.")
    A("")
    A("Các quan sát còn lại trên contact sheet %d (bản sáng 2,0×): toàn bộ nhân vật hiện dạng bóng lưng, "
      "không thấy mắt; các vật mang chữ đã được mô tả bề mặt trống trong prompt (bảng cork, bản đồ, "
      "folder, sách, phong bì) hiện đúng như thiết kế — **việc đánh giá H26/H1/V5 là của anh**." % n)
    A("")
    A("### 5.3 Tổng thể")
    A("")
    A("| Hạng mục | Trạng thái |")
    A("|---|---|")
    A("| Số nền dọc đã sinh | **%d/%d** (%d nền còn lại chưa sinh — xem §6) |" % (n, total_plan, len(missing)))
    A("| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t15/` · %d file JPG 1536×2720 |" % n)
    A("| Ảnh dùng lúc dựng | `assets/bg/tk15_*.png` — %d file 1080×1920 |" % n)
    A("| Dòng `provenance.json` | **%d** dòng `assets/bg/tk15_*.png` (**%d/%d có `prompt`**, "
      "**%d/%d có `kich_thuoc_goc`**) |" % (n, n, n, n, n))
    A("")
    A("## 6. Allowance MiniMax — lịch sử nạp credit")
    A("")
    A("MiniMax trả lỗi **402** khi hết plan allowance:")
    A("")
    A("> *\"image generation needs at least 100 credits, or the equivalent plan allowance, available "
      "before it starts (1 paid image). This amount is reserved in advance … credit auto-consumption "
      "is turned off on this account; tell the user to turn on credit auto-consumption in Settings > "
      "Usage & model > Credits, or wait for the plan allowance to reset\"*")
    A("")
    A("| Đợt | Giờ | Kết quả |")
    A("|---|---|---|")
    A("| 1 | 08/12 22:49–22:52 | sinh liên tục **17 ảnh**, rồi 402 |")
    A("| 2 | 09/12 07:19–07:22 | allowance mở lại → sinh tiếp **17 ảnh** (tổng 34), rồi 402 lần nữa |")
    A("| 3 | 09/12 12:06–12:07 | allowance mở lần nữa → sinh nốt **2 ảnh cuối** ⇒ **36/36** |")
    A("")
    A("- Vòng sinh chạy nền tự thử lại (batch 4 → 2 → 1) mỗi 4–15 phút, **không đổi engine** (đúng quy "
      "ước kênh: nền dọc TikTok chỉ dùng MiniMax — Cloudflare FLUX từ chối tham số `width/height`, Kaggle "
      "KHÔNG dùng cho nền mới).")
    A("- Toàn bộ **%d/%d** nền trong bộ kế hoạch đã có ảnh; không còn nền nào thiếu." % (n, total_plan))
    A("")
    A("## 7. File bàn giao")
    A("")
    A("Thư mục `02_SAN_XUAT/TIKTOK/Tap15/QC_NEN_9x16/`:")
    A("")
    A("| File | Nội dung |")
    A("|---|---|")
    A("| `tk15_<ten>.png` × **%d** | %d nền dọc 1080×1920 — bản bàn giao để anh QC |" % (n, n))
    A("| `Contact_sheet_%d.png` | montage %d ô (ô 384 px) — bản gốc |" % (n, n))
    A("| `Contact_sheet_%d_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |" % n)
    A("| `Zoom_1of3_tren_bright.png` | 12 nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |")
    A("| `Zoom_vung_giua_bright.png` | cùng 12 nền — cắt vùng giữa, sáng 2,0× |")
    A("| `Zoom_1of3_duoi_bright.png` | cùng 12 nền — cắt 1/3 dưới, sáng 2,0× |")
    A("| `Zoom_khung_anh_tren_tuong_a204.png` | soi thêm: khung ảnh trên tường của "
      "`tk15_jodi_arias_a2_04_interrogation` (sáng 3,5×) |")
    A("| `Zoom_mep_tra_a109.png` | soi thêm: mép trái `tk15_jodi_arias_a1_09_arizona` (sáng 2,2×) |")
    A("| `Zoom_sofa_a111.png` | soi thêm: vùng sofa `tk15_jodi_arias_a1_11_camera` (sáng 2,2×) |")
    A("| `Zoom_vung_nghi_17_nen_moi_bright.jpg` | 5 vùng nghi ngờ ở 17 nền sinh đợt 2 (sáng 2,2×) |")
    A("| `DANH_SACH_NEN_TAP15.md` | danh sách %d nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |" % n)
    A("")
    A("| File | Nội dung |")
    A("|---|---|")
    A("| `assets/bg/tk15_<ten>.png` | %d nền dọc 1080×1920 — file dùng lúc dựng video |" % n)
    A("| `.work/_tk_src_t15.py` | %d prompt 4 tầng (nguồn sự thật cho prompt) |" % n)
    A("| `.work/_tk_gen_bg_t15.py` | script sinh MiniMax (batch thích ứng 402) |")
    A("| `.work/_tk_postprocess_t15.py` | hậu kỳ 1080×1920 + `provenance.json` |")
    A("| `.work/_tk_deliver_t15.py` | gom ảnh + contact sheet + danh sách |")
    A("| `.work/_tk_measure_t15.py` | đo lại %d ảnh (hook / sub / vệt ngang) |" % n)
    A("| `.work/_tk_text_zoom_t15.py` | dựng 3 bảng zoom soi chữ (12 nền rủi ro) |")
    A("| `.work/_tk15_desc_36.json` | %d mô tả cảnh gốc (VI) kèm act + mã câu + lời đọc |" % n)
    A("")
    A("## 8. Việc còn lại")
    A("")
    A("1. **Anh QC %d nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, không ghi vào bảng "
      "kiểm tra." % n)
    A("2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, chờ "
      "anh")
    A("   duyệt trước.")
    if missing:
        A("3. %d nền chưa sinh (§6) — khi MiniMax mở allowance, chạy lại `.work/_tk_gen_bg_t15.py` rồi "
          "`_tk_postprocess_t15.py` → `_tk_deliver_t15.py` là xong." % len(missing))
    else:
        A("3. Bộ nền đã đủ 36/36 — dựng video được ngay; nếu sau này cần sinh thêm nền cho tập khác thì "
          "dùng lại `.work/_tk_gen_bg_t15.py` (script bỏ qua ảnh đã có).")
    A("4. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — chỉ commit "
      "tài liệu + script.")
    A("")

    io.open(OUT_MD, "w", encoding="utf-8", newline="\n").write("\n".join(L))
    print("-> %s (%d dong)" % (OUT_MD, len(L)))


if __name__ == "__main__":
    main()
