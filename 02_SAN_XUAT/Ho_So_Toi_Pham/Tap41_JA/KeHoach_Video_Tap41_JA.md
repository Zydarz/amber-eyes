# 制作計画 第41話 · 日本語版 · 「ハロルド・シップマン医学殺害」

**適用基準:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Part A), `00_TIEU_CHUAN/QUY_TAC_HIGGS_MAC.md`  
**台本:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap41_JA/kichban_tap41_JA.md` · **出力先:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap41_JA/xuat_ban/`  
**日付:** 2026年12月07日 (更新)

---

## B1. エピソード情報

| 項目 | 内容 |
|---|---|
| 台本 | `01_KICH_BAN/Ho_So_Toi_Pham/Tap41_JA/kichban_tap41_JA.md` — 29 LOI 要素 · **242 文** |
| 音声エンジン | **Higgs Audio v3** (`bosonai/higgs-audio-v3-tts-4b` on Apple Silicon Mac MLX) — 参照音声セット: VoxCPM2 Japanese (`H_JA`, `D_JA`, `C_JA`, `N1_JA`, `N2_JA`)。感情タグなし (M4)。事前エンコード済み (M1)。末尾無音トリム済み (M3)。 |
| マスター出力 | `02_SAN_XUAT/Ho_So_Toi_Pham/Tap41_JA/xuat_ban/Tap41_JA_master.mp3` (**2526.2 秒 / ~42 分 06 秒** · **統合ラウドネス: -16.3 LUFS** · **True Peak: -4.7 dBFS** · LRA 4.5 LU) |
| 品質管理 (ASR & CER) | **Whisper Base CER:** 中央値 = **9.52%**, 平均 = **9.67%**。JA マルチテイク閾値 15% のため **29/242 文 > 15%** (2 ラウンド後、最初 53 → 32 → 29)。 |
| 品質管理 (自然さ MOS) | **UTMOSv2 MOS:** 平均 = **3.06 / 5.0** (範囲: 1.92 – 4.13)。目標 (>= 3.0 / 5.0) → **達成**。 |
| 品質管理 (M3b・文ごと) | `qc_voice_sentence.py --fix --asr` → **OK 218 / NGHE 24 / REGEN 0** (判定: **達成**)。NGHE 24 文はいずれも「想定より長い」型で再生成不要・要试听。 |
| ピッチ分離 (規則 G9) | **D (オオカミ):** 84.9 Hz · **H (フクロウ):** 122.0 Hz · **N1 (羊):** 210.9 Hz · **C (キツネ):** 227.2 Hz · **N2 (猫):** 278.1 Hz。隣接ロール対最小乖離 **5.23 nc** (D→H) — 閾値 4 nc に対し **達成**。隣接する女性同士 (C↔N1 / C↔N2) は **0 組** (G14 該当なし)。 |
| 韻律ゲート (A13) | `qc_pause_gate.py` → 休息中央値 **0.65 s** (≥ 0.6) · < 0.4 s は **0/237 = 0%** (≤ 25%) · タイムライン差 **-0.00 s** → **達成** |
| 配役 | H: ホスト (フクロウ) · D: 捜査官 (オオカミ) · C: 心理学者 (キツネ) · N1: アンジェラ・ウッドラッフ (羊) · N2: デビー・バンブロフ (猫) |
| 映像構造 | 29 LOI 要素 · 5幕構成 · 字幕: `Tap41_JA.srt` (541 cues) |

---

## B2. 納品ファイル一覧

1. **マスター音声:**
   - MP3: [`02_SAN_XUAT/Ho_So_Toi_Pham/Tap41_JA/xuat_ban/Tap41_JA_master.mp3`](xuat_ban/Tap41_JA_master.mp3)
   - WAV: [`02_SAN_XUAT/Ho_So_Toi_Pham/Tap41_JA/xuat_ban/Tap41_JA_master.wav`](xuat_ban/Tap41_JA_master.wav)
2. **タイムライン＆字幕:**
   - タイムライン: [`.work/timeline_s_JA_t41.json`](../../.work/timeline_s_JA_t41.json) (2526.24 秒 · 242 items)
   - 字幕: [`02_SAN_XUAT/Ho_So_Toi_Pham/Tap41_JA/xuat_ban/Tap41_JA.srt`](xuat_ban/Tap41_JA.srt) (541 cues)
3. **QC レポート:**
   - 品質レポート: [`.work/quality_qc_utmos_ep41_ja.json`](../../.work/quality_qc_utmos_ep41_ja.json)
   - 文ごと判定: [`.work/audio_s_higgs_JA_t41/qc_voice_sentence.json`](../../.work/audio_s_higgs_JA_t41/qc_voice_sentence.json)
   - 確認文リスト: [`02_SAN_XUAT/Ho_So_Toi_Pham/Tap41_JA/xuat_ban/CanNghe_Tap41_JA_higgs.md`](xuat_ban/CanNghe_Tap41_JA_higgs.md)

---

## B3. 作業ログ (2026/12/07)

| 時刻 | 作業 | 結果 |
|---|---|---|
| 09:06–10:53 | 242 文 再生成 (variant 0) | EXIT=0 · 0 エラー · 約25秒/文 |
| 10:53–11:08 | `qc_t30.py` (M3b + CER/MOS + G9) | M3b 判定 1 文 REGEN (`1.09#1`) → **この判定は後述の race condition で無効** |
| 11:28–11:33 | `qc_voice_sentence.py --fix --asr` 単独再実行 | **OK 218 / NGHE 24 / REGEN 0 → 達成**。`regen_ids.txt` 空。3 文 TRIMMED (2.02#1 / 4.02#3 / 5.07#5、原本は `_truoc_trim/`) |
| 11:30–11:31 | マルチテイク v1 (52 take) + 選別 | **31/53 文**で CER 低下 → 採用。原本は `.work/_cu/t41_takes` |
| 11:33 | CER/MOS 再測定 | CER > 15%: 53 → **32** · 中央値 9.75% → 9.52% |
| 12:32–12:45 | マルチテイク v2 (32 take, variant 2) + 選別 | **12/32 文**で CER 低下 → 採用 |
| 12:46 | CER/MOS 再測定 | CER > 15%: 32 → **29** · 中央値 9.52% · 平均 9.67% · MOS 平均 3.06 |
| 12:48 | `build_audio3.py` → master 構築 | 2526.2 秒 · 242 文 · EXIT=0 |
| 12:49 | `subtitles.py` + `t41_cannghe.py` | 541 cues · 確認文リスト 234/242 行 |
| 12:50 | `qc_pause_gate.py` | **達成** (休息中央値 0.65 s · 乖離 -0.00 s) |

> **注意 (race condition 記録):** 10:53–10:57 に `qc_voice_sentence.py` が二重起動し、`qc_t30.py` の読取後に `qc_voice_sentence.json` が上書きされた。このため 11:08 のログにある「REGEN 1.09#1」は偽陽性。11:33 の単独再実行で **REGEN 0** を確認済み。**今後 M3b は他プロセスと並列実行しないこと。**

> **残課題:** 29 文がなお CER > 15%。Whisper Base の日本語認識;nền 8–12% が基本ノイズのため 15% 閾値超過は真の読み失敗とは限らない。v3 のマルチテイクで短縮できる余地は残るが diminishing returns。GA の `CanNghe_Tap41_JA_higgs.md` (234 行) で试听判断する。
