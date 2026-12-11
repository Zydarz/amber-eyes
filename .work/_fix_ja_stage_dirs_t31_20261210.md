# Tập 31 (JA) — sửa lỗi tách JSON: bỏ 4 chỉ dẫn sân khấu

Ngày: 10/12/2026

Markdown `01_KICH_BAN/Ho_So_Toi_Pham/Tap31/kichban_tap31_27112026_JA.md` ghi 4 dòng
`**[Pause …]**` nằm GIỮA các khối thoại — là CHỈ DẪN, không phải lời đọc.
Bản VI/EN biểu diễn đúng 4 mốc đó bằng element `[NGHI]` (1.03 · 2.04 · 3.04 · 5.03,
thời lượng 1,5 · 1,2 · 1,5 · 1,5 s). Khi tách JSON, 4 dòng bị đưa vào mảng
`sentences` ⇒ Higgs đọc thành tiếng rác / hố câm:

| Câu | Thời lượng | Khung có tiếng | M3b |
|---|---:|---:|---|
| 1.02#14 | 3,20 s | 81 % | OK (nhưng là tiếng rác) |
| 2.03#8 | 18,36 s | 4 % | REGEN — câm giữa 11,9 s |
| 3.02#16 | 5,16 s | 75 % | REGEN — có lời 68 % |
| 5.02#7 | 5,72 s | 63 % | REGEN — có lời 57 % |

Hệ quả: master JA có 3 đoạn tiếng rác + 1 hố câm 18 s ⇒ cổng A14 (qc_voice_gap) TRƯỢT.

**Cách sửa**: bỏ 4 câu chỉ dẫn khỏi mảng `sentences`. KHÔNG chèn element NGHI mới
vì số thứ tự element JA đã kín (1.04 / 2.05 / 4.04 là mốc SFX; 1.06 / 4.07 đã gán
N1/N2 trong `edition.EPISODES["31"]["n_element"]`) — chèn element sẽ phải đánh số
lại và làm hỏng các tham chiếu đó. Khoảng lặng tự nhiên giữa 2 element =
PAUSE_AFTER 0,80 s + GAP_SPEAKER 0,70 s (hoặc GAP_SENT 0,35 s nếu cùng vai)
= **1,15–1,50 s** ⇒ khớp thời lượng 1,2–1,5 s mà chỉ dẫn yêu cầu.

**279 câu thoại thật giữ nguyên mã câu, nguyên văn, nguyên vai.**

Bản gốc: `.work/_cu/t31_20261210/script_tap31_JA.json.bak_20261210`
