# MÔ TẢ ĐĂNG — FACEBOOK REELS · TẬP 08 EN (5 clip dọc)

*Lập 21/12/2026 · Thư mục clip: `02_SAN_XUAT/TIKTOK/Tap08_EN/`*
*Chuẩn nội bộ: `AGENTS.md` (L1–L11 · K1–K10 · V9) · `02_SAN_XUAT/TIKTOK/KE_HOACH_TIKTOK.md` (T1–T9)*
*File dán: `Caption_FB_TK1.txt` … `Caption_FB_TK5.txt` — **phần TRƯỚC dấu `---` là phần dán**, phần SAU là ghi chú đăng (KHÔNG dán).*

---

## 1. Vì sao không dùng lại nguyên xi caption của TikTok

| Hạng mục | TikTok (`Caption_TK*.txt`) | Facebook Reels (bản này) | Căn cứ |
|---|---|---|---|
| Ô văn bản | Caption (trần 2.200 ký tự theo Content Posting API) | **Một ô duy nhất** — chính là caption của Reel (`description` + `title`) | Meta for Developers — Reels Publishing API |
| Hashtag | 9 tag | **5 tag**, xếp theo tầng: rộng · ngách · riêng · chủ đề · thương hiệu | Meta: caption không quá 5 hashtag hiệu quả hơn (creator guidance) |
| Link | "link in bio" | **Không đặt URL trong caption**; URL để ở ô website của profile/Page | Meta: caption không có link hiệu quả hơn |
| Độ dài | ~420 ký tự | **550–574 ký tự (đo thật) · 6 dòng**; dòng 1 (hook) ≤ 120 ký tự — phần hiện trước "See more" | Median caption Facebook 348 ký tự · 90% < 539 |
| Kêu gọi hành động | không có | **1 câu hỏi mở** ở dòng 4 để kéo comment | Reels xếp hạng theo comment / share / send |
| Từ khóa | dòng "🔎 …" gom bằng `·` | **Tên vụ + năm + thành phố nằm ngay dòng 2** — Facebook search đọc chữ trong caption | Meta: nội dung caption khớp với chủ đề người xem tìm |
| Nhãn AIGC | toggle "AI-generated content" của TikTok | **Nhãn AI của Meta** (nút "AI info" trong composer) **+ giữ dòng nhãn trong caption** | T3 · Meta AI disclosure |
| Nhịp câu | `Ep. 08 · … — Psychological Marker #1: …` | Viết lại thành câu tự nhiên, bỏ chữ phân cách `·` kéo dài | TikTok dùng `·` để gom từ khóa; Facebook đọc tự nhiên hơn |
| CTA | link | **"link in bio" + câu hỏi** — không bỏ link, không nhét URL | Meta + mục tiêu kênh: đẩy view YouTube |

---

## 2. Khuôn caption Facebook Reels áp dụng (6 dòng)

```
dòng 1  HOOK       = câu mở đúng giây 0–3 của clip + 👁️        (≤ 120 ký tự)
dòng 2  CONTEXT   = tên vụ · năm · thành phố · tập 08 · chủ đề phân tích
dòng 3  CTA       = "Part N of 5" + tập đầy đủ ở YouTube
dòng 4  CÂU HỎI   = 1 câu hỏi mở để kéo comment
dòng 5  Nhãn AIGC = dòng giáo dục (giữ nguyên văn bản đã duyệt)
dòng 6  HASHTAG   = 5 tag, dòng cuối cùng
```

**Quy tắc bất di bất dịch**

- **Dòng 1 = câu nói đầu tiên trong clip.** Khớp giây 0–3 giữ người xem, không lệch giữa caption và tiếng.
- **Không URL trong caption** — chỉ ghi "link in bio".
- **Tối đa 5 hashtag**, mỗi tag một từ: không dấu cách, không `$`, không `%`.
- **V9**: không mô tả bạo lực, thương tích, thi thể, cách gây hại. Gọi *"the 1995 Tokyo subway attack"* (tên sự kiện) — không tả cảnh.
- **K5 / T5**: không khẳng định chẩn đoán tâm thần cho người thật; không khen ngợi tội phạm; không hướng dẫn phạm tội.
- **Không trùng file** (T2/T3): mỗi clip một file riêng, mở đầu khác nhau.

---

## 3. Thông số thật của 5 clip (đo bằng ffprobe ngày 21/12/2026)

| Clip | File | Thời lượng | MB | Kỹ thuật |
|---|---|---:|---:|---|
| TK1 | `TK1_video.mp4` | 52,70 s | 19,73 | 1080×1920 · 30/30 fps · progressive · yuv420p · H.264 · AAC 192 kbps / 48 kHz / stereo |
| TK2 | `TK2_video.mp4` | 52,34 s | 20,16 | như trên |
| TK3 | `TK3_video.mp4` | 48,67 s | 19,75 | như trên |
| TK4 | `TK4_video.mp4` | 52,25 s | 23,37 | như trên |
| TK5 | `TK5_video.mp4` | 50,07 s | 23,10 | như trên |

**Đối chiếu spec Reels của Meta** (đọc từ Meta for Developers — Reels Publishing API, bản cập nhật 30/07/2026):

| Yêu cầu Meta | Clip của ta | Kết quả |
|---|---|---|
| File .mp4 | .mp4 | ĐẠT |
| Tỉ lệ 9:16 | 9:16 | ĐẠT |
| Độ phân giải 1080×1920 (tối thiểu 540×960) | 1080×1920 | ĐẠT |
| Frame rate 24–60 fps, cố định | 30/30 fps cố định | ĐẠT |
| Thời lượng 3–90 s | 48,67–52,70 s | ĐẠT |
| Chroma 4:2:0 | yuv420p | ĐẠT |
| Âm thanh: AAC LC · stereo · ≥128 kbps · 48 kHz | AAC · stereo · 192 kbps · 48 kHz | ĐẠT |

⇒ **Cả 5 clip đạt spec đăng Reels của Meta.** Lưu ý: đăng tay trong app không có trần thời lượng; nếu đăng bằng công cụ lập lịch đi qua **Reels Publishing API** thì trần vẫn là 3–90 s (5 clip nằm trong khoảng này).

---

## 4. Caption dán sẵn — 5 clip

### TK1 — The Genius Paradox (Part 1/5) · 555 ký tự

```
Valedictorians, chief surgeons, top physicists — why did they kneel before a man who sold fake medicine? 👁️

Aum Shinrikyo, Tokyo 1995. Episode 08 of Amber Eyes opens the case file on the intellectual halo effect and the existential vacuum behind it.

Part 1 of 5. Full 32-minute dossier on YouTube — link in bio.

Would you have walked away from a group like this? Tell us below.

Content created with AI assistance for behavioral and psychological educational purposes.

#AmberEyes #TrueCrime #CriminalPsychology #AumShinrikyo #CultPsychology
```

### TK2 — The PSI Electrode Helmet (Part 2/5) · 569 ký tự

```
Two hours of sleep, twenty hours of meditation in the dark — and an electrode helmet strapped to your head. 👁️

Aum Shinrikyo, Tokyo 1995. Episode 08 of Amber Eyes documents the brainwashing apparatus: sleep deprivation, the PSI headgear, covert LSD dosing.

Part 2 of 5. Full 32-minute dossier on YouTube — link in bio.

Would you have noticed the manipulation while it was happening? Comment below.

Content created with AI assistance for behavioral and psychological educational purposes.

#AmberEyes #TrueCrime #Brainwashing #AumShinrikyo #CultPsychology
```

### TK3 — Twisting the Concept of Poa (Part 3/5) · 550 ký tự

```
Taking human lives while truly believing it was an act of mercy to save their souls. 👁️

Aum Shinrikyo, Tokyo 1995. Episode 08 of Amber Eyes follows how a doctrine of mercy became the tool that broke elite scientists' conscience.

Part 3 of 5. Full 32-minute dossier on YouTube — link in bio.

Could a belief system ever justify what happened here? Answer honestly below.

Content created with AI assistance for behavioral and psychological educational purposes.

#AmberEyes #TrueCrime #MoralDisengagement #AumShinrikyo #CriminalPsychology
```

### TK4 — A Surgeon's Tears & A Messiah in the Ceiling (Part 4/5) · 574 ký tự

```
Hands that once performed open-heart surgery were later the hands that carried out the 1995 Tokyo subway attack. 👁️

Aum Shinrikyo, Tokyo 1995. Episode 08 of Amber Eyes pairs a surgeon's courtroom confession with a man found in a ceiling crawlspace.

Part 4 of 5. Full 32-minute dossier on YouTube — link in bio.

Where would you have drawn the line? Would you have said something? Tell us below.

Content created with AI assistance for behavioral and psychological educational purposes.

#AmberEyes #TrueCrime #TokyoSubwayAttack #AumShinrikyo #CriminalPsychology
```

### TK5 — Fall of a False Messiah & 13 Death Sentences (Part 5/5) · 556 ký tự

```
A self-proclaimed messiah feigned madness in court — and faced the verdict after two decades. 👁️

Aum Shinrikyo, Tokyo 1995. Episode 08 of Amber Eyes closes the dossier on narcissistic collapse: a twenty-year trial, thirteen death sentences, and July 2018.

Part 5 of 5. Full 32-minute dossier on YouTube — link in bio.

Does silence in court read as remorse, or as guilt? Tell us below.

Content created with AI assistance for behavioral and psychological educational purposes.

#AmberEyes #TrueCrime #AumShinrikyo #CriminalPsychology #CaseFile
```

### 4.6 · Chọn cover (ảnh bìa) — đã soi khung hook của cả 5 clip

| Clip | Khung nên chọn | Vì sao |
|---|---|---|
| TK1 | Cổng đỏ trong mưa (khung 0–3 s) | Nền đỏ nổi bật giữa nền tối — nhận diện "Nhật Bản" rõ nhất |
| TK2 | Người ngồi trong phòng giam, ánh sáng xuyên song sắt | Hình ấn tượng nhất của clip — cô lập, cô đơn |
| TK3 | Hoa sen trắng trên nước đen, khói công nghiệp phía sau | Tôn vinh "đức tin" nhưng nền tối — hợp chủ đề luận đạo |
| TK4 | Bóng người trên sân ga tàu điện ngầm + chiếc ô | **Mạnh nhất về click** — đông người, tương phản sáng tối rõ |
| TK5 | Búa gavel trong phòng thiết án vắng | Đúng chủ đề "bản án" — vẫn đọc được ở thumbnail nhỏ |

Ghi chú: cả 5 clip đã có **logo Amber Eyes (đôi mắt hổ phách) burn-in ở đỉnh khung** ⇒ không cần chèn watermark khi đăng Facebook, và không được chèn watermark của nền tảng khác (T2). Ảnh bìa lấy nguyên khung từ video, **không thêm chữ** — chữ trên ảnh sẽ bị Meta cắt khi hiển thị ở lưới.

---

## 5. FIRST COMMENT — dán ngay sau khi đăng, rồi ghim

Facebook coi bình luận đầu tiên như một phần của bài đăng. Khối dưới đây lấy nguyên văn từ `MoTa_Dai_TK*.txt` đã duyệt, chỉ đổi khối tiêu đề cho đúng giọng Facebook.

**TK1**
```
📁 CASE FILE · EPISODE 08 — WHEN GENIUSES ARE BRAINWASHED
THEME: Intellectual Halo Effect & Existential Vacuum in Elite Youth
CASE FILE: Aum Shinrikyo & The 1995 Tokyo Subway Sarin Attack

ANALYSIS SUMMARY:
Valedictorians, chief surgeons, top physicists — why did they kneel before a man who sold fake medicine?

Key Psychological Insights Explored:
1. Coercive control mechanisms that systematically dismantled elite rational defenses.
2. How existential vacuum and intellectual hubris turned brilliant minds into instruments of mass murder.
3. Vital behavioral insights safeguarding critical thinking and moral conscience.

📺 WATCH THE FULL 32-MINUTE DOCUMENTARY ON YOUTUBE (LINK IN BIO).
```

**TK2**
```
📁 CASE FILE · EPISODE 08 — WHEN GENIUSES ARE BRAINWASHED
THEME: Dismantling Critical Faculties & Escalation of Coercive Control
CASE FILE: Aum Shinrikyo & The 1995 Tokyo Subway Sarin Attack

ANALYSIS SUMMARY:
Two hours of sleep, twenty hours of dark meditation, and a multi-thousand-dollar electrode skullcap.

Key Psychological Insights Explored:
1. Coercive control mechanisms that systematically dismantled elite rational defenses.
2. How existential vacuum and intellectual hubris turned brilliant minds into instruments of mass murder.
3. Vital behavioral insights safeguarding critical thinking and moral conscience.

📺 WATCH THE FULL 32-MINUTE DOCUMENTARY ON YOUTUBE (LINK IN BIO).
```

**TK3**
```
📁 CASE FILE · EPISODE 08 — WHEN GENIUSES ARE BRAINWASHED
THEME: Moral Disengagement & Cognitive Neutralization (Cult Signature)
CASE FILE: Aum Shinrikyo & The 1995 Tokyo Subway Sarin Attack

ANALYSIS SUMMARY:
Taking human lives while truly believing it was an act of holy mercy to save their souls.

Key Psychological Insights Explored:
1. Coercive control mechanisms that systematically dismantled elite rational defenses.
2. How existential vacuum and intellectual hubris turned brilliant minds into instruments of mass murder.
3. Vital behavioral insights safeguarding critical thinking and moral conscience.

📺 WATCH THE FULL 32-MINUTE DOCUMENTARY ON YOUTUBE (LINK IN BIO).
```

**TK4**
```
📁 CASE FILE · EPISODE 08 — WHEN GENIUSES ARE BRAINWASHED
THEME: Cognitive Compartmentalization & Collapse of Pathological Narcissism
CASE FILE: Aum Shinrikyo & The 1995 Tokyo Subway Sarin Attack

ANALYSIS SUMMARY:
Hands that once saved lives were later the hands that carried out the 1995 Tokyo subway attack.

Key Psychological Insights Explored:
1. Coercive control mechanisms that systematically dismantled elite rational defenses.
2. How existential vacuum and intellectual hubris turned brilliant minds into instruments of mass murder.
3. Vital behavioral insights safeguarding critical thinking and moral conscience.

📺 WATCH THE FULL 32-MINUTE DOCUMENTARY ON YOUTUBE (LINK IN BIO).
```

**TK5**
```
📁 CASE FILE · EPISODE 08 — WHEN GENIUSES ARE BRAINWASHED
THEME: Victimology & Four Vital Survival Red Flags Against Deceptive Coercion
CASE FILE: Aum Shinrikyo & The 1995 Tokyo Subway Sarin Attack

ANALYSIS SUMMARY:
Four vital survival red flags to never fall victim to malicious psychological manipulation.

Key Psychological Insights Explored:
1. Coercive control mechanisms that systematically dismantled elite rational defenses.
2. How existential vacuum and intellectual hubris turned brilliant minds into instruments of mass murder.
3. Vital behavioral insights safeguarding critical thinking and moral conscience.

📺 WATCH THE FULL 32-MINUTE DOCUMENTARY ON YOUTUBE (LINK IN BIO).
```

> ⚠ Dòng *"instruments of mass murder"* là văn bản đã duyệt trong `MoTa_Dai_TK*.txt` (đã qua cổng QC của kênh cho ô Description của TikTok) — trừu tượng, không mô tả hành động. Dòng ANALYSIS SUMMARY của TK4 đã đổi thành câu không nêu phương tiện, đúng tinh thần V9 khi đăng trên Facebook.

---

## 6. Checklist đăng (làm theo thứ tự)

| # | Việc | Ghi chú |
|---|---|---|
| 1 | Dán URL tập 08 YouTube vào **ô website của profile / Page** | Caption chỉ ghi "link in bio" |
| 2 | Upload `TK{n}_video.mp4` **từ ổ đĩa** | Không tải từ YouTube (watermark + luật trùng nội dung) |
| 3 | Bật **nhãn AI** của Meta nếu composer có (nút "AI info" / "Made with AI") | Bắt buộc theo T3; dòng nhãn AIGC trong caption vẫn giữ |
| 4 | Dán caption theo file `Caption_FB_TK{n}.txt` (phần trước `---`) | Không dán phần ghi chú |
| 5 | Chọn **cover 9:16** ở khung hook đầu clip | Không dùng ảnh có chi tiết nhạy cảm |
| 6 | Đặt **đối tượng tiếp cận**: Public (Page) hoặc Followers (profile) | Đề tài hồ sơ tội phạm → để ý tuổi 18+ |
| 7 | Đăng → dán **FIRST COMMENT** ở mục 5 → **ghim** bình luận đó | Làm ngay sau khi đăng |
| 8 | Trả lời bình luận đầu 30–60 phút | Reels xếp hạng theo comment/share/send |
| 9 | Không đổi tệp caption sau khi đăng | Giữ nhất quán giữa các clip |

**Không làm:** không thêm nhạc từ thư viện Facebook (âm thanh gốc của clip đã đủ, và nhạc nền trong clip là BGM tự sản xuất — xem T1); không đăng lại 16:9 của YouTube; không đăng trùng một file cho nhiều clip.

---

## 7. Lịch đăng

- Thứ tự: **TK1 → TK2 → TK3 → TK4 → TK5**, cách nhau **24–48 giờ** (mỗi clip độc lập, mở đầu khác nhau).
- Nên đăng khi giờ Việt Nam tối (20:00–22:00) — khung giờ người xem Bản Âu tối 13:00–15:00.
- 5 clip = 1 series. Ghim bài đầu tiên (TK1) trên trang/profile trong 2 tuần đầu.
- Sau 5 clip: xem Meta Business Suite → so lượt xem 3 giây / tỉ lệ xem hết / số bình luận mỗi clip, rồi rút ra bài học cho tập sau (giống vòng lặp ở `KE_HOACH_TIKTOK.md` mục 8).

---

## 8. Sai lệch phát hiện khi đối chiếu (chưa sửa — ngoài phạm vi lượt này)

| Nơi | Ghi | Thực tế đo được |
|---|---|---|
| `Caption_TK1..TK5.txt` — "Video output file" | `clip1_TK1_EN.mp4` … | File thật trong thư mục là **`TK1_video.mp4`** … `TK5_video.mp4` |
| `Caption_TK1..TK5.txt` — "Estimated duration" | 76,5 / 74,5 / 84,8 / 83,8 / 74,0 s | **52,70 / 52,34 / 48,67 / 52,25 / 50,07 s** |

⇒ Các số ước lượng trong caption TikTok **lệch với file thật** (ngắn hơn 22–26 s). Các file caption TikTok không bị sửa trong lượt này — chỉ báo cáo. Bộ caption Facebook ở trên dùng số đo thật.

---

## 9. Nguồn tham khảo (đọc 21/12/2026)

- Meta for Developers — **Reels Publishing API** (spec Reel: 9:16 · 1080×1920 · 24–60 fps · 3–90 s · 4:2:0 · AAC LC stereo ≥128 kbps 48 kHz; trường `description` nhận hashtag; cover tùy chỉnh; kiểm tra bản quyền khi upload; trần 30 bài API/24 h) — https://developers.facebook.com/docs/video-api/guides/reels-publishing
- Meta creator guidance (báo cáo lại): caption **không quá 5 hashtag** và **caption không có link** hiệu quả hơn; Reels 10–30 s để đẩy reach, 30 s–3 phút để đẩy engagement.
- Số đo caption thực tế trên Facebook (2.187 bài, 68 tài khoản): median **348 ký tự**, 90% dưới 539, median 7 hashtag — https://kreatix.cc/tools/caption-counter/facebook/
- Facebook Help — Reels không còn giới hạn thời lượng khi đăng tay trong app — https://www.facebook.com/help/166707406722029
