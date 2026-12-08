# BÁO CÁO SINH ẢNH — TIN NÓNG JENSEN HUANG (05/12/2026)

Cổng: Cloudflare Workers AI `@cf/black-forest-labs/flux-1-schnell` · script `.work/gen_images_cloudflare_jh.py` · job `.work/bg_jobs_jh.json` (81 nền 16:9) + `.work/bg_jobs_jh_tk.json` (64 nền 9:16).

## Số đo
| Hạng mục | Kết quả |
|---|---|
| Ảnh sinh | **145/145** (`assets/bg/jh_*.png` 2112×1188 · `assets/bg/jhtk_*.png` 1080×1920) |
| Thiếu file · sai kích thước | 0 · 0 |
| Tốc độ | 2–4 s/ảnh; tập dài 195 s, TikTok 145 s (lượt đầu) |
| Hạn mức | Tài khoản 7 hết neurons (HTTP 429) giữa lượt đầu → client tự chuyển tài khoản 1 |
| Soi mắt | **100 %** bằng montage (ô ≈ 392 px), **chưa zoom 100 % từng ảnh** (H20) |
| Ảnh phải sinh lại | **24/145 (16,6 %)**, 1–4 lần/ảnh; bản lỗi cũ lưu ở `.work/_cu/bg_old_20261205/jh_loi/` (L5) |
| Lỗi tìm thấy | chữ/biển/số AI vẽ (biển hiệu, chữ Hán, biển số xe nâng, nhãn máy quay, đồng hồ số La Mã, chữ trên tablet/giấy/tường) · **logo Apple** (tk5_05) · mặt lộ nét/mắt sáng (4 ảnh) · viền xám/sáng (5 ảnh) |
| Viền sáng tự động | còn 2 cờ (a3_04, tk5_05) — đã xem: là tờ giấy/mặt bàn, không phải viền |

## Bài học (ghi theo L6)
1. **Mệnh đề phủ định kéo vật vào ảnh**: prompt có "no clock" ⇒ FLUX vẽ đồng hồ số La Mã (tk7_01), 2 vòng. Chỉ hết khi **bỏ hẳn từ "clock"** khỏi prompt. Trùng A11 #164/#171.
2. **Cảnh có tường/hẻm/cửa tiệm/kiosk ⇒ gần như chắc chắn có biển chữ** (schnell vẽ chữ giả). Cách chữa hiệu quả: đổi bố cục sang cảnh ít bề mặt (quảng trường trống, sàn bê tông, nền đen), không chỉ thêm "no signs".
3. **Đồ điện tử (laptop) ⇒ logo Apple**; dùng "no laptop" vẫn vẽ laptop. Bỏ vật đó khỏi cảnh.
4. **Lỗi của AI làm việc**: file patch prompt thiếu xuống dòng ⇒ không áp được, lệnh sinh lại chạy với prompt cũ và **ghi đè 5 ảnh vốn đã đạt**; phải soi lại. Lần sau: chạy `py_compile`/kiểm số mục đã thay **trước** khi sinh lại, và sao lưu ảnh đạt trước mỗi lượt `--only`.
5. Client dùng chung `.work/flux_client.py` ghép sẵn `ATMOSPHERE_CORE` có "hidden crime scene" — **không hợp tin nóng doanh nghiệp**; tập này dùng khoá `prompt_full` (corporate noir) và không gọi `generate_16_9_background`.

## Còn lại (người dùng / bước sau)
- **Soi zoom 100 %** các ảnh có màn hình/giấy tờ nhỏ (a4_13 workshop, a3_04 blueprints, a1_05, a5_13, tk2_01, tk4_02…) — chữ rất nhỏ có thể sót ở montage.
- **Lệch lời nhẹ (H3)**, chưa sinh lại: a5_15 (một bàn tay thay vì hai) · a3_02 (ghế phỏng vấn có người) · a3_09/tk5_02 (bó giấy trắng thay cho báo/sạp báo) · a6_09 (người ngồi thay vì áo khoác trên ghế trống) · endcard (không thấy hồ sơ rõ).
- `provenance.json`: 145 dòng, **"kiểm tra thương mại" = chưa kiểm** — cần đối chiếu điều khoản Cloudflare Workers AI trước khi bật kiếm tiền (mục 9 AGENTS.md).
- Chưa commit (media bị `.gitignore` loại; `provenance.json`, `.work/jh_bg_plan.py`, `.work/gen_images_cloudflare_jh.py` đã đổi).
