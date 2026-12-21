#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ghi quyết định viết lại mô tả Tập 43 vào hồ sơ 3 ngôn ngữ (L6)."""
from pathlib import Path

ROOT = Path(r"D:/TEST/Gax/amber-eyes")
EP = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham"

B7 = """
## B7. Viết lại mô tả YouTube theo mẫu Tập 37 (19/12/2026)

**Quyết định:** mô tả Tập 43 (VI/EN/JA) viết lại theo khuôn mẫu Tập 37 — 2 đoạn dẫn chuyện
+ danh sách 10 chỉ dấu tâm lý & hành vi + mốc chương đo thật + khối ⚠️ (LƯU Ý / DISCLAIMER /
ご注意) + khối 📚 nguồn đã kiểm chứng + dòng credit Higgs + dòng hashtag.
**Ràng buộc mới do người dùng đặt (19/12/2026):** tiêu đề **< 100 ký tự**, tổng nội dung mô tả
**< 5000 ký tự** (giới hạn YouTube — T13/T15).

| Ngôn ngữ | File phát hành | Tiêu đề | Ký tự tiêu đề | Tổng ký tự | Mốc chapter |
|---|---|---|---|---|---|
| Tiếng Việt | `Tap43/mo_ta.txt` | Tập 43: Hồ Sơ Suzane von Richthofen — Màn Kịch Đẫm Nước Mắt & Chiếc Mặt Nạ Hối Hận \\| Amber eyes | 95 | 4.978 | 00:00 / 00:23 / 07:12 / 14:43 / 21:09 / 28:29 |
| Tiếng Anh | `Tap43_EN/description_EN.txt` | Ep. 43: The Patricide of São Paulo — Suzane von Richthofen & the Mask of Remorse \\| Amber eyes | 93 | 4.931 | 00:00 / 00:23 / 06:37 / 14:26 / 21:01 / 28:00 |
| Tiếng Nhật | `Tap43_JA/description_JA.txt` | 第43話：スザンヌ・フォン・リヒトホーフェン — サンパウロ豪邸の尊属殺人と後悔の仮面 \\| Amber eyes | 56 | 2.981 | 00:00 / 00:23 / 07:19 / 16:13 / 23:31 / 31:28 |

**Cách sinh (T10 — mô tả là file SINH RA, không sửa tay):**
mô tả được sinh bằng `.work/package.py` (`description()` / `description_en()` / `description_ja()`)
từ cấu hình `EPISODES['43']` trong `.work/edition.py` + các file nguồn của tập. Muốn đổi mô tả
lần sau ⇒ sửa `edition.py` (title / summary_vn / summary_ja / roles_line / voice_credit /
hashtags / hashtags_ja) và các file nguồn, rồi chạy lại generator (KHÔNG `--mux`).

**Nguồn tham khảo (L2 — không bịa nguồn):** 4 nguồn công khai đã **mở và đối chiếu thật**
ngày 19/12/2026 + đường dây 111 của kênh:
Wikipedia (Richthofen case) · BBC News 23/7/2006 · Taipei Times/AP 24/7/2006 ·
The Age/Telegraph 25/7/2006 · Tổng đài 111. Bảng đối chiếu dữ kiện ↔ nguồn đầy đủ nằm ở
`nguon_tham_khao.md` / `nguon_tham_khao_EN.md` / `nguon_tham_khao_JA.md`; khối nguồn rút gọn
(1 dòng tên nguồn + URL) nằm ở `nguon_mo_ta.txt` / `nguon_mo_ta_JA.txt` / `CHU_CO_DINH_EN.md`.

**Cổng kiểm (đã chạy 19/12/2026):** tổng ký tự < 5000 · tiêu đề < 100 · không còn placeholder
(`[CHƯA CÓ]` / `[PENDING]` / `[未確認]`) · số nguồn trong mô tả = số dòng ✅ trong bảng đối chiếu ·
mốc chapter khớp timeline đo thật · EOL CRLF giữ nguyên.

**Bản vá script dùng chung (L9 — đã kiểm hồi quy Tập 01):**
1. `package.py::description_en()` — nếu `CHU_CO_DINH_EN.md` đã soạn khối 📚 SOURCES có nguồn thật
   thì **giữ nguyên** (trước đây luôn ghi đè bằng danh sách link trần từ `verified_links()`).
2. `package.py::description_ja()` — thêm hook `voice_credit` (dòng credit Higgs đặt ngay trước
   hashtag); chỉ chạy khi tập khai khoá `voice_credit` ⇒ Tập 01 không đổi.
**Hồi quy Tập 01: ĐẠT** — mô tả sinh ra trước và sau khi vá **trùng byte** cả 3 ngôn ngữ
(VI `6CF53257…` · EN `014D0817…` · JA `6368C739…`).

**Sao lưu bản gốc (L5):** `.work/_cu/t43_desc_20261219_0210/` (mô tả + bảng nguồn + `edition.py`
+ `package.py` + `provenance.json` trước khi sửa).
"""


def patch(path, pairs, append):
    raw = path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    txt = raw.decode("utf-8-sig")
    for old, new in pairs:
        c = txt.count(old)
        if c != 1:
            raise SystemExit(f"{path.name}: mẫu khớp {c} lần — {old[:60]!r}")
        txt = txt.replace(old, new, 1)
    txt = txt.rstrip("\n") + "\n" + append
    out = txt.replace("\n", "\r\n").encode("utf-8")
    if bom:
        out = b"\xef\xbb\xbf" + out
    path.write_bytes(out)
    print(f"  {path.name}: cập nhật · CRLF={out.count(b'\r\n')} LF={out.count(b'\n')-out.count(b'\r\n')}")


print("Hồ sơ Tập 43:")
patch(EP / "Tap43" / "KeHoach_Video_Tap43.md",
      [("| Mô tả | `mo_ta.txt`: mốc chapter đo thật + mục nguồn để `[CHƯA CÓ]`; bản EN/JA viết mới (đúng tập 43, mốc chapter đo thật) với mục nguồn `[PENDING]` — **không bịa nguồn** (L2 · T13 · T15). |",
        "| Mô tả | **Viết lại 19/12/2026 theo mẫu Tập 37** (VI/EN/JA): tiêu đề < 100 ký tự, tổng nội dung < 5000 ký tự, mốc chapter đo thật, khối nguồn **đã kiểm chứng** (4 nguồn công khai mở và đối chiếu thật + đường dây 111) — không còn placeholder, **không bịa nguồn** (L2 · T13 · T15). Chi tiết ở mục B7. |")],
      B7)

patch(EP / "Tap43_EN" / "Production_Plan_Tap43_EN.md",
      [("| Mô tả EN | `description_EN.txt` viết mới: tiêu đề đúng Tập 43, mốc chapter đo thật (00:23 / 06:37 / 14:26 / 21:01 / 28:00), mục nguồn `[PENDING]` — **không bịa nguồn** (L2/T13/T15). |",
        "| Mô tả EN | **Viết lại 19/12/2026 theo mẫu Tập 37**: tiêu đề 93 ký tự (< 100), tổng 4.931 ký tự (< 5000), mốc chapter đo thật (00:23 / 06:37 / 14:26 / 21:01 / 28:00), khối 📚 SOURCES **đã kiểm chứng** (Wikipedia · BBC · Taipei Times/AP · The Age/Telegraph · 111) — không còn `[PENDING]`, **không bịa nguồn** (L2/T13/T15). Chi tiết ở mục B7. |")],
      B7)

patch(EP / "Tap43_JA" / "Production_Plan_Tap43_JA.md",
      [("| Mô tả JA | `description_JA.txt` viết mới: tiêu đề đúng 第43話, mốc chapter đo thật (00:23 / 07:19 / 16:13 / 23:31 / 31:28), mục nguồn `[未確認]` — **không bịa nguồn** (L2/T13/T15). |",
        "| Mô tả JA | **Viết lại 19/12/2026 theo mẫu Tập 37**: tiêu đề 56 ký tự (< 100), tổng 2.981 ký tự (< 5000), mốc chapter đo thật (00:23 / 07:19 / 16:13 / 23:31 / 31:28), khối 📚 参考資料・出典 **đã kiểm chứng** + dòng credit Higgs — không còn `[未確認]`, **không bịa nguồn** (L2/T13/T15). Chi tiết ở mục B7. |")],
      B7)

print("xong")
