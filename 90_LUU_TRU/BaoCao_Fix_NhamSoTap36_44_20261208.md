# BÁO CÁO SỬA LỖI NHẦM SỐ TẬP 36 ↔ 44 — 08/12/2026

**Người thực hiện:** MCode (theo yêu cầu người dùng: *"Sửa cả 4 tàn dư"*)
**Phạm vi:** Series 1 — `01_KICH_BAN/Ho_So_Toi_Pham/` (hồ sơ vụ án) + `.work/` (runtime) + `02_SAN_XUAT/Ho_So_Toi_Pham/`
**Bản sao lưu trước khi sửa (L5):** `.work/_cu/fix_ep36_44_20261208/` — 30 mục (file + thư mục), giữ nguyên đường dẫn tương đối.

---

## 1. Tóm tắt

Có **lỗi nhầm số thật**: hồ sơ **Kip Kinkel** từng mang số **Tập 36**; sau khi kênh đánh số lại toàn bộ
(23/11/2026) nó thành **Tập 44**, còn **Quái Vật Florence** (cũ là Tập 41) mới chiếm số **36**.
Kịch bản trong `01_KICH_BAN/` **đã đúng** từ lần đánh số lại, nhưng **tầng runtime (`.work/`) và hồ sơ sản xuất
vẫn mang số cũ** ⇒ nếu chạy pipeline cho `AE_EP=36` thì lấy **giọng Kinkel + ảnh Florence**.

Lượt này đã dọn hết 4 nhóm tàn dư đã báo + 5 nhóm phát hiện thêm trong quá trình kiểm tra.

---

## 2. Nguyên nhân gốc (bằng chứng git)

| Mốc | Bằng chứng |
|---|---|
| Trước 23/11/2026 (cấu trúc phẳng `01_KICH_BAN/TapNN/`) | `git show d2a68121^:01_KICH_BAN/Tap36/kichban_tap36_19112026.md` → *"KỊCH BẢN CHI TIẾT **TẬP 36**: HỒ SƠ **KIP KINKEL**"* · `git show d2a68121^:02_SAN_XUAT/Tap36/mo_ta.txt` → *"TẬP 36: KIP KINKEL"* · `Tap44/mo_ta.txt` → *"TẬP 44: BÓNG MA HEILBRONN"* |
| Commit `d2a68121` (23/11/2026, "refactor(cau-truc)") | Đổi tên hàng loạt: **Kinkel 36 → 44**, **Florence 41 → 36**, **Heilbronn 44 → 61** (bản đồ đổi tên đọc bằng `git show --name-status --find-renames=50%`) |
| Hệ quả | `EPISODES` trong `.work/edition.py` có **khóa trùng `'36'`** (khối Kinkel bị khối Florence ghi đè) và **không có khóa `'44'`**; `.work/script_tap36*.json`, `acting_tap36.json`, `timeline_s_t36*`, `tts_manifest_t36*`, `audio_s_*_t36`, `higgs_payload_t36*` đều còn là **Kinkel** |

Số 36 ↔ 44 là **cặp hoán đổi**, không phải lỗi nhập nhầm đơn lẻ — nên phải quét **cả hai chiều**.

---

## 3. Trạng thái lệch đã phát hiện (trước khi sửa)

| # | Vị trí | Vấn đề | Rủi ro |
|---|---|---|---|
| 1 | `.work/edition.py` | `EPISODES` có **khóa trùng `'36'`** (Kinkel chết) · **thiếu khóa `'44'`** | `AE_EP=36` → Kinkel; `AE_EP=44` → `SystemExit` |
| 2 | `.work/script_tap36{,_EN,_JA}.json` + `acting_tap36.json` | Chứa **Kinkel** (240 câu) trong khi `bg_jobs_tap36.json`/`shot_map_tap36.json` là **Florence** | Giọng Kinkel + ảnh Florence |
| 3 | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap36/BaoCao_QC_Audio_Higgs_Tap36.md` | Báo cáo QC audio của **Kinkel** (240 câu VI/EN/JA) đặt nhầm ở `Tap36/` | Nhầm khi đọc hồ sơ |
| 4 | `01_KICH_BAN/Ho_So_Toi_Pham/Tap44/_cu/kichban_tap36*.md` | 4 file backup tên theo **số cũ 36** nhưng chứa Kinkel | Gây rối khi chọn file chuẩn |
| 5 | 6 bản dịch EN/JA/KO (Tap36 + Tap44) | Tiêu đề vẫn ghi số cũ: *"Episode 41"*, *"第41話"*, *"41화"* (Florence) · *"Episode 36"*, *"第36話"*, *"36화"* (Kinkel) | TTS/hiển thị ra số tập sai |
| 6 | `.work/_build_tap36.py`, `qc_whisper_utmos_t36.py`, `generate_higgs_prod_t36.py` | Script tạo Kinkel nhưng đặt tên `t36` | Chạy nhầm sẽ sinh ra số 36 |
| 7 | `.work/audio_s_*_t36/`, `timeline_s_*_t36`, `tts_manifest_*_t36`, `kaggle_higgs/higgs_payload_*_t36` | Toàn bộ artifact audio của **Kinkel** mang tên `t36` | Pipeline tập 44 không thấy audio đã làm |
| 8 | `.work/_parsed_Tap36.json` / `_parsed_Tap44.json` | Tên file **cũng** mang số cũ: `_parsed_Tap36` = Kinkel, `_parsed_Tap44` = **Heilbronn** (nay là Tập 61) | Nhầm khi tra cứu |
| 9 | `EPISODES["36"]` | Thiếu `title`, `act_titles`, `thumb`, `thumb_bg`, `hashtags` (khối mới viết thiếu) | Tập 36 không dựng được thumbnail/mô tả |

---

## 4. Đã sửa

### 4.1 `.work/edition.py`
- **Gỡ khối `'36'` chết** (Kinkel) và **dựng khóa `"44"`** đầy đủ cho Kinkel: `script`/`script_ja`/`script_ko`, `dir`/`dir_ja`,
  `plan`/`plan_ja`/`plan_ko`, `master`/`master_ja`, `srt`/`srt_ja`, `acting`/`acting_ja`/`acting_ko`, `sfx_sheet`,
  `title`, `case`, `act_titles`, `n1`/`n2`, `n_element`, `roles_en`/`roles_ja`, `sub_tags_en`/`sub_tags_ja`,
  `thumb` (`TIẾNG NÓI TRONG TÂM TRÍ` / `KIP KINKEL 1998`), `thumb_bg` (`t44_a1_26_...`), `hashtags`, `bed`, `mux_af`.
- **`"36"` (Florence)**: sửa tên plan theo ngôn ngữ cho đúng file thật (`Production_Plan_Tap36_EN/JA/KO.md` — trước đó trỏ `KeHoach_Video_Tap36_EN.md` **không tồn tại**), thêm `script_ja`/`script_ko`/`dir_ja`/`plan_ja`/`plan_ko`/`acting_ja`/`acting_ko`, bổ sung `title`, `act_titles` (5 hồi lấy từ kịch bản), `thumb`, `thumb_bg` (`t36_a1_33_...`), `hashtags`, `combo`/`inset`/`bg2`/`flag_hold_shots`/`route_pins`/`need`.
- Nhánh KO: `EP["plan"]`/`EP["acting"]` nay tôn trọng `plan_ko`/`acting_ko` nếu có (mặc định cũ giữ nguyên ⇒ **không đổi hành vi tập khác**).

### 4.2 `.work/` — kịch bản & diễn xuất
| File | Nội dung mới | Số câu (đo bằng `parse_kichban.py`) |
|---|---|---|
| `script_tap36.json` / `_EN` / `_JA` / `_KO` | **Quái Vật Florence** | 237 / 201 / 215 / 62 |
| `script_tap44.json` / `_EN` / `_JA` / `_KO` | **Kip Kinkel** | 240 / 240 / 240 / 62 |
| `acting_tap36{,_EN,_JA,_KO}.json` | Florence — map cảm xúc viết mới | 237 / 201 / 215 / 62 |
| `acting_tap44{,_EN,_JA,_KO}.json` | Kinkel — giữ nguyên map cảm xúc cũ (chuyển từ `make_acting_tap36.py`) | 240 / 240 / 240 / 62 |

`make_acting_tap36.py` (Florence) và `make_acting_tap44.py` (Kinkel) nay nhận tham số ngôn ngữ:
`py -3 .work/make_acting_tap44.py _EN` → `acting_tap44_EN.json`.

### 4.3 Đổi tên artifact Kinkel `t36` → `t44` (19 mục)
`audio_s_t36` → `audio_s_t44` · `audio_s_EN_t36` → `_EN_t44` · `audio_s_JA_t36` → `_JA_t44` ·
`audio_s_higgs_t36` → `_higgs_t44` (+ `_EN_`, `_JA_`) · `timeline_s_t36.json` → `timeline_s_t44.json` (+ EN/JA) ·
`tts_manifest_t36.json` → `tts_manifest_t44.json` (+ EN/JA) · `kaggle_higgs/higgs_payload_t36.json` → `_t44.json` (+ EN/JA) ·
`_build_tap36.py` → `_build_tap44.py` · `qc_whisper_utmos_t36.py` → `_qc_whisper_utmos_t44.py` ·
`generate_higgs_prod_t36.py` → `_generate_higgs_prod_t44.py` — **kèm sửa đường dẫn bên trong** (9 file được cập nhật nội dung).
`_parsed_Tap36.json` (Kinkel) → `_parsed_Tap44.json`; `_parsed_Tap44.json` (Heilbronn) → `_parsed_Tap61.json`.

Tên mới **đúng quy ước** của `edition.py`: `SUF = "_t{EPN}"` ⇒ `ED.w("audio_s")` = `audio_s_t44`, `ED.w("timeline_s.json")` = `timeline_s_t44.json`.

### 4.4 Hồ sơ sản xuất
- `02_SAN_XUAT/Ho_So_Toi_Pham/Tap36/BaoCao_QC_Audio_Higgs_Tap36.md` → `.../Tap44/BaoCao_QC_Audio_Higgs_Tap44.md`
  (thêm ghi chú đánh số ngay đầu file).
- `01_KICH_BAN/Ho_So_Toi_Pham/Tap44/_cu/`: 4 file `kichban_tap36*.md` → `kichban_tap44_cu*.md`
  (giữ hậu tố `_cu` để **không bị script quét kịch bản chuẩn** nhầm vào — đúng quy ước loại hậu tố của báo cáo đối chiếu 30/11/2026) + thêm `README.md` giải thích nguồn gốc.
- 6 bản dịch EN/JA/KO: sửa số tập trong tiêu đề (41 → 36; 36 → 44).

---

## 5. Số đo kiểm chứng

| Kiểm tra | Lệnh / cách | Kết quả |
|---|---|---|
| Khóa trùng `EPISODES` | `ast.parse(.work/edition.py)` | 46 khóa · trùng: chỉ còn `{'34': 2}` (xem §7) · có `36` ✔ có `44` ✔ |
| Import cấu hình | `AE_EP={36,44} AE_LANG={vi,en,ja} py -3 .work/edition.py` | 6/6 **OK**, đường dẫn script/plan/acting đúng |
| Số câu kịch bản | `py -3 .work/parse_kichban.py` (ghi ra `/tmp`) | Tap36 = **237** · Tap44 = **240** — khớp `BaoCao_ThongKe_ChiTiet_68_Tap_VuAn.md` |
| Cổng H27 (mapping ảnh) | `py -3 .work/qc_bg_mapping.py 36` | **ĐẠT** — M1 sai 0/157 · M5 chưa phủ 0/237 · M4 157/157 prompt riêng |
| Cổng H27 | `py -3 .work/qc_bg_mapping.py 44` | **ĐẠT** — M1 sai 0/231 · M5 chưa phủ 0/240 · M4 231/231 prompt riêng |
| Quét lệch toàn repo | quét `t36`/`tap36`/`t44`/`tap44` × nội dung Kinkel/Florence | **0 file lệch** (ngoài thư mục sao lưu `_cu/fix_ep36_44_20261208/` và 2 file vừa ghi chú lịch sử) |
| Báo cáo QC audio | đối chiếu 27 mã câu trong báo cáo với script | **27/27** thuộc kịch bản Kinkel, 0 mã lạ ⇒ xác nhận là báo cáo của Tập 44 |

---

## 6. Đường dẫn bản sao lưu (L5)

`.work/_cu/fix_ep36_44_20261208/` — 30 mục gồm: `.work/edition.py`, `script_tap36*.json`, `acting_tap36.json`,
`make_acting_tap36.py`, `_build_tap36.py`, `_parsed_Tap36.json`, `_parsed_Tap44.json`, `timeline_s_*_t36.json`,
`tts_manifest_*_t36.json`, `qc_whisper_utmos_t36.py`, `generate_higgs_prod_t36.py`, `audio_s_*_t36/`,
`kaggle_higgs/higgs_payload_*_t36.json`, báo cáo QC audio, 4 file `_cu/` của Tap44.

---

## 7. Việc còn lại (chưa sửa — nằm ngoài phạm vi đã duyệt)

1. **`EPISODES` còn khóa trùng `'34'`**: khối cũ (Nguyễn Đức Nghĩa, số cũ 34 → nay 37) bị khối mới (Ted Kaczynski) ghi đè ⇒ **vô hại về hành vi** (Python lấy khối sau, đúng số mới) nhưng là bẫy giống hệt lỗi 36. Cần gỡ khối cũ.
2. **`sfx_tap36.json` và `sfx_tap44.json` chưa tồn tại** (cả hai tập đều thiếu bảng SFX) ⇒ bước 6 dựng audio sẽ dừng.
3. **Bản EN/JA của Tập 36 (Florence) ngắn hơn bản VN**: EN 201 câu, JA 215 câu so với VN 237 câu (mã câu EN ⊂ VN). Cần dịch bổ sung nếu muốn 3 ngôn ngữ khớp nhau.
4. **Bản KO của cả hai tập mới chỉ 62 câu** và `cast_ko` chưa khai ⇒ `AE_LANG=ko` dừng ở cổng chọn giọng (G8–G10) — **giống hệt tập 43**, không phải lỗi mới.
5. **Thư mục `assets/bg/` không tồn tại trên máy này** ⇒ chưa sinh/kiểm được ảnh nền cho Tập 36 (157) và Tập 44 (231); báo cáo thống kê ghi Tập 44 đã đủ 231/231 (02/12/2026).
6. `_build_tap44.py` **ghi đè** `01_KICH_BAN/.../Tap44/kichban_tap44_19112026.md` + `_EN` + `_JA` khi chạy (dựng lại từ module `_act1…_act5`) ⇒ chạy nó sẽ **xoá** các bản sửa tay sau đó, kể cả bản sửa số tập 36 → 44 vừa làm.

---

## 8. Ghi chu vào `AGENTS.md`

Đã bổ sung vào cột *"lỗi đã gặp"* của luật **H27** (08/12/2026): bài học *"đổi số tập ⇒ phải quét TÊN FILE theo số cũ trong `.work/` + `EPISODES` (khóa trùng) + số tập viết BÊN TRONG bản dịch; cổng QC không bắt được loại lỗi này"*.

**Không commit** (chưa được yêu cầu). Repo vốn đã có sẵn một số thay đổi chưa commit từ các lượt trước (Tap 42/43, Tap 12/13, Tap 35/39, `provenance.json`) — không thuộc lượt này.
