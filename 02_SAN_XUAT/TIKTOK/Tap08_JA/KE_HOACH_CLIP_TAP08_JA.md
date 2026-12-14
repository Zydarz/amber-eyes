# TIKTOK クリップ計画 — 第08話 ·「天才たちが洗脳されるとき」

*更新日: 2026/12/01 · 状態: **改訂版（簡潔・緊迫感・本編誘導型）、音声生成前レビュー待ち** (L4)*
*旧版バックアップ: `.work/_cu/KE_HOACH_CLIP_TAP08_JA_cu_20261201.md`*
*親計画: `02_SAN_XUAT/TIKTOK/KE_HOACH_TIKTOK.md` · 音声仕様: `02_SAN_XUAT/TIKTOK/Tap08_JA/SPEC_AUDIO_CLIP_TAP08.json`*

---

## 0. 概要

| 項目 | 値 |
|---|---|
| クリップ数 | **5本**（Part 1〜5：各話完結かつシリーズ連動） |
| 総セリフ数 | **50行**（各10行 — テンポ重視） |
| 目標尺 | 約45〜65秒/本 |
| K10カバー | 第08話の10の心理指標を網羅 |
| 言語 | 日本語 · キャスト: Host (H), 捜査官 (D), 心理学者 (C), 林郁夫医師 (N2) |
| 音声エンジン | **Higgs Audio v3 + VoxCPM2音声サンプル** |
| 背景画像 | 既存の**縦型9:16背景** `t8_*` を再利用（Q5：焼き込み文字なし） |

---

## 1. 5本の構成 — 好奇心を刺激するシリーズ

| クリップ | 指標 | 切り口 | フック (0〜3秒) | 行数 |
|---|---|---|---|---|
| **TK1** | #1 · #9 | **エリートたちの逆説**: 首席卒業生や部長医師が、なぜ偽薬売りの男の足元にひれ伏したのか | *「首席卒業生、病院の部長、トップ物理学者。なぜ彼らは偽薬を売っていた男にひれ伏したのか？」* | 10 |
| **TK2** | #6 · #8 | **洗脳のテクノロジー**: 睡眠2時間、暗闇での瞑想20時間、そして電極ヘッドギアPSI | *「睡眠わずか二時間、暗闇での瞑想二十時間、そして頭に装着された電極ヘッドギア。」* | 10 |
| **TK3** | #5 · #7 | **「ポア」の歪曲**: 人命を奪う行為を「魂を救う慈悲」へとすり替えた論理 | *「人の命を奪いながら、相手の魂を救う善行をしていると本気で信じ込んでいた。」* | 10 |
| **TK4** | #3 · #4 | **医師の涙と天井裏の教祖**: 命を救った手が毒袋を突き刺し、教祖は天井裏で震えていた | *「心臓手術で命を救ってきた手が、地下鉄で傘の先端を使い毒袋を突き刺した。」* | 10 |
| **TK5** | #4 · #10 | **偽りの救世主の末路**: 法廷で狂気を装った教祖と、23年を締めくくった13人の死刑判決 | *「救世主を自称した男が法廷で狂気を装った——そして20年以上の裁判の末に下された結末。」* | 10 |

---

## 2. 各クリップの台本と演出

### TK1 —「エリートたちの逆説」(Part 1)

*BGM: `bgm_piano_minimal.mp3` · 流れ: 逆説フック → オウムの頭脳集団 → 実存的空虚 → 知的傲慢 → 本編誘導。*

| ID | 役 | 感情 | 速度 | 間 | 背景 (9:16) | 動き | セリフ | 出典 |
|---|---|---|---|---|---|---|---|---|
| `TK1.01#1` | H | neutral | -0.02 | 0.4 | `tk08_todai_red_gate_shadow` | pull | 首席卒業生、病院の部長、トップ物理学者。なぜ彼らは偽薬を売っていた男にひれ伏したのか？ | `hook` |
| `TK1.01#2` | H | neutral | -0.02 | 0.5 | `tk08_asahara_shadow_profile` | push | その盲目の男の足元にひざまずいたのは、日本最高峰のエリートたちだった。 | `3.02#8` |
| `TK1.01#3` | H | neutral | -0.02 | 0.5 | `tk08_todai_red_gate_shadow` | still | 彼らは財産も理性も良心も、かつて社会に軽蔑された男にすべて捧げた。 | `3.02#9` |
| `TK1.01#4` | D | neutral | -0.02 | 0.5 | `tk08_dossier_elite_scientists` | pan | 教団幹部の経歴書には、前例のないほどの頭脳集団が並んでいた。 | `3.03#1` |
| `TK1.01#5` | D | neutral | -0.02 | 0.5 | `tk08_cardiac_surgery_theatre` | still | 教団の病院を率いたのは、国立病院の元心臓血管外科部長、林郁夫医師だ。 | `3.03#6` |
| `TK1.01#6` | C | neutral | -0.02 | 0.5 | `tk08_tokyo_stock_crash_1990` | pull | その答えは、深い心理現象「実存的空虚」にある。 | `3.05#1` |
| `TK1.01#7` | C | neutral | -0.02 | 0.5 | `tk08_moral_rationalization_books` | still | 学業で満点を取っても、心の中は人生の意味を見失い空っぽだった。 | `3.05#4` |
| `TK1.01#8` | C | neutral | -0.02 | 0.5 | `tk08_fragile_boundary_mirror` | push | 科学は「どう動くか」は教えても、「何のために生きるか」には答えられない。 | `3.05#5` |
| `TK1.01#9` | H | neutral | -0.02 | 0.6 | `tk08_intellectual_hubris_chess` | pan | 高学歴な人ほど陥りやすい致命的な弱点、それは過剰な「知的傲慢」だ。 | `3.06#1` |
| `TK1.01#10` | H | neutral | -0.02 | 0.0 | `tk08_tokyo_dawn_restored_peace` | still | なぜ天才ほど操られやすいのか？第08話の本編はプロフィールのリンクから。 | `CTA` |

---

### TK2 —「電極ヘッドギアPSI」(Part 2)

*BGM: `bgm_ambient_deep.mp3` · 流れ: 戦慄フック → 隔離と睡眠剥奪 → 前頭葉の機能低下 → PSIとLSD → 本編誘導。*

| ID | 役 | 感情 | 速度 | 間 | 背景 (9:16) | 動き | セリフ | 出典 |
|---|---|---|---|---|---|---|---|---|
| `TK2.01#1` | H | neutral | -0.02 | 0.4 | `tk08_concrete_cell_isolation` | pull | 睡眠わずか二時間、暗闇での瞑想二十時間、そして頭に装着された電極ヘッドギア。 | `hook` |
| `TK2.01#2` | H | neutral | -0.02 | 0.5 | `tk08_concrete_cell_isolation` | still | 閉鎖された教団施設の中で、信者たちは外界から完全に隔離されていた。 | `4.02#1` |
| `TK2.01#3` | H | neutral | -0.02 | 0.5 | `tk08_frontal_lobe_brain_scan` | push | 自由意志を奪う最も残酷な手口は、計画的な肉体的消耗だった。 | `4.02#3` |
| `TK2.01#4` | H | neutral | -0.02 | 0.5 | `tk08_hidden_ceiling_hideout` | pan | 睡眠は一日二〜三時間だけ、食事も極端に栄養が偏っていた。 | `4.02#4` |
| `TK2.01#5` | H | neutral | -0.02 | 0.5 | `tk08_frontal_lobe_brain_scan` | still | 極度の疲労が続くと前頭葉の批判的思考が止まり、人は絶対服従に陥る。 | `4.02#6` |
| `TK2.01#6` | D | neutral | -0.02 | 0.5 | `tk08_psi_headgear_electrodes` | pull | 捜査資料は、信者の脳を操作するために作られた異様な装置を暴いた。 | `4.03#1` |
| `TK2.01#7` | D | neutral | -0.03 | 0.5 | `tk08_psi_headgear_electrodes` | push | 電極を張り巡らせたPSIヘッドギアを開発し、何時間も装着させたのだ。 | `4.03#2` |
| `TK2.01#8` | D | neutral | -0.02 | 0.5 | `tk08_hallucinogen_ritual_hall` | pan | さらに密室の儀式では、LSDなどの強力な幻覚剤も密かに使われていた。 | `4.03#5` |
| `TK2.01#9` | D | neutral | -0.02 | 0.6 | `tk08_frontal_lobe_brain_scan` | still | 薬物と神経の疲弊により、エリートたちは教祖の後光が見えたと本気で信じた。 | `4.03#7` |
| `TK2.01#10` | H | neutral | -0.02 | 0.0 | `tk08_tokyo_dawn_restored_peace` | still | オウムの洗脳システムの全貌は第08話で解説中。リンクはプロフィールへ。 | `CTA` |

---

### TK3 —「ポアの歪曲」(Part 3)

*BGM: `bgm_sub_drone.mp3` · 流れ: 道徳逆転フック → 本来のポア → 教義のすり替え → 道徳的中和と責任転嫁 → 本編誘導。*

| ID | 役 | 感情 | 速度 | 間 | 背景 (9:16) | 動き | セリフ | 出典 |
|---|---|---|---|---|---|---|---|---|
| `TK3.01#1` | H | neutral | -0.02 | 0.4 | `tk08_poa_twisted_doctrine` | pull | 人の命を奪いながら、相手の魂を救う善行をしていると本気で信じ込んでいた。 | `hook` |
| `TK3.01#2` | H | neutral | -0.02 | 0.5 | `tk08_poa_twisted_doctrine` | still | 医師や科学者の良心を破壊した最大の武器は、「ポア」という概念の歪曲だった。 | `4.04#1` |
| `TK3.01#3` | H | neutral | -0.02 | 0.5 | `tk08_buddhist_mandala_distortion` | pan | チベット仏教でポアとは、臨終の際に意識を移す静かな瞑想法を指す。 | `4.04#2` |
| `TK3.01#4` | H | neutral | -0.02 | 0.5 | `tk08_broken_hippocratic_oath` | push | だが麻原はその神聖な教えを、殺人を正当化する教義へとすり替えた。 | `4.04#3` |
| `TK3.01#5` | C | neutral | -0.02 | 0.5 | `tk08_apocalypse_prophecy_scroll` | pan | 核戦争で世界が滅び、人々は悪業を積み続けているだけだと彼は説いた。 | `4.05#1-2` |
| `TK3.01#6` | C | neutral | -0.02 | 0.5 | `tk08_weapons_of_mass_destruction` | pull | ゆえに命を断つことは、魂を解放する究極の慈悲だと正当化された。 | `4.05#3` |
| `TK3.01#7` | C | neutral | -0.02 | 0.5 | `tk08_moral_rationalization_books` | still | これこそ「道徳的中和技術」と良心の遮断の極致である。 | `4.05#5` |
| `TK3.01#8` | C | neutral | -0.02 | 0.5 | `tk08_devotion_altar_kneeling` | push | 責任の外部化により、彼らは自らを絶対者の意志を実行する道具だと思い込んだ。 | `4.05#7` |
| `TK3.01#9` | C | neutral | -0.02 | 0.6 | `tk08_moral_rationalization_books` | pan | この認知の転換が、エリートたちの心に備わった道徳の壁を完全に外した。 | `4.05#8` |
| `TK3.01#10` | H | neutral | -0.02 | 0.0 | `tk08_tokyo_dawn_restored_peace` | still | 第08話の心理分析本編は、プロフィールのリンクから視聴できます。 | `CTA` |

---

### TK4 —「医師の涙と天井裏の教祖」(Part 4)

*BGM: `bgm_violin_heart.mp3` · 流れ: 対比フック → 林医師の犯行 → 法廷での証言 → 天井裏での逮捕 → 本編誘導。*

| ID | 役 | 感情 | 速度 | 間 | 背景 (9:16) | 動き | セリフ | 出典 |
|---|---|---|---|---|---|---|---|---|
| `TK4.01#1` | H | neutral | -0.02 | 0.4 | `tk08_dr_hayashi_umbrella_subway` | pull | 心臓手術で命を救ってきた手が、地下鉄で傘の先端を使い毒袋を突き刺した。 | `hook` |
| `TK4.01#2` | H | neutral | -0.02 | 0.5 | `tk08_cardiac_surgery_theatre` | push | 歪んだ教義は、心臓外科医・林郁夫の良心を完全に麻痺させた。 | `4.06#1-2` |
| `TK4.01#3` | H | neutral | -0.02 | 0.5 | `tk08_dr_hayashi_umbrella_subway` | pan | 3月20日の朝、彼は千代田線の車内でサリンの袋を二つ突き破った。 | `4.06#3` |
| `TK4.01#4` | N2 | sad | -0.03 | 0.5 | `tk08_grand_courtroom_proceedings` | still | 法廷において、私は自分自身への許しを請うつもりはありません。 | `4.08#1` |
| `TK4.01#5` | N2 | sad | -0.03 | 0.5 | `tk08_tokyo_court_witness_stand` | pull | 私はかつて、あらゆる犠牲を払って人の命を守る医師でした。 | `4.08#2` |
| `TK4.01#6` | N2 | sad | -0.03 | 0.5 | `tk08_broken_hippocratic_oath` | push | 若き日から胸に刻んできた、神聖なヒポクラテスの誓いを私は裏切ったのです。 | `4.08#3` |
| `TK4.01#7` | N2 | sad | -0.03 | 0.6 | `tk08_tokyo_court_witness_stand` | still | 盲目的な教義に理性を奪われ、罪のない人々に償いきれない苦しみを与えました。 | `4.08#4` |
| `TK4.01#8` | H | neutral | -0.02 | 0.5 | `tk08_hidden_ceiling_hideout` | pan | 1995年5月16日、警察は狭い天井裏に潜む麻原を発見した。 | `4.09#6` |
| `TK4.01#9` | H | neutral | -0.02 | 0.6 | `tk08_hidden_ceiling_hideout` | pull | 救世主を自称した男は、約一億円近い現金のそばで暗闇にうずくまっていた。 | `4.09#7` |
| `TK4.01#10` | H | neutral | -0.02 | 0.0 | `tk08_tokyo_dawn_restored_peace` | still | 地下鉄サリン事件の全貌は第08話の本編で。リンクはプロフィールへ。 | `CTA` |

---

### TK5 —「偽りの救世主の末路と13人の死刑判決」(Part 5)

*BGM: `bgm_piano_warm.mp3` · 流れ: 法廷での沈黙フック → 自己愛の崩壊 → 13人の死刑判決 → 林医師の無期懲役 → 2018年7月執行 → 本編誘導。*

| ID | 役 | 感情 | 速度 | 間 | 背景 (9:16) | 動き | セリフ | 出典 |
|---|---|---|---|---|---|---|---|---|
| `TK5.01#1` | H | neutral | -0.02 | 0.4 | `tk08_tokyo_court_gavel_strike` | push | 救世主を自称した男が法廷で狂気を装った——そして20年以上の裁判の末に下された結末。 | `hook` |
| `TK5.01#2` | H | neutral | -0.02 | 0.5 | `tk08_grand_courtroom_proceedings` | still | オウム真理教をめぐる一連の裁判は、二十年以上に及ぶ長期戦となった。 | `5.02#1` |
| `TK5.01#3` | H | neutral | -0.02 | 0.5 | `tk08_tokyo_court_gavel_strike` | pan | 法廷で麻原は意味不明な言葉をつぶやき、弁護人とも一切の対話を拒んだ。 | `5.02#2` |
| `TK5.01#4` | C | neutral | -0.02 | 0.5 | `tk08_fragile_boundary_mirror` | push | それは特権をすべて剥奪されたときに起きる、典型的な自己愛の崩壊だった。 | `5.02#3` |
| `TK5.01#5` | C | neutral | -0.02 | 0.5 | `tk08_concrete_cell_isolation` | pull | 彼は誇大妄想の惨めな敗北を認めるよりも、完全な沈黙に閉じこもる道を選んだ。 | `5.02#6` |
| `TK5.01#6` | D | neutral | -0.02 | 0.5 | `tk08_thirteen_death_verdicts` | pan | 最高裁は麻原と十二人の主要幹部に対し、極刑である死刑を言い渡した。 | `5.03#1` |
| `TK5.01#7` | D | neutral | -0.02 | 0.5 | `tk08_dossier_elite_scientists` | still | 一方、深い反省と捜査への全面協力を見せた林郁夫医師には無期懲役が下された。 | `5.03#3` |
| `TK5.01#8` | D | neutral | -0.02 | 0.5 | `tk08_iron_gate_closing` | push | 2018年7月、十三人全員に対する死刑が正式に執行された。 | `5.03#5` |
| `TK5.01#9` | H | neutral | -0.02 | 0.6 | `tk08_matsumoto_court_dossier` | pull | この判決により、日本社会を二十三年間覆い続けた暗い章はついに幕を閉じた。 | `5.03#6` |
| `TK5.01#10` | H | neutral | -0.02 | 0.0 | `tk08_tokyo_dawn_restored_peace` | still | 第08話の完全版ファイルはYouTube「Amber Eyes」で。リンクはプロフィールへ。 | `CTA` |

---

## 3. TikTok キャプション & ハッシュタグ

> 注意：投稿時は `KE_HOACH_TIKTOK.md` §2.2 に従い **「AI生成コンテンツ」** トグルをオンにしてください。

### TK1 — エリートたちの逆説
> 首席卒業生、病院の部長、トップ物理学者——なぜ彼らは偽薬を売っていた男にひれ伏したのか？「実存的空虚」と「知的傲慢」を解き明かす。
> 本編（第08話）はYouTube **Amber Eyes** にて公開中（リンクはプロフィールへ）。
> *（AI音声・イラストを使用しています）*
> `#AmberEyes #犯罪心理学 #オウム真理教 #事件ファイル #心理学`

### TK2 — 電極ヘッドギアPSI
> 睡眠2時間、暗闇での瞑想20時間、そして頭には電極ヘッドギアPSI。エリートたちの批判的思考を奪った洗脳システムとは。
> 第08話の本編はYouTube **Amber Eyes** で（リンクはプロフィールへ）。
> *（AI音声・イラストを使用しています）*
> `#AmberEyes #マインドコントロール #心理学 #犯罪心理 #事件解説`

### TK3 — ポアの歪曲
> 命を奪いながら「魂を救う慈悲」だと信じ込ませた論理。科学者たちの良心を破壊した「道徳的中和技術」を解説。
> 第08話の全編はYouTube **Amber Eyes** にて（リンクはプロフィールへ）。
> *（AI音声・イラストを使用しています）*
> `#AmberEyes #犯罪心理学 #道徳的中和 #オウム真理教 #事件ファイル`

### TK4 — 医師の涙と天井裏の教祖
> 命を救った手が地下鉄でサリン袋を突き刺した。林郁夫医師の法廷証言と、天井裏で震えていた教祖の対比。
> 第08話の本編はYouTube **Amber Eyes** で視聴できます（リンクはプロフィールへ）。
> *（AI音声・イラストを使用しています）*
> `#AmberEyes #地下鉄サリン事件 #犯罪心理学 #事件ファイル #心理分析`

### TK5 — 偽りの救世主の末路と13人の死刑判決
> 救世主を自称した男が法廷で狂気を装い、沈黙を続けた。20年以上の裁判を経て、13人の死刑執行が23年間の暗い歴史に幕を下ろした。
> 第08話の完全版はYouTube **Amber Eyes** にて（リンクはプロフィールへ）。
> *（AI音声・イラストを使用しています）*
> `#AmberEyes #オウム真理教 #犯罪心理学 #事件ファイル #実話`

---

## 9. Sản xuất audio 14/12/2026 — VoxCPM2 trên Kaggle GPU (3 ngôn ngữ)

*Ghi lại theo L6 (quyết định + bài học).*

| Mục | Nội dung |
|---|---|
| Nguồn kịch bản | `KE_HOACH_CLIP_TAP08*.md` **bản 2 (01/12/2026)** — 50 câu/clip × 5 clip |
| Đặc tả audio | `SPEC_AUDIO_CLIP_TAP08.json` **đã dựng lại 14/12/2026** từ MD bản 2 (bản cũ 53 câu + TK5 trỏ nền 16:9 `t8_redflag1..4` không tồn tại → bỏ) |
| Engine | **VoxCPM2** (`openbmb/VoxCPM2`), clone trực tiếp, mode `ultimate` (prompt_wav + prompt_text), 2 × Tesla T4, tối đa 3 take/câu |
| Kernel | `chiduong2026/amber-eyes-voxcpm-tk08-full` · dataset `chiduong2026/amber-eyes-voxcpm-tk08` |
| Giọng mẫu | VI `H/D/C_TK08` + `N2_TK08` (M_BARITONE) · EN `*_EN_TK08` (N2 = W_MALE_YOUNG_EN) · JA `*_JA_TK08` (N2 = W_MALE_YOUNG_JA) |
| QC | CER Whisper large-v3 (ngưỡng 12 %) trong kernel · F0 bằng **YIN chuẩn của kênh** (`.work/voxcpm_yin_f0.py`) trên bản đọc · G9/G14 · master loudnorm 2 lượt I=−16, TP ≤ −1,5 dBFS · câm > 0,3 s = 0 |
| Kết quả | 50 câu/ngôn ngữ · 0 FAIL · 6 FLAG · **15/15 master ĐẠT mọi cổng** |
| Ghi công | VoxCPM2 Apache-2.0 · giọng mẫu VoxCPM2 Voice Design (Apache-2.0) · ghi trong `provenance.json` |

### Bài học (quan trọng cho AI sau)

1. **Đừng dùng AC (tự tương quan) để kết luận G9 trên giọng nam trầm.** AC nhảy quãng tám (đọc 264/312 Hz thay vì ~90 Hz) → tưởng EN sai hẳn. Chỉ chốt số bằng **YIN chuẩn của kênh** (`.work/voxcpm_yin_f0.py`). Kết luận đúng: EN vai D = 90,8 Hz, D↔C = 13,28 nc ✅.
2. **Dataset Kaggle tạo mới trong ngày có thể không được mount** vào `/kaggle/input` ở lần chạy đầu → kernel chết ngay với `find() → None` (0 audio). Sửa: **nhúng payload thẳng vào script** + tìm giọng mẫu **3 tầng** (dataset riêng → dataset voice-ref cũ → clip nhúng trong script) + in `/kaggle/input` để chẩn đoán.
3. **Kaggle từ chối script > ~13,9 MB** (400 Bad Request) — không thể nhúng 12 clip WAV thô; phải rút gọn/zlib trước.
4. Hàng đợi GPU của tài khoản này có thể **4 giờ 15 phút**; nên đẩy **nhiều kernel song song khác slug** (không hủy vị trí của kernel đang xếp) và luôn có sẵn phương án dự phòng.

### Vai → giọng mẫu (F0 YIN: mẫu → bản đọc)

| Vai | Giọng mẫu | F0 mẫu | F0 đọc | G9 với vai kề |
|---|---|---:|---:|---|
| H | `125.6` | 125.6 Hz | 127.7 Hz | C-H=10.77, D-H=5.55, H-N2=7.28 |
| D | `88.9` | 88.9 Hz | 92.7 Hz | C-D=16.32, D-H=5.55, D-N2=12.83 |
| C | `234.6` | 234.6 Hz | 237.9 Hz | C-D=16.32, C-H=10.77, C-N2=3.49 |
| N2 | `187.3` | 187.3 Hz | 194.5 Hz | C-N2=3.49, D-N2=12.83, H-N2=7.28 |

**Master:** 5/5 clip đạt mọi cổng. Báo cáo: `02_SAN_XUAT/TIKTOK/BAO_CAO_AUDIO_TK08_3NN.md` · Cần nghe: `CanNghe_TK08_JA.md`.
