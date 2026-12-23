# PRODUCTION PLAN EPISODE 43 (JA)

Case: Suzane von Richthofen (Brazil, 2002)
Standard: Amber Eyes 4-Language Pipeline
Status: Script Ready → Audio Produced → Video Rendered (18/12/2026).

---

## B4. Số đo kiểm soát chất lượng AUDIO — Higgs Audio v3 (Tiếng Nhật) — 2026-12-08

| Mục | Số đo | Tiêu chuẩn | Kết quả |
|---|---|---|---|
| Số câu thoại | 240 | — | — |
| Thời lượng master | 2258.8 s (~37.6 phút) | — | — |
| Integrated loudness | **-16.2 LUFS** | −16 ± 1 LUFS | ĐẠT |
| True peak | **-1.7 dBFS** | ≤ −1,5 dBFS | ĐẠT |
| LRA | 4.2 LU | — | — |
| Nhịp nghỉ (A13) | trung vị **0.65 s** · < 0,40 s: **0%** | ≥ 0,60 s · ≤ 25% | ĐẠT |
| Tách bạch vai (G9) | 28/28 cặp vai liền kề (12 cặp cùng giới) | ≥ 4,0 nửa cung | ĐẠT |
| Mất giọng trong câu (M3b) | 240 câu · {'OK': 212, 'NGHE': 27, 'TRIM': 0, 'TRIMMED': 0, 'REGEN': 1} · tốc độ nói (từ/s): C 0.30, D 0.32, H 0.35, N1 0.35, N2 0.34 | 0 REGEN, 0 TRIM | TRƯỢT |
| CER (Whisper Base) | median **10.87%** · mean 11.13% · max 33.8% | EN > 2% · VI/JA > 15% kích hoạt take | — |
| UTMOSv2 MOS | TB **3.01 / 5,0** (min 2.09 · max 3.96) | ≥ 3,0 | ĐẠT |
| F0 trung vị theo vai | {'H': 123.1, 'N1': 208.7, 'D': 85.0, 'C': 226.4, 'N2': 279.9} | đo trên bản đọc | — |

**Thành phẩm:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/xuat_ban/Tap43_JA_master.mp3` + `.wav` + `Tap43_JA.srt`
**Báo cáo nghe:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap43_JA/xuat_ban/CanNghe_Tap43_JA_higgs.md`

> **Cập nhật 18/12/2026:** master được trộn lại (timeline dựng lại từ SRT) — bản đo mới: **2262,230 s · −16,0 LUFS · TP −1,5 dBTP · sample peak −1,4997 dBFS · LRA 4,2 LU** (bảng trên là số đo của lần trộn 08/12).

---

## B5. Dựng video (JA) — 18/12/2026

| Quyết định | Nội dung |
|---|---|
| Timeline | `timeline_s_JA_t43.json` cũ lệch master 3,40 s ⇒ dựng lại từ SRT (`.work/_t43_rebuild_timeline_from_srt.py`) ⇒ `total = 2262,230 s`, khớp master **0,000 s** (T20). |
| Hình ảnh | Cùng bảng shot `Bang_Shot_Anh_Tap43.md` (H28), bảng shot riêng `.work/shots_JA_t43.json` (160 shot = 159 + thẻ kết). Cổng `map_shot_anh.py --check 43` · `qc_bg_mapping.py 43` · `qc_bg_usage.py` → **ĐẠT**. |
| Renderer | `.work/_build_video3_split.py` (bản sao — không sửa `build_video3.py` dùng chung, L9), `AE_PIPE_BUF=1048576`, `AE_ENC_THREADS=2`. |
| Intro | `intro_kenh_JA_t43.mov` — **sinh lại 18/12/2026** bằng `.work/make_intro.py` (AE_LANG=ja, AE_EP=43) sau khi sửa lỗi font nhãn. Thông số giữ nguyên: 1920×1080@30, 672 khung, 22,400 s, chỉ hình; SHA-256 mới `b445ff0b8a62ba22…` (bản cũ `1104025b2eb5c779…`). Kiểm chứng: generator tái tạo **trùng byte** asset cũ (SHA `1104025b…`) ⇒ thay đổi chỉ do bản vá font; so khung bản mới vs bản cũ: 121 khung đầu (0–4,03 s) giống hệt, 551 khung sau khác **chỉ ở vùng nhãn 2 thẻ cảnh báo** (PSNR thấp nhất 40,24 dB). Thẻ cảnh báo đúng ngôn ngữ ở khung 2/6/10/14 s; 21,0 s intro đã mờ sang nền hình đầu tiên. |
| ✅ Lỗi font nhãn intro JA (đã sửa 18/12/2026) | Trước đây nhãn đỏ trên thẻ cảnh báo intro JA hiện thành **ô vuông**: `.work/make_intro.py` vẽ nhãn bằng Consolas (không có glyph CJK). Đã sửa `.work/make_intro.py` (chọn font theo script của nhãn: Latin → Consolas như cũ, CJK/Hangul → Yu Gothic Bold) và **sinh lại cả 14 asset** `assets/brand/intro_kenh_JA_t*.mov` (t16→t43, SHA-256 mới giống nhau `b445ff0b…`). VI/EN **không đổi** — kiểm hồi quy Tập 01: intro VI sinh bằng code mới vs code cũ trùng byte. Video Tập 43 JA đã dựng lại đoạn đầu 0–226,24 s (10 part mới) rồi nối với 9 part cũ — tổng 67.866 khung / 2262,200 s không đổi. **Phạm vi đã chốt 18/12/2026: chỉ Tập 43 dựng lại**; các tập JA đã đăng (t16→t41) **giữ nguyên video cũ** (ô vuông chỉ ở 17 s đầu) — không dựng lại để không đụng thành phẩm đã phát hành; asset đã sửa nên tập JA sau sẽ tự có nhãn đúng. |
| Thẻ kết | T2 (H12/T5): "事件ファイル · 終結" / "第43話" trên nền `t43_a5_29_closed_dossier_amber_eyes_closing_card`. |
| Limiter | `alimiter=limit=0.63:attack=5:release=50:level=disabled:latency=1` (A7/A11 #114/#147). |
| Cổng sóng H24 / intro A17 | `qc_wave_gate.py` **ĐẠT** · `qc_intro_gate.py` **ĐẠT** (LSQ 0,832 · share 99,7 % · corr 0,999 · −16,2 dBFS). |
| Mô tả JA | **Viết lại 19/12/2026 theo mẫu Tập 37**: tiêu đề 56 ký tự (< 100), tổng 2.981 ký tự (< 5000), mốc chapter đo thật (00:23 / 07:19 / 16:13 / 23:31 / 31:28), khối 📚 参考資料・出典 **đã kiểm chứng** + dòng credit Higgs — không còn `[未確認]`, **không bịa nguồn** (L2/T13/T15). Chi tiết ở mục B7. |

## B6. Số đo file thành phẩm (18/12/2026)

| Ngôn ngữ | Thời lượng MP4 | `timeline.total` | Lệch | LUFS | True peak | Sample peak | Dung lượng |
|---|---|---|---|---|---|---|---|
| Tiếng Việt | 2058.000 s (34:18) | 2058.010 s | -0.010 s | -16.0 LUFS | -1.8 dBTP | -1.828451 dBFS | 777.3 MB |
| Tiếng Anh | 1991.900 s (33:12) | 1991.930 s | -0.030 s | -16.1 LUFS | -3.6 dBTP | -3.624011 dBFS | 752.6 MB |
| Tiếng Nhật | 2262.200 s (37:42) | 2262.230 s | -0.030 s | -16.0 LUFS | -3.5 dBTP | -3.54425 dBFS | 856.0 MB |

Cấu hình: 1920×1080 @ 30 fps · H.264 (`libopenh264`, 3000 k) · AAC 192 k stereo · `+faststart` · limiter `alimiter … :latency=1` khi ghép.
Mốc chapter trong mô tả lấy từ câu thoại đầu tiên của từng hồi (`package.act_start_times`).

## B7. Viết lại mô tả YouTube theo mẫu Tập 37 (19/12/2026)

**Quyết định:** mô tả Tập 43 (VI/EN/JA) viết lại theo khuôn mẫu Tập 37 — 2 đoạn dẫn chuyện
+ danh sách 10 chỉ dấu tâm lý & hành vi + mốc chương đo thật + khối ⚠️ (LƯU Ý / DISCLAIMER /
ご注意) + khối 📚 nguồn đã kiểm chứng + dòng credit Higgs + dòng hashtag.
**Ràng buộc mới do người dùng đặt (19/12/2026):** tiêu đề **< 100 ký tự**, tổng nội dung mô tả
**< 5000 ký tự** (giới hạn YouTube — T13/T15).

| Ngôn ngữ | File phát hành | Tiêu đề | Ký tự tiêu đề | Tổng ký tự | Mốc chapter |
|---|---|---|---|---|---|
| Tiếng Việt | `Tap43/mo_ta.txt` | Tập 43: Hồ Sơ Suzane von Richthofen — Màn Kịch Đẫm Nước Mắt & Chiếc Mặt Nạ Hối Hận \| Amber eyes | 95 | 4.978 | 00:00 / 00:23 / 07:12 / 14:43 / 21:09 / 28:29 |
| Tiếng Anh | `Tap43_EN/description_EN.txt` | Ep. 43: The Patricide of São Paulo — Suzane von Richthofen & the Mask of Remorse \| Amber eyes | 93 | 4.931 | 00:00 / 00:23 / 06:37 / 14:26 / 21:01 / 28:00 |
| Tiếng Nhật | `Tap43_JA/description_JA.txt` | 第43話：スザンヌ・フォン・リヒトホーフェン — サンパウロ豪邸の尊属殺人と後悔の仮面 \| Amber eyes | 56 | 2.981 | 00:00 / 00:23 / 07:19 / 16:13 / 23:31 / 31:28 |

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
