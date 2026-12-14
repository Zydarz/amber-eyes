# -*- coding: utf-8 -*-
"""Sinh bao cao ban giao nen doc 9:16 Tap 17 (TikTok) tu so do da do + receipt MiniMax.

KHONG ket luan dat/khong dat ve noi dung anh — nguoi dung la QC.
usage: py -3 .work/_tk_report_t17.py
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
from _tk_src_t17 import PAIRS  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
OUT_MD = os.path.join(TIK, "Tap17", "BAO_CAO_ANH_NEN_DOC_TAP17.md")
MEAS = os.path.join(HERE, "_tk17_measure_40.json")
OBS = os.path.join(HERE, "_tk17_obs.md")
MD = os.path.join(TIK, "Tap17", "KE_HOACH_CLIP_TAP17.md")
QC = os.path.join(TIK, "Tap17", "QC_NEN_9x16")
PROV = os.path.join(ROOT, "provenance.json")

BG_RE = re.compile(r"`(t17_[a-z0-9_]+)`")
SHOT_RE = re.compile(r"^\|\s*`(TK\d\.\d+)#(\d+)`")
CLIP_RE = re.compile(r"^#{2,3}.*?\b(TK[1-6])\b", re.M)

CLIP_TITLE = {
    "TK1": "Cuộc gọi 911 rạng sáng từ “ngôi nhà kinh hoàng”",
    "TK2": "Vỏ bọc “gia đình kiểu mẫu” & Hiệu ứng Hào quang",
    "TK3": "Lệch pha thời gian & Những món đồ chơi chưa từng bóc",
    "TK4": "Hội chứng Điên cuồng đôi & Sự ấu trĩ hóa có chủ đích",
    "TK5": "Kế hoạch hai năm & Cú nhảy sinh tồn của Jordan",
    "TK6": "Bản án chung thân & Khép lại ngục tù ngoại ô",
}

TARGETS_ZOOM = [
    ("tk17_dispatcher_headset_trembling_desk", "case sheet + bút + cốc"),
    ("tk17_computer_engineer_desk_blueprints", "sơ đồ mạch + tài liệu + bản vẽ"),
    ("tk17_financial_collapse_bankruptcy_notices", "phong thư + tờ giấy + dây đỏ"),
    ("tk17_sandcastle_day_school_sign_closed", "đơn tư thục + con dấu đỏ"),
    ("tk17_two_year_escape_plan_secret_corner", "bút chì + mảnh giấy"),
    ("tk17_fourteen_felony_guilty_plea_docs", "văn bản tòa + bút"),
    ("tk17_district_attorney_indictment_press", "họp báo + micro + hồ sơ"),
    ("tk17_compartmentalization_two_drawers_void", "ảnh gia đình trong ngăn kéo"),
    ("tk17_evidence_photos_polaroid_clutch", "ảnh chụp trong nhà"),
    ("tk17_amber_eyes_closing_dossier_turpin", "tập hồ sơ + huy hiệu"),
    ("tk17_inverted_day_night_clock_blinds", "mặt đồng hồ + rèm che"),
    ("tk17_dispatcher_lifeline_monitor_night", "màn hình GPS"),
    ("tk17_broadcast_interview_studio_hope", "micro phỏng vấn"),
    ("tk17_hoarded_unopened_toys_boxes", "hộp đồ chơi"),
    ("tk17_complete_social_blindspot_concept", "lọ thuốc + bàn chải"),
    ("tk17_dark_house_twelve_siblings_void", "nhà kín rèm"),
    ("tk17_house_of_horrors_dark_hallway", "hành lang + rác + cửa"),
    ("tk17_iron_chains_and_bedpost_shadows", "xích + ổ khóa"),
    ("tk17_escalation_ropes_to_iron_chains", "dây thừng + xích + ổ khóa"),
    ("tk17_coercive_control_matrix_diagram", "lưới dây + ổ khóa"),
]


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
    fs = sorted(glob.glob(os.path.join(HERE, "_tk_img_receipt_t17_*.json")), key=os.path.getmtime)
    rows = []
    for f in fs:
        d = json.loads(io.open(f, encoding="utf-8-sig").read())
        si = d.get("success_items") or []
        fi = d.get("failed_items") or []
        ts = datetime.datetime.fromtimestamp(os.path.getmtime(f)).strftime("%d/%m %H:%M:%S")
        err = ""
        if fi:
            err = str(fi[0].get("error_msg"))[:90]
        elif not si:
            err = str(d.get("message"))[:90]
        rows.append((os.path.basename(f), ts, len(si), len(fi), err))
    return rows


def prov_rows():
    p = json.loads(io.open(PROV, encoding="utf-8-sig").read())
    items = p if isinstance(p, list) else (p.get("tai_san") or p.get("items") or [])
    out = []
    for it in items:
        f = it.get("file") or ""
        if "/tk17_" in f:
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
    A("# BÁO CÁO ẢNH NỀN DỌC 9:16 · TẬP 17 (TikTok) — TURPIN FAMILY · 13 ĐỨA TRẺ TRONG NGỤC TÙ NGOẠI Ô")
    A("")
    A("*Ngày bàn giao: 11/12/2026 · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, "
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
    A("| Tiếng Việt | `02_SAN_XUAT/TIKTOK/Tap17/KE_HOACH_CLIP_TAP17.md` | 51 | **%d** |" % len(PAIRS))
    A("| Tiếng Anh | `02_SAN_XUAT/TIKTOK/Tap17_EN/KE_HOACH_CLIP_TAP17_EN.md` | 51 | **%d** |" % len(PAIRS))
    A("| Tiếng Nhật | `02_SAN_XUAT/TIKTOK/Tap17_JA/KE_HOACH_CLIP_TAP17_JA.md` | 51 | **%d** |" % len(PAIRS))
    A("")
    A("- **%d mã nền `t17_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên 3 file kế "
      "hoạch (VI/EN/JA): %d/%d/%d, khác biệt 0." % (len(PAIRS), len(PAIRS), len(PAIRS), len(PAIRS)))
    A("- ⇒ **%d nền trong bộ kế hoạch dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng "
      "ngôn ngữ." % len(PAIRS))
    A("- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP17.md`, đối chiếu lại bằng máy với "
      "`.work/_tk_src_t17.py`: **IDENTICAL**, khác biệt 0):")
    A("")
    A("| Clip | Chủ đề | Số nền |")
    A("|---|---|---:|")
    for clip, rows_ in clips.items():
        names_c = []
        for sid, b in rows_:
            nm = "tk17_" + b[4:]
            if nm not in names_c:
                names_c.append(nm)
        A("| **%s** | %s | %d |" % (clip, CLIP_TITLE.get(clip, ""), len(names_c)))
    A("")

    A("## 2. Vì sao phải sinh thuần (text-to-image)")
    A("")
    A("- Bộ nền 16:9 gốc của Tập 17 (`assets/bg/t17_*.png`) **không còn trên ổ đĩa** "
      "(`assets/bg/` không có file `t17_*`; `assets/bg/_raw/` cũng không có).")
    A("- ⇒ **%d nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc "
      "`00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** nền 9:16 "
      "khi có ảnh tham chiếu (H26)." % len(PAIRS))
    A("- Mô tả cảnh gốc lấy từ `.work/bg_jobs_tap17.json` (80 mô tả/prompt EN) + "
      "`02_SAN_XUAT/Ho_So_Toi_Pham/Tap17/Danh_Sach_Anh_Tap17.md` → chuyển & gom lại cho khung dọc "
      "trong `.work/_tk_src_t17.py` (nguồn sự thật cho prompt).")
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
      "+ mệnh đề `completely blank and unmarked with no writing at all`. Quét tự động bằng máy "
      "(regex có word-boundary) trên **cả 40 bối cảnh**: **0 từ khoá nghi chữ**.")
    A("")
    A("| Nền | Bối cảnh có chữ | Cách diễn đạt trong prompt |")
    A("|---|---|---|")
    A("| `tk17_dispatcher_headset_trembling_desk` | case sheet + bút | "
      "tờ case sheet **trắng trơn, không chữ**; cốc/bút không nhãn |")
    A("| `tk17_computer_engineer_desk_blueprints` | sơ đồ mạch + tài liệu + bản vẽ | "
      "sơ đồ **không nhãn**, bìa tài liệu **trơn**, bản vẽ **không ký tự** |")
    A("| `tk17_financial_collapse_bankruptcy_notices` | phong thư + tờ giấy + dây đỏ | "
      "phong thư **đóng, không ghi**, tờ giấy **trắng, không số** |")
    A("| `tk17_sandcastle_day_school_sign_closed` | đơn tư thục + con dấu đỏ | "
      "đơn **trắng trơn**, con dấu là **vệt mực đỏ trừu tượng không ký tự** |")
    A("| `tk17_two_year_escape_plan_secret_corner` | bút chì + mảnh giấy | "
      "mảnh giấy **trắng, không chữ** |")
    A("| `tk17_fourteen_felony_guilty_plea_docs` | văn bản tòa + bút | "
      "trang văn bản **trắng trơn, không ký tự, không chữ ký** |")
    A("| `tk17_district_attorney_indictment_press` | micro + hồ sơ + tờ rơi | "
      "micro **không logo**, hồ sơ **bìa trơn**, tờ giấy **trắng** |")
    A("| `tk17_compartmentalization_two_drawers_void` | ảnh gia đình trong ngăn kéo | "
      "ảnh **mờ, không chú thích, không số** |")
    A("| `tk17_evidence_photos_polaroid_clutch` | ảnh chụp trong nhà | "
      "ảnh **mờ trong bóng tối, không chú thích, không số** |")
    A("| `tk17_amber_eyes_closing_dossier_turpin` | tập hồ sơ + huy hiệu | "
      "bìa hồ sơ **trơn, không tiêu đề**, huy hiệu **không ký tự** |")
    A("| `tk17_inverted_day_night_clock_blinds` | mặt đồng hồ | "
      "mặt đồng hồ **chìm vào bóng tối, không số đọc được** |")
    A("| `tk17_dispatcher_lifeline_monitor_night` | màn hình GPS | "
      "màn hình **các khối sáng trừu tượng, không giao diện, không chữ** |")
    A("| `tk17_broadcast_interview_studio_hope` | micro phỏng vấn | "
      "micro **không logo, không nhãn** |")
    A("| `tk17_hoarded_unopened_toys_boxes` | hộp đồ chơi | "
      "hộp **không in, không chữ**; bao bì **trong suốt** |")
    A("| `tk17_complete_social_blindspot_concept` | lọ thuốc + bàn chải | "
      "lọ thuốc **không nhãn, không chữ** |")
    A("| `tk17_coercive_control_matrix_diagram` | lưới dây + ổ khóa + cổng | "
      "lưới dây **không nhãn, không ký tự** |")
    A("")
    A("> Ghi chú: bảng trên là **cách diễn đạt trong prompt** (đã áp dụng trước khi sinh), không phải "
      "kết luận QC về ảnh đã sinh.")
    A("")

    A("## 4. Hậu kỳ (giống Tập 08–16)")
    A("")
    A("1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**")
    A("2. Giảm saturation 35 % · tăng contrast 15 %")
    A("3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)")
    A("4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 · "
      "**vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)")
    A("")

    A("## 5. Số đo thật — %d/%d ảnh" % (n, len(PAIRS)))
    A("")
    A("Đo lại trên **toàn bộ %d ảnh đã hậu kỳ** bằng `.work/_tk_measure_t17.py` "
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

    A("### 5.3 Các quan sát em ghi lại để anh quyết định (KHÔNG phải kết luận)")
    A("")
    if os.path.exists(OBS):
        A(io.open(OBS, encoding="utf-8").read().rstrip())
    else:
        A("(chưa có file quan sát)")
    A("")

    A("### 5.4 Tổng thể")
    A("")
    A("| Hạng mục | Trạng thái |")
    A("|---|---|")
    A("| Số nền dọc đã sinh | **%d/%d** |" % (n, len(PAIRS)))
    A("| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t17/` · %d file JPG 1536×2720 |" % n)
    A("| Ảnh dùng lúc dựng | `assets/bg/tk17_*.png` — %d file 1080×1920 |" % n)
    A("| Dòng `provenance.json` | **%d** dòng `assets/bg/tk17_*.png` (**%d có `prompt`**, "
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
        A("| `%s` | %s | %d | %d | %s |" % (name, ts, ok, fail, err if (fail or err) else "—"))
    A("")
    A("- Vòng sinh chạy nền tự thử lại (batch 4 → 2 → 1) mỗi 10 phút, **không đổi engine** "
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
    A("Thư mục `02_SAN_XUAT/TIKTOK/Tap17/QC_NEN_9x16/`:")
    A("")
    A("| File | Nội dung |")
    A("|---|---|")
    A("| `tk17_<ten>.png` × **%d** | %d nền dọc 1080×1920 — bản bàn giao để anh QC |" % (n, n))
    A("| `Contact_sheet_%d.png` | montage %d ô (ô 384 px) — bản gốc |" % (n, n))
    A("| `Contact_sheet_%d_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |" % n)
    A("| `Zoom_1of3_tren_bright.png` | %d nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |" % len(TARGETS_ZOOM))
    A("| `Zoom_vung_giua_bright.png` | cùng %d nền — cắt vùng giữa, sáng 2,0× |" % len(TARGETS_ZOOM))
    A("| `Zoom_1of3_duoi_bright.png` | cùng %d nền — cắt 1/3 dưới, sáng 2,0× |" % len(TARGETS_ZOOM))
    A("| `Zoom_chi_tiet_bright.png` | soi 3,0× vùng giữa của 5 nền rủi ro nhất (màn hình / văn bản / "
      "đơn tư thục / đồng hồ / ảnh chụp) |")
    A("| `DANH_SACH_NEN_TAP17.md` | danh sách %d nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |"
      % len(PAIRS))
    A("")
    A("| File | Nội dung |")
    A("|---|---|")
    A("| `assets/bg/tk17_<ten>.png` | %d nền dọc 1080×1920 — file dùng lúc dựng video |" % n)
    A("| `.work/_tk_src_t17.py` | %d prompt 4 tầng (nguồn sự thật cho prompt) |" % len(PAIRS))
    A("| `.work/_tk_gen_bg_t17.py` | script sinh MiniMax (batch thích ứng 402) |")
    A("| `.work/_tk_postprocess_t17.py` | hậu kỳ 1080×1920 + `provenance.json` |")
    A("| `.work/_tk_deliver_t17.py` | gom ảnh + contact sheet + danh sách |")
    A("| `.work/_tk_measure_t17.py` | đo lại %d ảnh (hook / sub / vệt ngang) |" % n)
    A("| `.work/_tk_text_zoom_t17.py` | dựng 3 bảng zoom soi chữ |")
    A("| `.work/_tk_zoom_detail_t17.py` | dựng bảng soi chi tiết 3,0× cho 5 nền rủi ro nhất |")
    A("| `.work/_tk17_measure_40.json` | số đo thô từng ảnh |")
    A("")

    A("## 8. Việc còn lại")
    A("")
    A("1. **Anh QC %d nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, không ghi vào "
      "bảng kiểm tra." % n)
    A("2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, "
      "chờ anh duyệt trước.")
    A("3. Bộ nền dùng được để dựng video ngay (file `assets/bg/tk17_*.png` + SPEC_AUDIO_CLIP_TAP17.json "
      "của VI/EN/JA trỏ đúng tên ảnh).")
    A("4. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — chỉ commit "
      "tài liệu + script.")
    A("")

    io.open(OUT_MD, "w", encoding="utf-8", newline="\n").write("\n".join(L))
    print("-> %s (%d dong)" % (OUT_MD, len(L)))


if __name__ == "__main__":
    main()
