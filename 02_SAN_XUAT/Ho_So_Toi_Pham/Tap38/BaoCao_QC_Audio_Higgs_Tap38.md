# BÁO CÁO QC AUDIO HIGGS V3 — TẬP 38 (Aileen Wuornos)

**Trạng thái (14/12/2026): CHƯA CÓ AUDIO HỢP LỆ — chờ sinh lại.**

Bản báo cáo trước (13/12/2026) đo audio của vụ án **Natascha Kampusch** (kịch bản Tập 33 bị nạp nhầm vào Tập 38). Người dùng chốt Tập 38 = **Aileen Wuornos**; toàn bộ audio, timeline, manifest, stems, SRT của bản Kampusch đã dời vào `.work/_cu/t38_kampusch_old_20261214/`, và ngày 14/12/2026 người dùng chốt **xoá hẳn** thư mục đó (6,5 GB) cùng 3 payload/raw/CER cũ để tránh nhầm — đã xoá và kiểm chứng không còn trên đĩa.

Cần làm khi sinh lại: `generate_higgs_prod_t38.py` (VI/EN/JA) → `qc_pause_gate` · `qc_voice_sentence` · `qc_voice_gap` · `qc_head_gate --tail` · `qc_intro_gate` · `qc_wave_gate` (A13/A14/A17/H24). Số câu mới: **VI 218 · EN 216 · JA 232**. Vai N: 1.07 N1 · 2.06 N2 · 4.05 N2 · 5.03 N1 (xem `KeHoach_Video_Tap38.md` mục B4).
