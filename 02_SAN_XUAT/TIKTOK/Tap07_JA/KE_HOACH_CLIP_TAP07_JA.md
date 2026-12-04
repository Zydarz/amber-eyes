# TIKTOKクリップ制作計画 — 第07話 · 『死を招いたテキストメッセージ』

*更新: 2026/12/04 · ステータス: **台本v2（簡潔・緊迫）。VI版v2（2026/11/30、K1修正 2026/12/04）から翻訳。音声合成待ち** (L4)*
*v1のバックアップ: `.work/_cu/KE_HOACH_CLIP_TAP07_JA_v1_20261204.md`*
*信頼できる情報源: `02_SAN_XUAT/TIKTOK/Tap07/KE_HOACH_CLIP_TAP07.md`（VI）。`.work/_make_tk07_v2_plans_en_ja.py` で生成。ミシェル・カーターの引用は第07話JAマスターの原文（4.03#3, 4.03#4）。*
*K1: 「コンラッド法」は**法案**（2019年提出、2021年・2025年に再提出）として記述。成立を示す情報源は未確認。*

---

## 0. Tóm tắt chốt

| Hạng mục | Giá trị |
|---|---|
| Số clip | **5 clip** (Part 1–5: mỗi clip 1 câu chuyện trọn vẹn, liên kết thành series) |
| Tổng câu thoại | **50 câu** đọc giọng (10 câu/clip — nhịp nhanh, súc tích) |
| Thời lượng mục tiêu | ~50–65 s/clip (chuẩn TikTok giữ chân người xem) |
| Hệ sinh thái K10 | Đủ 10 chỉ dấu tâm lý & hành vi cốt lõi của Tập 07 |
| Ngôn ngữ | Tiếng Việt · Cast: Host (H), Điều tra viên (D), Chuyên gia (C), Nhân chứng Samantha Boardman (N2) |
| Engine giọng | **Higgs Audio v3 + giọng mẫu VoxCPM2** |
| Hình ảnh nền | Tái sử dụng nền dọc 9:16 `assets/bg/tk07_*.png` đã có (Q5: video không chèn chữ burn-in) |

---

## 1. Cấu trúc 5 clip — Mạch kể chuyện liền mạch (Series 5 phần)

| Clip | Chỉ dấu | Góc tiếp cận sáng tạo | Hook (0–3 s) | Số câu |
|---|---|---|---|---|
| **TK1** | #1 · #4 | **非接触の犯罪：56キロ離れていても過失致死罪** |  | 10 |
| **TK2** | #6 · #8 | **事前に書かれた悲劇：死の2日前の追悼メッセージ** |  | 10 |
| **TK3** | #3 · #7 | **『Glee』への執着と悲劇の未亡人という役** |  | 10 |
| **TK4** | #2 · #5 | **2014年9月15日の運命を決めた自白メッセージ** |  | 10 |
| **TK5** | #4 · #10 | **被告席での自己愛の崩壊とコンラッド法案** |  | 10 |

---

## 2. Diễn xuất từng clip (lời đọc + hình + âm)

### TK1 — 『非接触の殺人罪と歴史的判決』 (Part 1)

*BGM: `bgm_sub_drone.mp3` · Mạch: Hook nghịch lý → Kho 20.000 tin nhắn → Bước ra khỏi xe & mệnh lệnh quay lại → Phán quyết ngộ sát lịch sử → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK1.01#1` | H | neutral | -0.02 | 0.4 | `tk07_digital_coercion_screen` | push | 凶器もなく、争いもなく、56キロも離れていた。それでも歴史的な過失致死罪が宣告された。 | `hook` |
| `TK1.01#2` | H | neutral | -0.02 | 0.5 | `tk07_digital_lighthouse_beacon` | pan | 一人の17歳の少女が、アメリカを震撼させた事件の法廷に立った。 | `1.02#4` |
| `TK1.01#3` | D | neutral | -0.02 | 0.5 | `tk07_copied_script_lines_notebook` | still | デジタル鑑識がスマートフォンを解析し、2万通を超えるメッセージを掘り起こした。 | `1.10#2` |
| `TK1.01#4` | D | neutral | -0.02 | 0.5 | `tk07_courtroom_breathless_silence` | push | コンラッドが車から降りたとき、彼は自傷の連鎖を断ち切り、生きる機会を取り戻していた。 | `4.08#2` |
| `TK1.01#5` | D | neutral | -0.02 | 0.5 | `tk07_courtroom_projection_screen` | pull | だがミシェルは電話越しに命じた。『車に戻れ』。そして沈黙し、助けを呼ばなかった。 | `4.08#3` |
| `TK1.01#6` | D | neutral | -0.02 | 0.5 | `tk07_courtroom_breathless_silence` | still | モニーズ判事は宣告した。ミシェル・カーターは不随意過失致死罪で有罪。 | `4.08#6` |
| `TK1.01#7` | D | neutral | -0.02 | 0.5 | `tk07_courtroom_projection_screen` | pan | 判決は、遠くからの言葉は殺人にならないという思い込みを打ち砕いた。 | `4.08#7` |
| `TK1.01#8` | H | neutral | -0.02 | 0.6 | `tk07_court_verdict_document_guilty` | push | スマートフォンの画面は、決して犯罪の盾にはならない。 | `4.08#7` |
| `TK1.01#9` | H | neutral | -0.02 | 0.6 | `tk07_social_media_notifications_flood` | pull | では、17歳の少女をここまで冷酷にさせたものは何だったのか。 | `CTA` |
| `TK1.01#10` | H | neutral | -0.02 | 0.0 | `tk07_closing_dossier_white_rose` | still | Amber Eyes第7話のファイル全編は、プロフィール欄のリンクから。 | `CTA` |

---

### TK2 — 『事前に書かれた悲劇の脚本と破局の引き金』 (Part 2)

*BGM: `bgm_jazz_noir.mp3` · Mạch: Hook báo tang trước 2 ngày → Tin nhắn bịa đặt ngày 10–11/7 → Conrad vẫn đang sống bình thường → Nỗi sợ bị lật tẩy → Cái tôi ái kỷ → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK2.01#1` | H | neutral | -0.02 | 0.4 | `tk07_social_media_notifications_flood` | push | 恋人が亡くなる2日前、彼女はすでに友人へ追悼のメッセージを送っていた。 | `hook` |
| `TK2.01#2` | D | neutral | -0.02 | 0.5 | `tk07_social_media_notifications_flood` | still | 2014年7月10日と11日、ミシェルは同級生に大量のメッセージを送った。 | `3.06#2` |
| `TK2.01#3` | D | neutral | -0.02 | 0.5 | `tk07_confession_message_turn` | pan | 彼女は、コンラッドが行方不明になり、自ら命を絶ったかもしれないと偽った。 | `3.06#3` |
| `TK2.01#4` | D | neutral | -0.02 | 0.5 | `tk07_ticking_clock_deadlines` | still | 実際には、コンラッド・ロイは家族と普通に暮らしていた。 | `3.06#4` |
| `TK2.01#5` | D | neutral | -0.02 | 0.5 | `tk07_copied_script_lines_notebook` | push | ミシェルは悲劇の脚本を書き上げていた。足りないのは、彼の本当の死だけだった。 | `3.06#5` |
| `TK2.01#6` | H | neutral | -0.02 | 0.5 | `tk07_cracked_porcelain_mask` | pull | これこそが事件全体を決定づけた、心理的引き金であり、破局の限界点だ。 | `3.07#1` |
| `TK2.01#7` | H | neutral | -0.02 | 0.5 | `tk07_staged_tragedy_mirror` | still | 友人たちに知らせてしまったミシェルは、嘘つきと暴かれる恐怖に囚われた。 | `3.07#2` |
| `TK2.01#8` | H | neutral | -0.02 | 0.6 | `tk07_puppet_strings_metaphor` | pan | コンラッドが思い直して生き続ければ、彼女の悲劇は笑いものになる。 | `3.07#3` |
| `TK2.01#9` | H | neutral | -0.02 | 0.6 | `tk07_night_sky_breath_of_life` | push | 肥大した自己愛は、それをいかなる代償を払っても許さなかった。 | `3.07#4` |
| `TK2.01#10` | H | neutral | -0.02 | 0.0 | `tk07_closing_dossier_white_rose` | still | ミシェル・カーターの心理を、第7話で徹底解読。リンクはプロフィール欄から。 | `CTA` |

---

### TK3 — 『『Glee』への執着と悲劇の未亡人という役』 (Part 3)

*BGM: `bgm_cello_sad.mp3` · Mạch: Hook 2 mặt → Ám ảnh phim Glee & Lea Michele → Vỏ bọc nữ sinh ngoan → Ngăn kéo kỹ thuật số → Vũ đài trung tâm → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK3.01#1` | H | neutral | -0.02 | 0.4 | `tk07_drama_masks_digital_glitch` | push | 昼は模範的なボランティア少女。夜は、恋人の命を舞台の小道具に変えた。 | `hook` |
| `TK3.01#2` | H | neutral | -0.02 | 0.5 | `tk07_vintage_tv_glee_glow` | still | 法廷で検察は、ミシェルが『Glee』に異常な執着を抱いていたことを立証した。 | `3.04#1` |
| `TK3.01#3` | H | neutral | -0.02 | 0.5 | `tk07_staged_tragedy_mirror` | pan | 黒い喪服で数百万人の同情を浴びるヒロインの姿が、彼女の脳裏に焼き付いた。 | `3.04#4` |
| `TK3.01#4` | H | neutral | -0.02 | 0.5 | `tk07_vintage_tv_glee_glow` | push | 彼女は、地域中に慰められる『悲劇の未亡人ガールフレンド』の座を渇望した。 | `3.04#5` |
| `TK3.01#5` | C | neutral | -0.02 | 0.5 | `tk07_clinical_depression_shadow` | still | 両親や教師の前では、ミシェルは善良で勤勉なボランティアの娘を演じ続けた。 | `3.08#2` |
| `TK3.01#6` | C | neutral | -0.02 | 0.5 | `tk07_drama_masks_digital_glitch` | pull | だが秘密のデジタルの引き出しの中で、彼女は一つの命を使い捨ての駒に格下げしていた。 | `3.08#3` |
| `TK3.01#7` | C | neutral | -0.02 | 0.5 | `tk07_psychological_coercion_chess` | pan | 彼女は、コンラッドを苦痛から『救っている』のだという詭弁で良心を麻痺させた。 | `3.08#4` |
| `TK3.01#8` | H | neutral | -0.02 | 0.6 | `tk07_baseball_field_charity_empty` | push | コンラッドが亡くなった直後、ミシェルは長年渇望した舞台の中央に歩み出た。 | `3.09#1` |
| `TK3.01#9` | H | neutral | -0.02 | 0.6 | `tk07_baseball_field_charity_empty` | still | 彼女は注目を浴びる一秒一秒を味わい、亡き人の悲しみの上に評判を築いた。 | `3.09#5` |
| `TK3.01#10` | H | neutral | -0.02 | 0.0 | `tk07_closing_dossier_white_rose` | still | この事件の心理解剖ファイル全編は、プロフィール欄のリンクから。 | `CTA` |

---

### TK4 — 『運命を決めた自白メッセージ』 (Part 4)

*BGM: `bgm_tension_strings.mp3` · Mạch: Hook câu trích tin nhắn → Lời kể Samantha Boardman (N2) → Lời tự thú gây sốc → Mệnh lệnh quay lại xe → Chứng cứ khởi tố → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK4.01#1` | H | neutral | -0.02 | 0.4 | `tk07_confession_text_timestamp` | push | 『彼と電話で話していたとき、彼が怖くなって車から出たんだけど、私が車に戻るように言ったの。』 | `hook` |
| `TK4.01#2` | N2 | neutral | -0.02 | 0.5 | `tk07_confession_text_timestamp` | still | 2014年9月15日の夜、私はミシェル・カーターから突然、長いメッセージを受け取りました。 | `4.03#1` |
| `TK4.01#3` | N2 | neutral | -0.02 | 0.5 | `tk07_witness_trembling_phone` | pan | 画面を開いた瞬間、目の前の言葉が信じられず、全身が激しく震えました。 | `4.03#2` |
| `TK4.01#4` | N2 | neutral | -0.02 | 0.5 | `tk07_incoming_call_timer_40min` | push | ミシェルはこう書いていました：『彼の死は私のせいなの、本当に私が止めることができたの。』 | `4.03#3` |
| `TK4.01#5` | N2 | neutral | -0.02 | 0.5 | `tk07_two_phone_screens_contrast` | still | 『彼と電話で話していたとき、彼が怖くなって車から出たんだけど、私が車に戻るように言ったの。』 | `4.03#4` |
| `TK4.01#6` | N2 | neutral | -0.02 | 0.5 | `tk07_confession_text_timestamp` | pull | 学校中が同情していた彼女の正体に気づき、私は恐怖で凍りつきました。 | `4.03#5` |
| `TK4.01#7` | D | neutral | -0.02 | 0.5 | `tk07_incoming_call_timer_40min` | push | 電話越しの冷たい命令が、被害者に残された最後の生きる希望を断ち切りました。 | `2.09#5` |
| `TK4.01#8` | D | neutral | -0.02 | 0.6 | `tk07_bristol_county_indictment_stamp` | pan | サマンサに送られた自白メッセージは、検察にとって最も強力な証拠となりました。 | `4.05#1` |
| `TK4.01#9` | H | neutral | -0.02 | 0.6 | `tk07_two_phone_screens_contrast` | still | たった一通の自白メッセージが、彼女の完璧な芝居をすべて打ち壊した。 | `4.05#1` |
| `TK4.01#10` | H | neutral | -0.02 | 0.0 | `tk07_closing_dossier_white_rose` | still | 完全版はYouTubeのAmber Eyes第7話で。リンクはプロフィール欄から。 | `CTA` |

---

### TK5 — 『被告席の涙と歴史的判例』 (Part 5)

*BGM: `bgm_warm_piano.mp3` · Mạch: Hook nước mắt tại tòa → Bản án tháng 8/2017 → Gục ngã bật khóc → Giải mã sự sụp đổ cái tôi ái kỷ → Đạo luật Conrad → Kéo về YouTube.*

| Mã | Vai | Emotion | Speed | Nghỉ | Nền (9:16) | Motion | Lời thoại | Nguồn |
|---|---|---|---|---|---|---|---|---|
| `TK5.01#1` | H | neutral | -0.02 | 0.4 | `tk07_courtroom_breathless_silence` | push | かつて電話越しに冷たく命じた少女は、判決を聞いて泣き崩れた。 | `hook` |
| `TK5.01#2` | D | neutral | -0.02 | 0.5 | `tk07_court_verdict_document_guilty` | pan | 2017年8月、ミシェル・カーターに懲役2年半、うち15か月の実刑が言い渡された。 | `4.09#1` |
| `TK5.01#3` | H | neutral | -0.02 | 0.5 | `tk07_courtroom_breathless_silence` | still | 判決の瞬間、傲慢だった少女は完全に崩れ落ち、震えながら泣きじゃくった。 | `4.09#2` |
| `TK5.01#4` | C | neutral | -0.02 | 0.5 | `tk07_cracked_porcelain_mask` | push | だがその涙はコンラッド・ロイのためではない。自己愛が崩壊した涙だった。 | `4.09#3` |
| `TK5.01#5` | C | neutral | -0.02 | 0.5 | `tk07_staged_tragedy_mirror` | pull | 彼女が泣いたのは、奪われた自分の未来と、公衆の前で砕け散った完璧な自己像のためだった。 | `4.09#4` |
| `TK5.01#6` | H | neutral | -0.02 | 0.5 | `tk07_digital_lighthouse_beacon` | still | この判決は歴史的な司法判例を生んだ。遠くからの言葉も犯罪になり得る。 | `4.09#5` |
| `TK5.01#7` | H | neutral | -0.02 | 0.5 | `tk07_digital_lighthouse_beacon_wide` | push | この事件は、自殺の強要を犯罪化する『コンラッド法案』を後押しした。 | `5.02#4` |
| `TK5.01#8` | H | neutral | -0.02 | 0.6 | `tk07_night_sky_breath_of_life` | still | 痛ましい悲劇は、デジタル時代の心理的暴力への警鐘を鳴らした。 | `5.02#5` |
| `TK5.01#9` | H | neutral | -0.02 | 0.7 | `tk07_closing_dossier_white_rose` | pull | そこでは、目に見えないメッセージが、ナイフより鋭い凶器になり得る。 | `5.02#5` |
| `TK5.01#10` | H | neutral | -0.02 | 0.0 | `tk07_closing_dossier_white_rose` | still | ミシェル・カーターとコンラッド・ロイの全記録は、YouTubeのAmber Eyesで。リンクはプロフィール欄から。 | `CTA` |

---

