# -*- coding: utf-8 -*-
"""Sinh BAO_CAO_ANH_NEN_DOC_TAP18.md tu so do do duoc + lich su nạp credit MiniMax.

Chi bao cao CHI SO MAY + thao tac da lam. KHONG ket luan dat/khong dat ve noi dung anh
(nguoi dung la QC) — theo quy uoc Tap 15/16/17.

usage: py -3 .work/_tk_report_t18.py
"""
import datetime
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from _tk_src_t18 import PAIRS, SCENE, prompt_for  # noqa: E402

ROOT = os.path.normpath(os.path.join(HERE, ".."))
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")
OUT_MD = os.path.join(TIK, "Tap18", "BAO_CAO_ANH_NEN_DOC_TAP18.md")
MEAS = os.path.join(HERE, "_tk18_measure_44.json")
BG = os.path.join(ROOT, "assets", "bg")
RAW = os.path.join(HERE, "tk_img_raw_t18")
QC = os.path.join(TIK, "Tap18", "QC_NEN_9x16")

CLIP_TITLE = {
    "TK1": "Đám cưới Hawaii lúc hai đứa con mất tích",
    "TK2": "Bí mật dưới mảnh đất trang trại Salem",
    "TK3": "Cỗ máy cuồng tín đôi Folie à Deux",
    "TK4": "Thuyết Zombie & Cái bẫy phi nhân tính hóa",
    "TK5": "Hai bản án lịch sử cho cặp đôi tận thế",
    "TK6": "Đức tin chân chính hay tà thuyết hủy diệt?",
}

# Vat mang chu trong canh goc + cach dien dat lai trong prompt (H26 §6.1)
TEXT_BEARING = [
    ("tk18_missing_children_flyers_wet_pole", "tờ thông báo tìm trẻ dán cột đèn",
     "tờ giấy **trắng trơn, không chữ, không số**"),
    ("tk18_fbi_taskforce_map_multistate_flight", "bản đồ tác chiến + nét đỏ nối các tiểu bang",
     "tờ bản đồ **không nhãn, không chữ**, chỉ còn nét phấn đỏ + đinh ghim"),
    ("tk18_b1_chalk_timeline_blackboard_dark", "bảng đen với dòng thời gian viết phấn",
     "bảng đen chỉ có **nét phấn trừu tượng + nút tròn trống**, không chữ"),
    ("tk18_amber_eyes_closing_dossier_vallow", "tập hồ sơ có tiêu đề + huy hiệu",
     "bìa hồ sơ **trơn, không tiêu đề**, huy hiệu **không ký tự**"),
    ("tk18_b2_forensic_evidence_boxes_stacked", "thùng vật chứng có nhãn + mã vạch",
     "thùng **không nhãn, không mã vạch, không chữ**"),
    ("tk18_springville_cemetery_tammy_exhumation", "bia mộ có khắc chữ",
     "bia đá **bề mặt trống, không khắc chữ**"),
    ("tk18_b2_shattered_family_tree_sketch", "bản phác thảo cây gia phả có tên",
     "phác thảo **chỉ có nhánh vô danh, không tên**"),
    ("tk18_light_dark_matrix_ledger_scales", "sổ tay ghi 2 cột phân loại bằng chữ",
     "trang sổ **cột ô trống, nét chì mờ không chữ**"),
    ("tk18_one_hundred_forty_four_thousand_scroll", "cuộn giấy ghi con số 144.000",
     "cuộn giấy **vàng, nhăn, hoàn toàn trống**"),
    ("tk18_life_insurance_policy_payout_checks", "hợp đồng bảo hiểm + vé máy bay",
     "tờ hợp đồng **trắng trơn**, thẻ bay **không chữ**, dấu **trừu tượng**"),
    ("tk18_social_security_bank_statements_fraud", "bản sao kê có số dòng giao dịch",
     "tờ giấy **lưới ô trống, khối mực mờ, không số**"),
    ("tk18_wiretap_log_dual_motive_dossier", "báo cáo FBI + con dấu mật + lời khai",
     "tờ hồ sơ **trắng, không dấu, không chữ**; bút **không nhãn**"),
    ("tk18_b3_unmarked_ledger_closed_vault", "sổ bìa da có chữ",
     "sổ **bìa da trơn, không chữ**"),
    ("tk18_ada_courtroom_prosecution_evidence_stacks", "hồ sơ có nhãn lưng + ổ đĩa",
     "hồ sơ **lưng trơn, không nhãn**, ổ đĩa **không chữ**"),
    ("tk18_judge_gavel_triple_life_verdict", "văn bản tòa án",
     "tờ giấy **trắng trơn, không chữ**"),
    ("tk18_chad_daybell_trial_death_penalty_notice", "đơn truy tố án tử hình",
     "tờ đơn **trắng trơn, không tiêu đề**"),
    ("tk18_death_row_order_fremont_seal", "lệnh thi hành án + dấu vàng + chữ ký",
     "tờ lệnh **trắng, không chữ ký**, dấu vàng **chỉ là vòng tròn nổi, không ký tự**"),
    ("tk18_tylee_and_jj_memorial_bronze_plaque", "bản đồng tưởng niệm có tên + gương mặt",
     "bia đồng **mặt trơn trơn, không khắc tên, không nét mặt**"),
    ("tk18_golden_rule_child_safety_crest", "huy hiệu + bộ luật",
     "huy hiệu **mặt trơn, không ký tự**; sách **bìa trơn**"),
    ("tk18_rexburg_townhome_empty_lock_police_door", "biển số / ổ khóa có ký hiệu",
     "cửa, ổ khóa **không số, không biển**"),
]

TEXT_KEYWORDS = [
    "titled", "labeled", "labelled", "inscribed", "newspaper", "writing", "writings",
    "label", "labels", "headline", "placard", "caption", "signage", "sign", "signs",
    "lettering", "letters", "text", "words", "word", "numbers", "number", "slogan",
    "engraving", "engraved", "engraving", "printed", "print", "printed", "logo",
    "banner", "banner", "document titled", "reads", "reading", "signature", "scribbled",
]


def load_meas():
    if not os.path.exists(MEAS):
        return []
    with open(MEAS, encoding="utf-8") as f:
        return json.load(f)


def receipts():
    out = []
    for p in sorted(glob.glob(os.path.join(HERE, "_tk_img_receipt_t18_*.json"))):
        try:
            with open(p, encoding="utf-8") as f:
                j = json.load(f)
        except Exception:  # noqa: BLE001
            continue
        if not isinstance(j, dict):
            continue
        ok = len(j.get("success_items") or [])
        bad = j.get("failed_items") or []
        msg = ""
        if bad and isinstance(bad[0], dict):
            msg = str(bad[0].get("error_msg", ""))[:110]
        mtime = datetime.datetime.fromtimestamp(os.path.getmtime(p))
        out.append((os.path.basename(p), mtime.strftime("%d/%m %H:%M:%S"), ok, len(bad), msg))
    return out


MANDATED_CLAUSE = "completely blank and unmarked with no writing at all"


def keyword_scan():
    """Quet tu khoa gay chu trong 44 boi canh (H26 §6.1) — kiem tra PROMPT, khong phai ket luan anh.

    Bo MENEH DE BAT BUOC "…with no writing at all" truoc khi quet — vi chinh menh de nay
    chua tu "writing" nen quet thang se bao loi cho ca 44 nen (false positive).
    """
    hits = []
    for name in [n for n, _ in PAIRS]:
        scene = SCENE[name].lower().replace(MANDATED_CLAUSE, " ")
        found = []
        for kw in TEXT_KEYWORDS:
            if re.search(r"\b%s\b" % re.escape(kw), scene):
                found.append(kw)
        if found:
            hits.append((name, found))
    return hits


def main():
    meas = load_meas()
    n_total = len(PAIRS)
    n_have = len(meas)
    now = datetime.datetime.now().strftime("%d/%m/%Y")

    L = []
    A = L.append
    A("# BÁO CÁO ẢNH NỀN DỌC 9:16 · TẬP 18 (TikTok) — CUỒNG TÍN TẬN THẾ & THUYẾT ZOMBIE")
    A("")
    A("*Ngày bàn giao: %s · Engine: **MiniMax** (`mcode-tools` → `connector__matrix__generate_image`, "
      "`aspect_ratio 9:16`, `area 2K`)*" % now)
    A("*Trạng thái: **%d/%d ảnh đã sinh + hậu kỳ + bàn giao** — bộ nền dọc cho 6 clip TikTok.*"
      % (n_have, n_total))
    A("")
    A("> ⚠ **Tài liệu này KHÔNG phải bảng QC.** Không có kết luận đạt/không đạt về nội dung ảnh, "
      "không có phân loại H26/H1/V5 — phần kiểm tra nội dung ảnh do **anh (QC)** tự thực hiện. "
      "Em chỉ đo chỉ số máy và báo cáo những gì đo được.")
    A("")

    # ---- 1 ----
    A("## 1. Kịch bản đã đọc — nguồn sự thật")
    A("")
    A("| Ngôn ngữ | File kế hoạch clip | Số câu | Số nền dọc |")
    A("|---|---|---:|---:|")
    A("| Tiếng Việt | `02_SAN_XUAT/TIKTOK/Tap18/KE_HOACH_CLIP_TAP18.md` | 51 | **44** |")
    A("| Tiếng Anh | `02_SAN_XUAT/TIKTOK/Tap18_EN/KE_HOACH_CLIP_TAP18_EN.md` | 51 | **44** |")
    A("| Tiếng Nhật | `02_SAN_XUAT/TIKTOK/Tap18_JA/KE_HOACH_CLIP_TAP18_JA.md` | 51 | **44** |")
    A("")
    A("- **44 mã nền `t18_*` IDENTICAL trong cả 3 ngôn ngữ** — đối chiếu bằng máy trên "
      "`SPEC_AUDIO_CLIP_TAP18.json` của VI/EN/JA: **44/44/44, khác biệt 0** "
      "(thứ tự nền cũng giống hệt nhau).")
    A("- ⇒ **44 nền trong bộ kế hoạch dùng chung cho cả VI/EN/JA**, không sinh bản riêng cho từng ngôn ngữ.")
    A("- Bảng chiếu nền theo clip (đọc từ `KE_HOACH_CLIP_TAP18.md`, đối chiếu lại bằng máy với "
      "`.work/_tk_src_t18.py`: **IDENTICAL**, khác biệt 0):")
    A("")
    A("| Clip | Chủ đề | Số nền |")
    A("|---|---|---:|")
    counts = {"TK1": 8, "TK2": 6, "TK3": 7, "TK4": 8, "TK5": 8, "TK6": 7}
    for c in ("TK1", "TK2", "TK3", "TK4", "TK5", "TK6"):
        A("| **%s** | %s | %d |" % (c, CLIP_TITLE[c], counts[c]))
    A("")

    # ---- 2 ----
    A("## 2. Vì sao phải sinh thuần (text-to-image)")
    A("")
    A("- Bộ nền 16:9 gốc của Tập 18 (`assets/bg/t18_*.png`) **không còn trên ổ đĩa** "
      "(`assets/bg/` không có file `t18_*`; kiểm tra cả `assets/bg/_raw/` — cũng không có).")
    A("- ⇒ **44 nền dọc này SINH THUAN**, không dùng ảnh tham chiếu — đúng quy tắc "
      "`00_TIEU_CHUAN/QUY_TAC_TAO_ANH_KAGGLE_FLUX.md` §6.1: MiniMax sẽ **chép chữ AI xuống** "
      "nền 9:16 khi có ảnh tham chiếu (H26).")
    A("- Mô tả cảnh gốc lấy từ `.work/bg_jobs_tap18.json` (80 mô tả/prompt EN) + "
      "`.work/bg_jobs_tap18_new61.json` (61 mô tả bổ sung) + "
      "`02_SAN_XUAT/Ho_So_Toi_Pham/Tap18/Danh_Sach_Anh_Tap18.md` (141 mô tả VI) → "
      "chuyển & gom lại cho khung dọc trong `.work/_tk_src_t18.py` (nguồn sự thật cho prompt).")
    A("")

    # ---- 3 ----
    A("## 3. Prompt — 4 tầng (H21) + chống chữ (H26 §6.1)")
    A("")
    A("| Tầng | Nội dung |")
    A("|---|---|")
    A("| Style Prefix | Graphic novel noir · chiaroscuro · palette tro lạnh · hạt phim 35mm · "
      "David Fincher × truyện tranh tội phạm cũ |")
    A("| Bối cảnh | Mô tả riêng từng nền, **khớp đúng lời đọc** trong kế hoạch clip (H19) |")
    A("| Khung dọc | Full-bleed 9:16 · 1/3 trên + 1/3 dưới để chèn chữ · "
      "**người chỉ hiện dạng bóng lưng** (V5) |")
    A("| Negative | Cấm chữ/số/logo · cấm lộ mặt–mắt · cấm máu me–thương tích (V9) |")
    A("")
    hits = keyword_scan()
    A("**Rà từ khoá gây chữ (§6.1) trước khi sinh** — mọi vật mang chữ được mô tả là **bề mặt trống** "
      "+ mệnh đề `completely blank and unmarked with no writing at all`. Quét tự động bằng máy "
      "(regex có word-boundary) trên **cả %d bối cảnh**: **%d từ khoá nghi chữ**."
      % (n_total, len(hits)))
    A("")
    A("| Nền | Bối cảnh có chữ | Cách diễn đạt trong prompt |")
    A("|---|---|---|")
    for name, obj, fix in TEXT_BEARING:
        A("| `%s` | %s | %s |" % (name, obj, fix))
    A("")
    A("> Ghi chú: bảng trên là **cách diễn đạt trong prompt** (đã áp dụng trước khi sinh), "
      "không phải kết luận QC về ảnh đã sinh.")
    A("")

    # ---- 4 ----
    A("## 4. Hậu kỳ (giống Tập 08–17)")
    A("")
    A("1. Căn 9:16 (MiniMax trả 1536×2720 — lệch 0,4 % so với 9:16) → LANCZOS **1080×1920**")
    A("2. Giảm saturation 35 % · tăng contrast 15 %")
    A("3. Noir vignette 45 % 4 góc · hạt phim 35 mm Gaussian (seed 42)")
    A("4. Tối vùng chữ hook + phụ đề cho tới khi đạt **đồng thức**: mean hook ≤ 58 · mean sub ≤ 72 · "
      "**vệt ngang trong vùng chữ ≤ 70 % pixel > 120** (đo bằng GRAYSCALE L, x 120–780)")
    A("")

    # ---- 5 ----
    A("## 5. Số đo thật — %d/%d ảnh" % (n_have, n_total))
    A("")
    if meas:
        hs = [r["hook"] for r in meas]
        ss = [r["sub"] for r in meas]
        stf = [r["streak_full"] for r in meas]
        np_size = sum(1 for r in meas if r["ok_size"])
        np_hook = sum(1 for r in meas if r["pass_hook"])
        np_sub = sum(1 for r in meas if r["pass_sub"])
        np_st = sum(1 for r in meas if r["pass_streak"])
        A("Đo lại trên **toàn bộ %d ảnh đã hậu kỳ** bằng `.work/_tk_measure_t18.py` "
          "(GRAYSCALE L, vùng chữ an toàn TikTok x 120–780):" % len(meas))
        A("")
        A("| Chỉ số | Kết quả | Ngưỡng | Đạt |")
        A("|---|---:|---:|---|")
        A("| Kích thước | 1536×2720 → 1080×1920 | đúng chuẩn | **%d/%d** |" % (np_size, len(meas)))
        A("| hook mean (y 270–730) | %.1f – %.1f (TB %.1f) | ≤ 58 | **%d/%d** |"
          % (min(hs), max(hs), sum(hs) / len(hs), np_hook, len(meas)))
        A("| sub mean (y 996–1254) | %.1f – %.1f (TB %.1f) | ≤ 72 | **%d/%d** |"
          % (min(ss), max(ss), sum(ss) / len(ss), np_sub, len(meas)))
        A("| vệt ngang **trong vùng chữ** | %.2f – %.2f | ≤ 0,70 | **%d/%d** |"
          % (min(r["streak"] for r in meas), max(r["streak"] for r in meas), np_st, len(meas)))
        A("")
        A("### 5.1 Bảng đo chi tiết %d nền" % len(meas))
        A("")
        A("| Nền | hook mean | sub mean | vệt ngang (vùng chữ) | vệt sáng max toàn ảnh (y) |")
        A("|---|---:|---:|---:|---:|")
        for r in meas:
            A("| `%s` | %.1f | %.1f | %.2f | %.2f (%d) |"
              % (r["name"], r["hook"], r["sub"], r["streak"], r["streak_full"], r["streak_full_y"]))
        A("")
        over = [r for r in meas if r["streak_full"] > 0.70]
        A("> **Quan sát (không phải kết luận QC):** %d/%d ảnh có vệt sáng toàn ảnh > 0,70 — "
          "các ảnh này nên được soi thêm ở bản trang/sáng 2,0×." % (len(over), len(meas)))
        for r in over:
            A("> - `%s` — vệt %.2f tại y=%d" % (r["name"], r["streak_full"], r["streak_full_y"]))
        A("")
    else:
        A("_Chưa có số đo._")
        A("")

    A("### 5.2 Tổng thể")
    A("")
    A("| Hạng mục | Trạng thái |")
    A("|---|---|")
    A("| Số nền dọc đã sinh | **%d/%d** |" % (n_have, n_total))
    A("| Ảnh nguồn trên đĩa | `.work/tk_img_raw_t18/` · %d file JPG 1536×2720 |"
      % len(glob.glob(os.path.join(RAW, "tk18_*"))))
    A("| Ảnh dùng lúc dựng | `assets/bg/tk18_*.png` — %d file 1080×1920 |"
      % len(glob.glob(os.path.join(BG, "tk18_*.png"))))
    A("| Bàn giao QC | `02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/` · %d file PNG |"
      % len(glob.glob(os.path.join(QC, "*.png"))))
    A("")

    # ---- 6 ----
    A("## 6. Allowance MiniMax — lịch sử nạp credit")
    A("")
    A("MiniMax trả lỗi **402** khi hết plan allowance:")
    A("")
    A("> *\"image generation needs at least 100 credits, or the equivalent plan allowance, available "
      "before it starts … credit auto-consumption is turned off on this account; tell the user to turn "
      "on credit auto-consumption in Settings > Usage & model > Credits, or wait for the plan allowance "
      "to reset\"*")
    A("")
    rc = receipts()
    if rc:
        A("| Lần gọi | Giờ | Thành công | Thất bại | Ghi chú |")
        A("|---|---|---:|---:|---|")
        for fn, tm, ok, bad, msg in rc:
            A("| `%s` | %s | %d | %d | %s |" % (fn, tm, ok, bad, msg if msg else "—"))
        A("")
        total_ok = sum(x[2] for x in rc)
        total_bad = sum(x[3] for x in rc)
        A("- Tổng: **%d ảnh thành công** · %d lỗi 402/bị từ chối trong %d lần gọi." %
          (total_ok, total_bad, len(rc)))
    else:
        A("_Chưa có lịch sử receipt._")
    A("")
    A("- Vòng sinh chạy nền tự thử lại (batch 4 → 2 → 1) mỗi 10 phút, **không đổi engine** "
      "(đúng quy ước kênh: nền dọc TikTok chỉ dùng MiniMax — Cloudflare FLUX từ chối tham số "
      "`width/height`, Kaggle KHÔNG dùng cho nền mới).")
    A("")

    # ---- 7 ----
    A("## 7. File bàn giao")
    A("")
    A("Thư mục `02_SAN_XUAT/TIKTOK/Tap18/QC_NEN_9x16/`:")
    A("")
    A("| File | Nội dung |")
    A("|---|---|")
    A("| `tk18_<ten>.png` × **%d** | %d nền dọc 1080×1920 — bản bàn giao để anh QC |" % (n_have, n_have))
    A("| `Contact_sheet_%d.png` | montage %d ô (ô 384 px, 4 cột) — bản gốc |" % (n_have, n_have))
    A("| `Contact_sheet_%d_sang.png` | montage **tăng sáng 2,0×** để soi chữ ẩn |" % n_have)
    A("| `Contact_sheet_trang_1..N.png` | montage chia trang **4×4 ô 512 px** (A11 #172 §6.1) — soi chi tiết |")
    A("| `Contact_sheet_trang_N_sang.png` | bản tăng sáng 2,0× của từng trang |")
    A("| `Zoom_1of3_tren_bright.png` | 20 nền dễ sinh chữ — cắt 1/3 trên, sáng 2,0× |")
    A("| `Zoom_vung_giua_bright.png` | cùng 20 nền — cắt vùng giữa, sáng 2,0× |")
    A("| `Zoom_1of3_duoi_bright.png` | cùng 20 nền — cắt 1/3 dưới, sáng 2,0× |")
    A("| `Zoom_chi_tiet_bright.png` | soi 3,0× vùng giữa của 6 nền rủi ro nhất "
      "(tờ giấy / cuộn giấy / sổ tay / sao kê / lệnh tòa / bản đồ đồng) |")
    A("| `DANH_SACH_NEN_TAP18.md` | danh sách %d nền theo clip (✅ đã có / ⏳ chưa sinh) + đối chiếu nguồn |"
      % n_total)
    A("")
    A("| File | Nội dung |")
    A("|---|---|")
    A("| `assets/bg/tk18_<ten>.png` | %d nền dọc 1080×1920 — file dùng lúc dựng video |" % n_have)
    A("| `.work/_tk_src_t18.py` | %d prompt 4 tầng (nguồn sự thật cho prompt) |" % n_total)
    A("| `.work/_tk_gen_bg_t18.py` | script sinh MiniMax (batch thích ứng 402) |")
    A("| `.work/_tk_postprocess_t18.py` | hậu kỳ 1080×1920 + `provenance.json` |")
    A("| `.work/_tk_deliver_t18.py` | gom ảnh + contact sheet + danh sách |")
    A("| `.work/_tk_measure_t18.py` | đo lại %d ảnh (hook / sub / vệt ngang) |" % n_total)
    A("| `.work/_tk_text_zoom_t18.py` | dựng 3 bảng zoom soi chữ |")
    A("| `.work/_tk_zoom_detail_t18.py` | dựng bảng soi chi tiết 3,0× cho 6 nền rủi ro nhất |")
    A("| `.work/_tk_report_t18.py` | sinh file báo cáo này |")
    A("| `.work/_tk18_measure_44.json` | số đo thô từng ảnh |")
    A("")

    # ---- 8 ----
    A("## 8. Việc còn lại")
    A("")
    A("1. **Anh QC %d nền** trong `QC_NEN_9x16/` — em không tự kết luận đạt/không đạt, "
      "không ghi vào bảng kiểm tra." % n_total)
    A("2. Nếu anh loại bất kỳ nền nào (H26/H1/V5), báo em tên — em **không** tự sửa prompt sinh lại, "
      "chờ anh duyệt trước.")
    A("3. Bộ nền dùng được để dựng video ngay (file `assets/bg/tk18_*.png` + "
      "`SPEC_AUDIO_CLIP_TAP18.json` của VI/EN/JA trỏ đúng tên ảnh).")
    A("4. Không commit media (L10): ảnh `assets/bg/` và `QC_NEN_9x16/` bị `.gitignore` loại — "
      "chỉ commit tài liệu + script.")
    A("")

    with open(OUT_MD, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    print("->", OUT_MD, os.path.getsize(OUT_MD), "bytes")


if __name__ == "__main__":
    main()
