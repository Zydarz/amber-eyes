# KẾ HOẠCH — SINH AUDIO BẰNG VOXCPM2 TRÊN RUNPOD (RTX 4090)

> Lập 10/12/2026. Trạng thái: **ĐỀ XUẤT, chưa chạy thử**. Mọi con số thời gian/chi phí là **ước lượng** (RTF giả định 0,2–0,4) — phải thay bằng số đo thật sau Giai đoạn 2 (L3).
> Đây là **engine mới** với kênh: quy tắc Higgs (Kaggle/Mac) **không** áp dụng. Kết quả đo phải ghi thành `00_TIEU_CHUAN/QUY_TAC_VOXCPM2_RUNPOD.md` (L6).

## Mục tiêu
- Sinh giọng 5 vai (H, D, C, N1, N2) × 3 ngôn ngữ (VI, EN, JA) cho mỗi tập.
- Ngân sách: **$10**. Mục tiêu chi phí: **≤ $0,25/tập** (gom lô 4–5 tập/phiên).
- Đầu ra tương thích pipeline hiện tại: `audio_s*_tXX/` từng câu WAV 24 kHz → `build_audio3.py` + các cổng bước 6.

## Ngân sách dự kiến

| Khoản | Ước | Ghi chú |
|---|---|---|
| Giai đoạn 1–2 (cài + chạy thử 1 hồi) | $1–2 | Một lần |
| Network Volume 30–50 GB | $2–3,5/tháng | Tuỳ chọn; bỏ nếu tải model mỗi phiên |
| Sản xuất | $0,15–0,25/tập | Lô 4–5 tập |
| **$10 ⇒** | **~25–40 tập** | Sau khi trừ cài đặt + volume |

---

## Giai đoạn 0 — Chuẩn bị trên máy nhà (0 đồng)
1. Kịch bản các tập trong lô **đã chốt** (H23); đã có `script_tapXX*.json`, `acting_tapXX_<LANG>.json` (A13).
2. Đóng gói đầu vào mỗi tập: danh sách câu (mã câu, vai, văn bản đọc), giọng mẫu VI/EN **tách riêng** (`assets/voice_ref_voxcpm2*/`, §4.4 QUY_TAC_AUDIO_HIGGS). **CẤM** trộn bộ giọng giữa ngôn ngữ.
3. Viết script `.work/runpod_voxcpm2_batch.py` (chạy trên pod):
   - nạp model 1 lần, mã hoá giọng mẫu 1 lần/ngôn ngữ;
   - vòng lặp tập → ngôn ngữ → câu; bỏ qua câu đã có file (chạy lại được giữa chừng);
   - cắt đuôi câm, chuẩn WAV 24 kHz;
   - ghi log tiến độ `[tXX LANG] i/total` + RTF từng câu;
   - mỗi tập xong ⇒ nén + ghi ra volume (hoặc chờ tải về);
   - cuối lô ⇒ `runpodctl stop pod`.
4. **Hỏi người dùng duyệt** (L4: tốn tiền, đổi engine giọng).

## Giai đoạn 1 — Dựng pod (~$0,1–0,2)
1. Template **PyTorch CUDA 12.x** (KHÔNG dùng ComfyUI). GPU: RTX 4090; hết máy ⇒ L40S/A6000/A5000 (ghi giá thật).
2. Container disk 30 GB; (tuỳ chọn) Network Volume gắn `/workspace`.
3. Cài VoxCPM2 + phụ thuộc theo README chính thức (**cần xác minh** phiên bản và điều khoản thương mại của model trước khi dùng cho kênh kiếm tiền — ghi `provenance.json`, L7).
4. Tải model vào `/workspace/models` (lần sau không tải lại).

## Giai đoạn 2 — Chạy thử 1 hồi (~50 câu × 3 ngôn ngữ) — CỔNG BẮT BUỘC
Đo và ghi số thật:

| Chỉ số | Ngưỡng ĐẠT |
|---|---|
| RTF thật / thời gian mỗi câu | ghi lại, dùng tính lại ngân sách |
| CER (G12) mỗi vai | < 2 % (VI đo theo A15: Whisper là cận trên) |
| G8 — mỗi vai nghe ra 1 người | nghe mù ĐẠT |
| G9/G14 — cặp vai liền kề | ≥ 4 nửa cung (cùng giới) |
| `qc_voice_sentence.py` (A14 tầng 1) | 0 REGEN, 0 TRIM |
| `qc_head_gate.py --tail` | 0 CUT, 0 EXTRA |

- QC Whisper chạy **trên máy nhà/Kaggle**, không trên pod (tiết kiệm GPU trả tiền).
- **DỪNG — người dùng nghe duyệt** (mốc bước 5). Không đạt ⇒ chỉnh tham số / đổi giọng mẫu, không chạy lô.
- Ghi kết quả vào `QUY_TAC_VOXCPM2_RUNPOD.md`.

## Giai đoạn 3 — Sản xuất theo lô (4–5 tập/phiên, ~2–3,5 giờ)
1. Bật pod → chạy script nền, log ra file (T1).
2. **Kiểm tra log ≥ 30 phút/lần** (L11): câu đang xử lý, RTF, VRAM, lỗi lặp. Kẹt ⇒ can thiệp ngay.
3. Tải từng tập về ngay khi xong (không đợi cả lô).
4. Pod tự dừng cuối lô; kiểm lại trên dashboard rằng pod đã **Stopped** (quên tắt 10 giờ = $3,6).

## Giai đoạn 4 — QC trên máy nhà (0 đồng)
1. `qc_voice_sentence.py` → sinh lại câu trượt (gom thành 1 lô nhỏ cho phiên sau).
2. `voice_role_check.py` (G10) → người dùng nghe.
3. `build_audio3.py` + toàn bộ cổng bước 6 (LUFS, câm, nhịp nghỉ, `qc_wave_gate`, `qc_voice_gap`).
4. Tiếp pipeline bước 7–11 như cũ.

## Giai đoạn 5 — Theo dõi chi phí
Sau mỗi phiên ghi vào bảng dưới; sau 2 phiên tính lại số tập còn làm được với ngân sách còn lại.

| Phiên | Ngày | Tập | GPU | Giờ chạy | Chi phí | $/tập | Câu sinh lại |
|---|---|---|---|---|---|---|---|
| thử | | 1 hồi | | | | | |

## Rủi ro chính
| Rủi ro | Phòng |
|---|---|
| Hết máy 4090 | GPU dự phòng, ghi giá trước khi bật |
| Pod bị thu hồi giữa lô | Script chạy tiếp được; tải về theo từng tập |
| Giọng VoxCPM2 khác giọng Higgs đã phát hành | Người dùng quyết định dùng cho tập mới hay cả tập cũ (L4) |
| Điều khoản thương mại model chưa rõ | Kiểm trước Giai đoạn 1 (L7) |
| Quên tắt pod | Tự dừng trong script + kiểm dashboard |

## Việc người dùng phải làm
- [ ] Duyệt kế hoạch và ngân sách.
- [ ] Nạp $10 vào RunPod, chọn GPU khi có máy.
- [ ] Quyết định có dùng Network Volume không.
- [ ] Nghe duyệt kết quả Giai đoạn 2 trước khi chạy lô.
