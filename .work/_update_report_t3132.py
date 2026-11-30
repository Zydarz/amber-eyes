#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cập nhật BaoCao_ThongKe_ChiTiet_68_Tap_VuAn.md — đợt sinh ảnh Tập 31 & 32 (30/11/2026).

An toàn với phiên khác đang sửa cùng file: đọc → dựng nội dung → nếu mtime đổi
trong lúc làm thì đọc lại và làm lại (tối đa 5 lần).
"""
import shutil
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "BaoCao_ThongKe_ChiTiet_68_Tap_VuAn.md"
COPY = ROOT / "90_LUU_TRU" / "BaoCao_ThongKe_ChiTiet_68_Tap_VuAn_20261130.md"
BAK = ROOT / ".work" / "_cu_20261130" / "BaoCao_ThongKe_68_truoc_t3132_20261130.md"

OLD_HEAD = (
    "> **Thời điểm cập nhật:** 27/11/2026 10:30 "
    "(đo đạc lại toàn bộ kho ảnh · đợt sinh ảnh Tập 41/42/43 · sản xuất Tập 24/25 "
    "· series 140 tập · **hoán đổi Tập 31 ↔ Tập 69**)  "
)
NEW_HEAD = (
    "> **Thời điểm cập nhật:** 30/11/2026 10:30 "
    "(đợt 3 — **sinh ảnh nền Tập 31 + Tập 32 bằng Cloudflare FLUX** · kịch bản Tập 31 "
    "thêm 8 câu thoại ⇒ bổ sung 2 ảnh mới + sửa 4 job · đối chiếu danh sách tập · "
    "viết lại `bg_jobs` Tập 42/44/45 · sinh ảnh Tập 33/34 · hoán đổi Tập 31 ↔ Tập 69)  "
)

OLD_STOCK = (
    "> - **Kho tài sản ảnh Graphic Novel Noir:** Đo lại 27/11/2026 — **4.622 file ảnh ở gốc "
    "`assets/bg/`** (4.389 ảnh theo tiền tố tập + 233 ảnh tên cũ không theo tập); tính cả thư mục con "
    "(`_raw/` 590 file · `outputs/` 150 · `_gemini_backup/` 3) là **5.365 file**. **27/69 tập đã đủ ảnh "
    "dùng được** (Tập 10–30, 36–41); **Tập 42 có đủ 210 file nhưng là bộ mẫu chung ⇒ phải sinh lại**; "
    "Tập 43 mới có 2/159. **Còn 4.463 ảnh cần sinh cho 29 tập.**"
)
NEW_STOCK = (
    "> - **Kho tài sản ảnh Graphic Novel Noir:** Đo lại **30/11/2026 10:30** — **4.995 file ảnh ở gốc "
    "`assets/bg/`**; tính cả thư mục con (`_raw/` 590 file · `outputs/` 150 · `_gemini_backup/` 3) là "
    "**5.738 file**. **30/69 tập đã đủ ảnh theo tên chuẩn** (Tập 10–34, 36, 38–41 — gồm **Tập 31 = 170/170** "
    "và **Tập 32 = 143/143** vừa sinh xong); **Tập 42 có 210 file mẫu chung đã xoá ⇒ 0/151**; Tập 37 còn 58 ảnh. "
    "**Còn 4.479 ảnh / 34 tập thiếu theo tên chuẩn**, trong đó 7 tập (T02–T06, T08, T09 = 400 ảnh) là ảnh cũ "
    "đặt tên không theo tập (xem VI.6/VII.8) ⇒ **thực cần sinh mới: 27 tập / 4.079 ảnh**."
)

SECTION = """
---

## XII. CẬP NHẬT 30/11/2026 (đợt 3) — SINH ẢNH NỀN TẬP 31 & TẬP 32 (CLOUDFLARE FLUX)

### XII.1. Kết quả

| Tập | Hồ sơ | Câu | Shot = ảnh | Ảnh sinh | Cổng `map_shot_anh.py --check` | Shot dài nhất (ước) |
|---|---|---:|---:|---:|---|---:|
| 31 | Đoàn Văn Sáng (Lạng Sơn) | **242** | **170** | **170/170**, 0 lỗi | **ĐẠT** — lỗi mapping 0 · lặp ảnh 0 · ảnh thiếu 0 | 26 s |
| 32 | Trương Tử Cường (Hồng Kông) | 240 | **143** | **143/143**, 0 lỗi | **ĐẠT** — lỗi mapping 0 · lặp ảnh 0 · ảnh thiếu 0 | 28 s |
| **Tổng** | | 482 | **313** | **313** | **ĐẠT (exit 0)** | — |

- Lệnh: `py -3 .work/gen_images_cf_tap3739.py 31 32` · `@cf/black-forest-labs/flux-1-schnell`, steps=4, 2112×1188 PNG, hậu kỳ Deep Noir (H21/H25/H26).
- Pool Cloudflare 7 tài khoản, tự failover khi 429. Ngày 27/11 cả 7 tài khoản cạn quota giữa chừng (HTTP 429 code 4006 *"used up your daily free allocation of 10,000 neurons"*) ⇒ **dừng và báo người dùng, không chuyển sang Kaggle** (quy tắc 25/11: chỉ Cloudflare). Reset 00:00 UTC = **07:00 VN**.
- **27/11:** sinh được 159/165 ảnh T31 trước khi cạn quota. **28/11 (lịch 07:05):** +9 ảnh T31 (đủ 168/168) + 19 ảnh T32, tiến trình bị hệ thống ngắt. **30/11:** sinh nốt hết.
- H22 (≤ 30 s/shot): **0 vi phạm**. Số shot > 15 s (ước): T31 = 66, T32 = 90 — **thời lượng thật phải kiểm lại khi có `timeline_s` (H14).**
- Provenance: gộp 313 dòng (T31: 170 · T32: 143) ⇒ `provenance.json` **7.427 dòng** (sau đó cộng thêm từ T33/T34 của phiên khác ⇒ **7.711 dòng** lúc 10:30).

### XII.2. Tập 31 — kịch bản thay đổi, đã bổ sung ảnh cho 8 câu thoại mới

Kịch bản chốt `01_KICH_BAN/Ho_So_Toi_Pham/Tap31/kichban_tap31_27112026.md` (cập nhật 27/11 22:22) có **242 câu**; element `2.05` dài **16 câu** thay vì 8. 8 câu mới nằm trong chuỗi "bốn tầng cơ chế" của đoạn nạn nhân học:

| Câu | Nội dung | Ảnh đã gán |
|---|---|---|
| #9–#10 | Hiệu ứng buồng vang của hội nhóm ẩn danh; ý nghĩ lệch lạc được cổ súy và bình thường hóa | `t31_a2_09_echo_chamber_dark_room` (đổi vai trò) |
| #11 | Hiện tượng khớp khóa bệnh lý giữa hai tâm trí lệch lạc | `t31_a2_10c_pathological_lock_and_key` |
| #12–#13 | Đa số dừng lại vì ranh giới đạo đức; chỉ một người đồng ý | `t31_a2_07b_rejected_messages_dark_screen` |
| #14 | Tự huyễn rằng mình chỉ đáp ứng yêu cầu có sẵn để triệt tiêu tội lỗi | **`t31_a2_10d_moral_neutralization_self_deception` (ảnh MỚI)** |
| #15–#16 | Sinh mạng bất khả xâm phạm, không thể thỏa thuận | **`t31_a2_10e_inviolable_life_no_bargain` (ảnh MỚI)** |

**Ba lỗi tìm được khi đọc kỹ và sửa ngay:**

1. **3 ảnh phiên trước thêm vào thiếu metadata** (`act`/`sentences`/`desc`): `a2_07b`, `a2_08b`, `a2_10c` chỉ có `name` + `prompt` ⇒ mapping không gắn được câu nào ⇒ báo "3 ảnh không shot nào dùng" và **8 câu mới bị dồn vào ảnh trước thành một shot dài 95 s**. Đã gán lại mã câu + mô tả.
2. **LẶP ẢNH (vi phạm H28):** `a2_10c` bị gán cho 2 shot rời nhau (2-049, 2-051) ⇒ đã gán lại theo đoạn câu liên tiếp: `a2_10c` = #11, `a2_07b` = #12–#13.
3. **Trùng tiền tố tên ảnh:** 2 job mới tạo tên `a2_11`/`a2_12` trùng với nhóm element 2.07 (`a2_11_calendar_pages…`, `a2_12_escalation_spiral_staircase`) ⇒ đổi thành `a2_10d` / `a2_10e` (tiếp nối `a2_10b`, `a2_10c` của cùng nhóm element 2.05) và đổi tên file + sửa shard provenance.

**Ngoài ra:** viết lại prompt `a2_07b` — bỏ "smartphone screens" (màn hình là cơ hội vẽ chữ, bài học T37–39) → hàng bóng người giơ tay từ chối, một bóng tách ra phía trước; **xoá file cũ và sinh lại cùng tên**. 2 ảnh mới viết prompt theo đúng chuẩn chống chữ (bề mặt trơn, không vật mang chữ).

**Rà phủ câu sau khi vá:** `242/242 câu có ảnh` · 0 job thiếu metadata · 0 câu bị nhiều ảnh · 0 job không gắc được câu nào.

### XII.3. Kho ảnh sau đợt này (đo lại 30/11/2026 10:30)

| Vùng | Số lượng | Ghi chú |
|---|---:|---|
| `assets/bg/` gốc | **4.995 file** | +373 so với đo 27/11 (4.622) |
| `assets/bg/_raw/` | 590 file | ảnh gốc Tập 01–09 chưa đổi tên |
| `assets/bg/outputs/` | 150 PNG | toàn `t15_*` |
| `assets/bg/_gemini_backup/` | 3 PNG | — |
| **Tổng toàn kho** | **5.738 file** | +373 so với 27/11 (5.365) |
| `provenance.json` | **7.711 dòng** | +633 so với 27/11 (7.078) |
| **Tập đủ ảnh (tên chuẩn)** | **30/69 tập** | T10–T34, T36, T38–T41 (gồm T31, T32, T33, T34) |
| **Còn thiếu (tên chuẩn)** | **4.479 ảnh / 34 tập** | trong đó 400 ảnh của T02–T06/T08/T09 là ảnh cũ tên không chuẩn ⇒ **thực cần sinh mới 4.079 ảnh / 27 tập** |

### XII.4. Ghi chú vận hành

- **Backup trong `.work/_cu/` bị dọn mất** trong đêm 27/11 (chỉ còn 2 file) ⇒ 2 file backup `bg_jobs_tap31/32_*_before_rewrite.json` không còn. Bản sao còn nằm trong script `.work/_rewrite_prompts_t31_32.py` (99 prompt đã viết lại) và `.work/_cu_20261130/` cho các lần vá 30/11. **Nên sao lưu ra thư mục riêng, không dồn tất cả vào `_cu/`.**
- **Đổi tên ảnh = phải sửa cả shard provenance** (`.work/_prov_shard_tXX.json`), nếu không sẽ còn dòng trỏ tới file không tồn tại.
- Media ảnh nền **không commit** git (L10).
"""


def build(text: str) -> str:
    out = text
    if OLD_HEAD in out:
        out = out.replace(OLD_HEAD, NEW_HEAD, 1)
    if OLD_STOCK in out:
        out = out.replace(OLD_STOCK, NEW_STOCK, 1)
    if "## XII." not in out:
        out = out.rstrip("\n") + "\n" + SECTION
    return out


def main():
    BAK.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(REPORT, BAK)
    print("backup:", BAK.name)

    for attempt in range(1, 6):
        before = REPORT.stat().st_mtime
        text = REPORT.read_text(encoding="utf-8")
        new = build(text)
        time.sleep(0.3)
        if REPORT.stat().st_mtime != before:
            print(f"  file bi doi trong luc lam -> thu lai lan {attempt}")
            continue
        REPORT.write_text(new, encoding="utf-8", newline="\n")
        COPY.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPORT, COPY)
        print(f"da cap nhat: {REPORT.name} ({len(new.splitlines())} dong)")
        print(f"ban sao:     {COPY.relative_to(ROOT)}")
        return
    raise SystemExit("Khong ghi duoc - file bi doi lien tuc.")


if __name__ == "__main__":
    main()
