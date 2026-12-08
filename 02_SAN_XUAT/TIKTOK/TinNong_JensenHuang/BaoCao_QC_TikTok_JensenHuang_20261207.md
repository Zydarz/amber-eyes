# BÁO CÁO QC — 8 CLIP TIKTOK "TIN NÓNG · JENSEN HUANG" (9:16, VI/EN/JA)

*Ngày dựng: 07/12/2026 · Thư mục: `02_SAN_XUAT/TIKTOK/TinNong_JensenHuang/`*
*Script: `.work/_build_tk_jh.py` (audio + video) · `.work/_qc_tk_jh_audio.py` (cổng âm thanh) · `.work/_qc_tk_jh_voice.py` (A14) · `.work/_qc_tk_jh_shots.py` (H28) · `.work/_qc_tk_jh_video.py` (cổng video) · `.work/_qc_tk_jh_asr.py` (nội dung) · `.work/_jh_tk_caption.py` (caption)*

---

## 1. Tóm tắt

| Hạng mục | Kết quả |
|---|---|
| Ảnh nền dọc 9:16 | **64/64** đủ · 100 % đúng 1080×1920 · 0 thiếu · 0 thừa |
| WAV TTS nguồn | **85/85 câu × 3 ngôn ngữ = 255** đủ (khớp 100 % kịch bản) |
| Master audio | **24/24** (8 clip × 3 ngôn ngữ) · cổng âm thanh **24/24 ĐẠT** |
| Bảng shot ↔ ảnh | **100 % câu được phủ** · 0 câu trùng · 0 ảnh thiếu (H28) |
| Caption + mô tả dài | **24/24** (8 clip × 3 ngôn ngữ) · caption 199–445 ký tự (≤ 2.200) |
| Video 9:16 | **24/24 ĐẠT** — 1080×1920 · 30/1 · \|v−a\| ≤ 0,017 s · lỗi decode = 0 · TP −4,25…−4,49 (dựng bằng `.work/_build_tk_jh.py` — ảnh nền + camera + logo H29, không chèn chữ) |
| Logo kênh H29 | **CÓ** trên khung, đúng vị trí 9:16 (chứng minh bằng so pixel) |
| H26 — ảnh nền sạch chữ | Quét toàn bộ 64 ảnh → **5 ảnh vi phạm đã sinh lại** (điểm "chữ hàng" 124/158/110/6 → **0,0**) → 12 video dựng lại, xác minh **15/15** dùng đúng nền mới |
| Audit tổng hợp cuối | **0 vấn đề** (`.work/_jh_audit_tk.py` + `_jh_final_img_check.py` + `_jh_caption_check.py` + `_qc_tk_jh_video.py`) |

---

## 2. Ảnh nền dọc 9:16 — ĐẠT

| Chỉ số | Kết quả |
|---|---|
| Số nền dùng trong bảng shot | 64 |
| File `assets/bg/jhtk_*.png` | 64 |
| Thiếu file / thừa file | **0 / 0** |
| Đúng 1080×1920 | **64/64** |
| Ảnh lặp ở 2 vị trí | 0 |
| `provenance.json` | **64 dòng** cho `jhtk_*`, đủ trường: công cụ · ngày · prompt · điều khoản |

Nguồn ảnh: Cloudflare Workers AI `@cf/black-forest-labs/flux-1-schnell` (đúng luật dự án: nền mới chỉ dùng Cloudflare FLUX, không Kaggle).

### 2.1 H26 — quét chữ giả: **5 nền vi phạm đã sinh lại**

Soi mắt toàn bộ 64 nền (montage 4×4 cho cả nửa trên 0–55 % và nửa dưới 55–100 %, rồi zoom 3–6× từng vùng nghi ngờ) phát hiện **5 ảnh có ký tự giả** (AI vẽ chữ loạn, đọc được như ký tự Hán/ký tự Latin vỡ):

| Ảnh | Loại chữ giả | Shot dùng | Clip |
|---|---|---|---|
| `jhtk_tk4_02_singapore_datacenter` | hàng ký tự màu amber trên mặt tòa nhà (x 1018–1068, y ≈ 1056) | #2 | TK4 |
| `jhtk_tk2_01_penthouse_window` | hàng chữ giả trên mặt các cao ốc phía sau | #1–#2 (hook) | TK2 |
| `jhtk_tk3_01_three_boxes` | đoạn chữ giả trên tờ giấy giữa bàn | #1–#3 (hook) | TK3 |
| `jhtk_tk6_02_hourglass` | đoạn chữ giả trên tờ giấy dưới-trái bàn | #2 | TK6 |
| `jhtk_tk6_06_founders_workshop` | ký tự giả trên bảng điều khiển máy | #6 | TK6 |

**Cách sửa (áp dụng bài học FLUX.1-schnell: negation vô hiệu, phải bỏ từ kích hoạt chữ):**
1. Sao lưu bản cũ: `.work/_cu/jhtk_h26_20261207_1212/`.
2. Sửa prompt **ở nguồn** `.work/jh_bg_plan.py` (mục `OVERRIDE`) — bỏ các từ kích hoạt chữ (`glittering night city`, `Singapore skyline`, `desk` + giấy, `circuit boards`, `laptop screen`) và thay bằng mô tả bề mặt trơn (`blank`, `plain`, `empty`, `bokeh lights`).
3. Sinh lại bằng Cloudflare FLUX (`gen_images_cloudflare_jh.py --set tk --only ...`) — 5/5 OK, 36 s, quota còn.
4. Soi zoom lại từng ảnh mới: **0 ký tự giả**; `tk3_01` sinh lại 2 lần để có đúng **3 chiếc hộp tách biệt** (đúng lời dẫn "Một hộp là gia đình. Một hộp là công ty. Và một hộp khác, riêng tư.").
5. **Đo lại bằng detector "chữ hàng" (heuristic amber + connected component, ngưỡng ≥ 4 ký tự/hàng)** — điểm số của 5 ảnh trước → sau:

| Ảnh | Điểm chữ hàng TRƯỚC | Điểm SAU | Hạng trong 64 ảnh (sau) |
|---|---:|---:|---:|
| `jhtk_tk6_02_hourglass` | 158,0 | **0,0** | 35 |
| `jhtk_tk2_01_penthouse_window` | 124,0 | **0,0** | 60 |
| `jhtk_tk6_06_founders_workshop` | 110,0 | **0,0** | 33 |
| `jhtk_tk4_02_singapore_datacenter` | 6,0 | **0,0** | 50 |
| `jhtk_tk3_01_three_boxes` | 0,0 | **0,0** | 56 |

Cả 5 rơi khỏi **top-24** (trước đó 3 ảnh nằm trong 4 ảnh cao nhất). Detector này **không phải cổng** — nó chỉ lập danh sách nghi ngờ: 8 ảnh sạch vẫn bị chấm (cửa sổ 8 ô, hàng ban công, tường, mặt đồng hồ) ⇒ kết luận cuối cùng là **soi mắt**.
6. Dựng lại 12 video bị ảnh hưởng (TK2/TK3/TK4/TK6 × VI/EN/JA) — xem mục 7.

`provenance.json` của 5 ảnh này đã cập nhật prompt mới + ghi chú sinh lại.

**Còn lại của người dùng:** soi zoom 100 % các ảnh có màn hình/giấy tờ nhỏ (a4_13 workshop, a3_04 blueprints, a1_05, a5_13) — chữ rất nhỏ có thể sót ở mức montage. Đồng thời trường `kiem_tra_thuong_mai` trong `provenance.json` vẫn ghi **"chưa kiểm"** ⇒ cần đối chiếu điều khoản thương mại Cloudflare trước khi bật kiếm tiền (mục 9 AGENTS.md).

---

## 3. Âm thanh — CỔNG ĐẠT 24/24

Cổng: `I = −16 ± 1 LUFS` · `TP ≤ −1,5 dBFS` · `0 khoảng câm > 0,3 s @ −60 dB`.

| Ngôn ngữ | Clip | LUFS | TP (dBTP) | Câm > 0,3 s | Kết quả |
|---|---|---:|---:|---:|---|
| VI | TK1–TK8 | −16,0 | −4,45…−4,50 | 0 | ✅ 8/8 |
| EN | TK1–TK8 | −16,1 | −4,46…−4,48 | 0 | ✅ 8/8 |
| JA | TK1–TK8 | −16,0…−16,1 | −4,46…−4,48 | 0 | ✅ 8/8 |

**Tổng: 24/24 ĐẠT · 0 trượt.**

### 3.1 A14 — không mất giọng (đo RMS theo timeline)

Mọi câu trong 24 clip đều có giọng: **0 câu im** trên 1.898 câu đo được (255 câu × 3 ngôn ngữ × cửa sổ timeline).

| Ngôn ngữ | Câu/clip | Câu im | RMS thấp nhất | Ghi chú đuôi |
|---|---:|---:|---:|---|
| VI | 10–12 | 0 | −15,7 dB | TK1 đuôi 1,70 s |
| EN | 10–12 | 0 | −16,8 dB | sạch |
| JA | 10–12 | 0 | −16,9 dB | TK1 đuôi 1,55 s |

**Giải thích 2 cờ đuôi (vi/TK1, ja/TK1) — KHÔNG phải mất giọng:**
đo trực tiếp WAV nguồn cho thấy file `TK1.01_10.wav` (VI) có **0,37 s đuôi kỹ thuật số tuyệt đối** (−102 → −240 dBFS) do TTS cắt bỏ, còn `TK1.01_10.wav` (JA) có đuôi fade −56,7 → −57,9 dBFS. Master vẫn có BGM nền ở đó (−24…−59 dB), nên **không có khoảng câm > 0,3 s** (cổng âm thanh xác nhận 0). Câu cuối vẫn đủ 10 câu, RMS cao nhất ở câu hook. Đây là **hậu kỳ của file TTS, không phải mất nội dung**.

### 3.2 Nội dung — kiểm bằng ASR (cửa sổ 20,5 s, overlap 4 s)

Xem mục 6.

---

## 4. Bảng shot ↔ ảnh (H28) — ĐẠT

| Clip | Câu | Số shot | Ảnh dùng | Câu trùng | Câu thiếu | Ảnh thiếu |
|---|---|---:|---|---|---|---|
| TK1 | 1–10 | 10 | 6 | 0 | 0 | 0 |
| TK2 | 1–10 | 10 | 6 | 0 | 0 | 0 |
| TK3 | 1–10 | 10 | 6 | 0 | 0 | 0 |
| TK4 | 1–11 | 11 | 10 | 0 | 0 | 0 |
| TK5 | 1–10 | 10 | 7 | 0 | 0 | 0 |
| TK6 | 1–11 | 11 | 10 | 0 | 0 | 0 |
| TK7 | 1–12 | 12 | 9 | 0 | 0 | 0 |
| TK8 | 1–11 | 11 | 10 | 0 | 0 | 0 |

**79 shot · 64 nền · phủ 100 % câu ở cả 3 ngôn ngữ · 0 lỗi.**

---

## 5. Caption + mô tả dài — ĐẠT 24/24

Mỗi clip có 2 file trong thư mục ngôn ngữ:
- `Caption_TK{n}.txt` — phần dán + phần "ghi chú khi đăng" (sau `---`)
- `MoTa_Dai_TK{n}.txt` — mô tả dài cho ô Description

| Ngôn ngữ | Caption (ký tự, ≤ 2.200) | Mô tả dài (≤ 5.000, ≤ 4.000 của TikTok) | Hashtag | Nhãn AIGC trong phần dán |
|---|---|---|---|---|
| VI | 363–406 | 1.809–2.037 | 6 | ✅ |
| EN | 390–445 | 1.866–2.187 | 6 | ✅ |
| JA | 203–219 | 853–1.078 | 6 | ✅ |

- Nhãn AIGC nằm **trong phần dán** (trước dấu `---`) — tránh lỗi T23 đã gặp ở Tập 02.
- 6 hashtag mỗi file, có `#AmberEyes` + `#JensenHuang`.
- File JA: quét ký tự, **0 ký tự lẫn** (không Cyrillic/Greek/Hangul/Arabic, không chữ Trung).

**Kiểm tự động 24/24 (`.work/_jh_caption_check.py`) — 0 vấn đề:** mỗi file có đủ phần dán + khối "ghi chú khi đăng", nhãn AIGC trong phần dán, ≥ 4 hashtag (có `#AmberEyes`), phần dán ≤ 2.200 ký tự, mô tả dài ≤ 5.000 ký tự, và **thời lượng ghi trong caption khớp đúng `timeline.total`** (vd vi/TK1 = 59,7 s · en/TK1 = 56,8 s).

### 5.1 Viết lại 24 mô tả dài (07/12/2026) — ĐẠT

**Vấn đề tìm ra:** bản mô tả cũ dùng **CHUNG** một đoạn "VÌ SAO CHUYỆN NÀY ĐÁNG ĐỌC" + một khối "LƯU Ý" cho cả 8 clip ⇒ cả 8 clip đều bị ghi là *"ba chiếc hộp, một bí mật và mười một ngày"*, cả 8 clip đều nhắc cáo buộc tình báo (chỉ TK4 mới có) ⇒ 8 mô tả giống nhau, mất tin cậy.

**Đã viết lại 24/24 file** theo khung: hook → chủ đề → *VÌ SAO CHUYỆN NÀY ĐÁNG ĐỌC (riêng từng clip)* → *TRONG CLIP NÀY (4 ý riêng)* → *NGUỒN THAM KHẢO (riêng)* → *LƯU Ý (1 ghi chú riêng + 5 gạch đầu dòng chung)* → câu hỏi tương tác 👇 → CTA → hashtag. Dữ kiện lấy từ `Kichban_Clip_JensenHuang.md` (cột Nguồn) + `REVIEW_nguon_JensenHuang.md`.

| Kiểm tra | Kết quả |
|---|---|
| Số file viết lại | 24/24 (`MoTa_Dai_TK1..8.txt` × vi/en/ja) |
| Lỗi khi sinh (`.work/_jh_tk_desc.py`) | **0/24** |
| Độ dài | VI 1.809–2.037 · EN 1.866–2.187 · JA 853–1.078 (≤ 4.000 TikTok, ≤ 5.000 luật dự án) |
| Chữ Trung-chỉ trong 8 file JA | **0** (đối chiếu bộ `CN2JP` lấy từ corpus thực tế) |
| Ký tự Cyrillic / Greek / Hangul / Arabic | 0/24 |
| Dấu tiếng Việt lọt vào file EN | 0 |
| Caption | **không đổi** (24/24 vẫn đạt cổng) |

**4 lỗi bản JA đã sửa (script kiểm tra không bắt được, phải soi tay):**

| Lỗi | Trước | Sau |
|---|---|---|
| CTA lọt tiếng Việt | `📺 全編をYouTubeで — link trong bio` | `📺 全編をYouTubeで公開中 — プロフィールのリンクから` |
| Tên riêng lẫn 2 kiểu | ファン (3 file) / フアン (5 file) | thống nhất **フアン** (khớp caption + hashtag + SRT tập dài) |
| **Ngày đảo thứ/tháng** | ja/TK6 đoạn "vì sao": `12月11日` — mâu thuẫn với danh sách điểm `11月12日` | `11月12日` (khớp kịch bản `TK6.01#2` + VI `12/11` + EN `12 November`) |
| Câu gượng | `…立てているのはなぜか。を説明します。` | `…立てているのはなぜか。この二点を説明します。` |

Ngoài ra: `_jh_tk_caption.py` **đã gỡ khối ghi mô tả** (trước đó script này ghi đè `MoTa_Dai_TK*.txt` bằng bản cũ — landmine hồi phục nội dung cũ khi chạy lại). Sao lưu trước khi sửa: `.work/_cu/jh_cta_fix_20261207_1500/` (52 file). Sau khi sinh lại: **VI/EN byte-identical** với bản trước (32/32 file), JA chỉ khác đúng 4 lỗi trên.

---

## 6. Nội dung giọng đọc — ASR ĐẠT 24/24

Cửa sổ ASR 20,5 s · overlap 4 s · cửa sổ cuối neo vào cuối file (theo H30, tránh ASR im lặng bỏ đuôi).
Tiêu chí: số câu ASR nhận ≥ số câu trong timeline.

| Ngôn ngữ | Clip | Câu timeline | Câu ASR | Kết quả |
|---|---|---:|---:|---|
| VI | TK1 | 10 | 15 | ✅ |
| VI | TK2 | 10 | 17 | ✅ |
| VI | TK3 | 10 | 21 | ✅ |
| VI | TK4 | 11 | 25 | ✅ |
| VI | TK5 | 10 | 21 | ✅ |
| VI | TK6 | 11 | 23 | ✅ |
| VI | TK7 | 12 | 26 | ✅ |
| VI | TK8 | 11 | 19 | ✅ |
| EN | TK1 | 10 | 20 | ✅ |
| EN | TK2 | 10 | 18 | ✅ |
| EN | TK3 | 10 | 20 | ✅ |
| EN | TK4 | 11 | 28 | ✅ |
| EN | TK5 | 10 | 20 | ✅ |
| EN | TK6 | 11 | 30 | ✅ |
| EN | TK7 | 12 | 29 | ✅ |
| EN | TK8 | 11 | 26 | ✅ |
| JA | TK1 | 10 | 19 | ✅ |
| JA | TK2 | 10 | 17 | ✅ |
| JA | TK3 | 10 | 18 | ✅ |
| JA | TK4 | 11 | 21 | ✅ |
| JA | TK5 | 10 | 23 | ✅ |
| JA | TK6 | 11 | 35 | ✅ |
| JA | TK7 | 12 | 29 | ✅ |
| JA | TK8 | 11 | 29 | ✅ |

**Tổng: 24/24 ĐẠT · 0 clip thiếu câu.** (ASR chia nhỏ câu dài thành nhiều đoạn nên số câu ASR lớn hơn số câu kịch bản — đây là bình thường, tiêu chí là **không thiếu** câu.)

Log đầy đủ: `.work/_jh_asr_log.txt`.

---

## 7. Video 9:16 — 24/24 ĐẠT

Cổng video (`.work/_qc_tk_jh_video.py`): `1080×1920 · 30/1` · `|v−a| ≤ 0,05 s` · `err decode = 0` · `TP ≤ −1,0 dBTP` → **TRUỘT 0 / 24**.

| Ngôn ngữ | Clip | Thời lượng (s) | \|v−a\| (s) | Kích thước | fps | Dung lượng |
|---|---|---:|---:|---|---|---:|
| VI | TK1–TK8 | 59,67 · 54,55 · 49,03 · 70,23 · 55,23 · 75,30 · 72,47 · 66,43 | 0,000–0,017 | 1080×1920 | 30/1 | 16,2–37,2 MB |
| EN | TK1–TK8 | 56,83 · 54,75 · 49,60 · 73,63 · 55,43 · 79,50 · 72,13 · 66,30 | 0,000–0,013 | 1080×1920 | 30/1 | 16,9–35,7 MB |
| JA | TK1–TK8 | 67,67 · 67,55 · 60,51 · 85,94 · 69,43 · 91,47 · 90,41 · 80,94 | 0,000–0,007 | 1080×1920 | 30/1 | 18,3–43,0 MB |

Âm thanh trong file mp4 (đo bằng `loudnorm` trên chính mp4, không phải trên mp3): `I = −16,0…−16,2 LUFS` · `TP = −4,25…−4,49 dBTP` (đạt A13: −16 ± 1 LUFS, TP ≤ −1,5).

### 7.1 Xác minh 5 nền mới thực sự nằm trong khung hình

So pixel: trích nhiều khung trong từng clip, tính sai số trung bình (MAE) với **nền mới** và với **nền cũ** (bản backup trước khi sinh lại).

| Clip | Nền | MAE với nền MỚI | MAE với nền CŨ | Kết luận |
|---|---|---:|---:|---|
| TK2 (vi/en/ja) | `tk2_01_penthouse_window` | 3,18–3,45 | 51,88 | ✅ nền mới |
| TK3 (vi/en/ja) | `tk3_01_three_boxes` | 3,19–3,39 | 29,28 | ✅ nền mới |
| TK4 (vi/en/ja) | `tk4_02_singapore_datacenter` | 2,61–3,31 | 23,51 | ✅ nền mới |
| TK6 (vi/en/ja) | `tk6_02_hourglass` | 2,33–2,48 | 20,94 | ✅ nền mới |
| TK6 (vi/en/ja) | `tk6_06_founders_workshop` | 2,18–2,24 | 28,93 | ✅ nền mới |

**15/15 clip dùng đúng nền mới** (MAE ≤ 3,45 so với ≥ 20,93 với nền cũ — sai số tới 7–16 lần). Khung mẫu trích ra nằm ở `.work/_jh_text_zoom/frames/`.

### 7.2 Logo H29 đã chứng minh bằng so pixel

`assets/brand/watermark.png` = 96×96 px, alpha max 89/255 = **34,9 %** (đúng 35 % của H29).

Vị trí 9:16 (H29: góc trên-phải trong safe zone): **x 684–780, y 60–156** — khớp công thức.

**Chứng minh bằng pixel:** dựng lại frame 0 của `vi/TK1_video.mp4` đúng công thức builder, so với frame thật trong video:

| Vùng | Sai lệch có logo | Sai lệch không logo |
|---|---:|---:|
| Toàn khung | 2,531 | 2,553 |
| **Vùng logo (96×96)** | **3,831** | **8,805** |

Vùng logo khớp **tốt hơn 2,3×** khi có watermark ⇒ logo **đã được ghép** đúng vị trí. Logo cũng thấy rõ trong khung mẫu ở mục 7.1.

---

## 8. Việc còn lại (người dùng)

- [ ] **Nghe duyệt** 8 clip VI (ưu tiên: TK1, TK4, TK6, TK7 — clip dài và nhiều vai).
- [ ] **Soi zoom 100 %** 5 ảnh vừa sinh lại + 4 ảnh còn lại có giấy/bìa nhỏ của bộ dài (`a4_13` workshop, `a3_04` blueprints, `a1_05`, `a5_13`) — assistant đã soi 64 ảnh TikTok và sửa 5 ảnh vi phạm, nhưng **người dùng QC lại là bắt buộc** (bài học A11 #204).
- [ ] **Đối chiếu điều khoản thương mại Cloudflare Workers AI** rồi sửa `kiem_tra_thuong_mai` trong `provenance.json` (64 dòng `jhtk_*` + 81 dòng `jh_*`).
- [ ] **Điền link YouTube tập dài** vào ô "Links / Website" của TikTok profile (URL gõ tay trong caption không click được).
- [ ] **Bật toggle "AI-generated content"** khi đăng (bắt buộc theo luật TikTok).
- [ ] **Tin đang diễn biến** — rà lại dữ kiện sát ngày đăng (Lutnick điều trần 17/12).

---

## 9. Ghi chú kỹ thuật

- **Nhập lại được:** dựng lại master audio trong thư mục làm việc cho kết quả **bit-identical** (MD5 khớp với bản đã có ở `02_SAN_XUAT/BayTamLyVaHanhVi/TikTok/...`) ⇒ quy trình tất định, không phụ thuộc máy.
- **Thư mục output** do biến môi trường quyết định: `AE_TK_JH_OUT`. Mặc định vẫn là thư mục làm việc cũ, nên không làm hỏng bất kỳ tập nào khác (L8). Các script `_qc_tk_jh_video.py`, `_jh_audit_tk.py`, `_jh_caption_check.py` cũng đã đọc biến này.
- **BGM:** `assets/bgm/bgm_ambient_deep.mp3` (MiniMax) — không dùng YouTube Audio Library (luật T1 của kênh).
- **Hình không chèn chữ** (Q5/H26): chỉ ảnh nền + camera + logo kênh, không hook overlay, không phụ đề burn-in.
- **Không commit media** (L10): chỉ tài liệu + code; media bị `.gitignore` loại (`assets/bg/`, `*.mp4`, `*.wav`). **Chưa commit gì cả** trong lượt này.
- **Prompt nằm ở nguồn:** `.work/jh_bg_plan.py` → `OVERRIDE` → `.work/_jh_fix_h26_prompts.py` đồng bộ `.work/bg_jobs_jh_tk.json` + `.work/_jh_tk_bg_manifest.json` → `.work/gen_images_cloudflare_jh.py --set tk --only <tên>` sinh ảnh → `.work/_jh_tk_postprocess` không cần chạy (ảnh 9:16 đã qua sẵn hậu kỳ trong `gen_images_cloudflare_jh.grade()`).
- **Bài học đã ghi** vào `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` mục A11 **#204** (nền dùng chung ⇒ đổi 1 ảnh = dựng lại N clip × M ngôn ngữ; detector chữ tự động không đáng tin; FLUX.1-schnell negation vô hiệu) và **#205** (mô tả dài phải viết riêng từng clip; 1 script = 1 loại bàn giao; bản JA phải đối chiếu tay với VI/EN + kịch bản).
- **Nội dung mô tả nằm ở file nguồn**: `.work/_jh_desc_vi.py` · `_jh_desc_en.py` · `_jh_desc_ja.py` → `py -3 .work/_jh_tk_desc.py` (ghi 24 file + tự kiểm tra). Không sửa tay file `.txt`.
