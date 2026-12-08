# PRODUCTION PLAN EPISODE 35 · JAPANESE EDITION · 「ハローキティ事件」（パートB）

**適用基準:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md`（パートA）、`00_TIEU_CHUAN/QUY_TAC_AUDIO_HIGGS.md`
**原案（VI）:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap35/KeHoach_Video_Tap35.md`
**台本:** `.work/script_tap35_JA.json`（34要素 / 238文 — 文IDはVI台本と同一）
**マスター音声:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap35_JA/xuat_ban/Tap35_JA_master.mp3`
**公開成果物:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap35_JA/xuat_ban/`

---

## B1. 作品情報

| 項目 | 内容 |
|---|---|
| **作品** | 第35話：ハローキティ事件 — 群衆心理と非人間化のエスカレーション（香港・1999年） |
| **題材** | 1999年3〜4月、尖沙咀グランビルロード31号3階に監禁され、拷問を受けて死亡した Fan Man-yee（23歳）。和勝和の闇金融と結びついた三人組が誘拐・監禁・遺体分割を実行。5月に逮捕 |
| **心理の焦点（K10 / §A2c）** | 集団思考とpeer de-individuation · 非人間化のエスカレーション · 心の区画化 · 未成年証人のトラウマ |
| **尺** | 2 242,47 秒（約37分22秒）— JAマスター実測 |
| **配役** | ホスト（Cú）42,4 % · 捜査官（Sói）29,4 % · 心理学者（Cáo）23,1 % · 証人（Cừu／14歳）5,1 % |
| **検閲ルール** | 基準V9による100% YouTube Safe — 残虐な描写を避け、心理メカニズムと法的結果に焦点 |

## B2. 5幕構成

* **第1幕（49文）:** 尖沙咀のネオンの影、14歳の証人 A Fong の告白、九龍西重案組のグランビルロード31号への侵入。
* **第2幕（48文）:** 小さな借金が強制統制の罠に変わる過程。首謀者の人物像と同伙の巻き込み。
* **第3幕（50文）:** 非人間化のエスカレーション。集団の中で自己が崩れる過程と、心の区画化の論理。
* **第4幕（48文）:** 2000年の裁判、Peter Nguyen判事の判決、2004年の唯一の上告人の再審。
* **第5幕（43文）:** 街に残された爪跡、傍観者効果、闇金融に関する3つの生き残り教訓。

## B3. 技術チェックリスト

- [x] JA台本（`.work/script_tap35_JA.json`）— 238文、文IDはVIと同一
- [x] JAマスター音声 — 2 242,47 秒、`timeline_s_JA_t35.json` と完全一致（± 0,00 秒、T20ゲート）
- [x] 背景画像 — `t35_*.png` 150/150 存在（全言語共通）
- [x] H27 `qc_bg_mapping.py 35` — 合格 · H28 `map_shot_anh.py --check 35` — 合格
- [x] ショット表 — `map_shot_anh.py --shots 35 --lang ja` → `.work/shots_JA_t35.json`（151ショット、238/238文をカバー）
- [x] H24 波形バッジゲート `qc_wave_gate.py`（AE_LANG=ja）— 合格
- [x] H9 静止画151/151 ＋ 目視QC（`.work/video3_JA_t35/stills/`）
- [x] `picture.mp4` レンダリング（`.work/_render_t35.py --lang ja`）
- [x] 字幕＋映像と音声の合成＋サムネイル（`subtitles.py`、`package.py --mux`）
- [x] 説明文（`_make_desc_t35.py`）— JA 2 767文字 ≤ 5 000、9リンク（全て到達確認済み）

## B4. パッケージ記録（2026年12月7日）

- **イントロ:** `intro_kenh_JA_t35.mov`。既存のJAイントロ（t16〜t33）はすべて同一ファイル（MD5 EDAC63C6…）のため t33 をコピーして生成。JAは `edition.py:2726` で `intro_kenh_JA_t{EPN}.mov` に固定される。
- **サムネイル:** `thumb_bg = t35_a1_01_tsim_sha_tsui_granville_road_neon_crowds`（H11 — 第01話デフォルトではなく本編の背景）。
- **`edition.py` に追加したキー（話数単位、L8）:** `intro`、`combo`、`inset`、`bg2`、`flag_hold_shots`、`route_pins`、`thumb`、`thumb_bg`、`title`、`act_titles`、`need`、`hashtags`。`build_video3.py` は `EP["flag_hold_shots"]` を `.get()` なしで参照するため、欠けるとレンダリングが中断する。
- **説明文:** `package.py` のJA分岐は `nguon_mo_ta_JA.txt` を読む。`_make_desc_t35.py` が同ファイルと説明文（`description_JA.txt` / `mo_ta_JA.txt`）を生成。
- **バックアップ:** `.work/_cu/edition_t35_20261207_151346/`（修正前のedition.py）· `.work/_cu/t35_desc_20261207/`。

## B5. 台本markdownの復元（2026年12月7日）

`01_KICH_BAN/Ho_So_Toi_Pham/Tap35_JA/kichban_tap35_JA.md` は **0バイト**（git上にも存在しない＝原文は復元不可）。同JSON（`.work/script_tap35_JA.json`＝公開JA動画の master's実音源）から再生成：**34要素 / 238文**（公開JAマスターと一致）。メタデータは上記B1。本文の台詞はJSONの原文そのまま。ツール：`.work/_gen_kichban_t35.py`、バックアップ：`.work/_cu/t35_kichban_20261207_180723/`。詳細は `Tap35/KeHoach_Video_Tap35.md` のB5を参照。

## B6. レンダリング（2026年12月7日 · 19:01 → 19:51）

- タスク `bg_9cc851a2`（4 worker）。元のタスク `bg_12f697bc` は4時間上限（19:30頃）に到達するため、ENのconcat完了直後の19:00に**手動停止**し、JA専用に新しいタスクを起動した（JA第1ロットのみ再描画 ≈11分の損失）。
- 4ロットともffprobeで検証（`.work/_chk_segs_t35.py JA`）：各 `560,600–560,633 s` / `16 818–16 819 フレーム`（基準 `timeline.total/4` = 560,617 s）＝ **OK**、欠損ロットなし。
- 第1ロットの "Broken pipe" メッセージはパイプライン共通の特徴（Tap 34 VI/ENでも同一）であり、フレーム数は基準どおり。
- `picture.mp4` = 832,2 MB → mux完了 → `Tap35_JA_master.mp4`。字幕：502 cue（>6秒のcueは50件短縮。Tap 34 JAの54件と同系統）。
- 末尾3秒が黒にフェードするのは共通レンダラーの仕様（`build_video3.py:2334`）でTập 35固有の不具合ではない。
