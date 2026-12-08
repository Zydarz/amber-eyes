# PRODUCTION PLAN EPISODE 36 · JAPANESE EDITION · 「フィレンツェの怪物事件」（パートB）

**適用基準:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md`（Part A）
**原台本:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap36_JA/kichban_tap36_JA.md`
**成果物:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap36_JA/xuat_ban/`

## B1. 作品情報

| 項目 | 内容 |
|---|---|
| **エピソード名** | 第36話：フィレンツェの怪物事件 — トスカーナの丘の悪夢と行動地理的プロファイリング |
| **題材** | 1968〜1985年、フィレンツェ近郊の丘で起きた8件のカップル殺人事件 |
| **心理の焦点（K10）** | 行動地理的プロファイリング · 新月の夜の署名 · 性的コンプレックスと憎悪 · グアルドーニの覗き魔暗部 · 共犯者の後悔（ペンティート） |
| **台本規模（実測）** | 31要素 · 19発話ターン · **237文** · 13817字（文字数） |
| **配役（文数）** | ホスト 102 · 捜査官 52 · 心理学者 66 · N1 6 · N2 11 |
| **背景画像** | 157枚 `assets/bg/t36_*.png`（ショット表 `Bang_Shot_Anh_Tap36.md`、157ショット） |
| **尺** | 24〜30分（マスター生成後に実測） |
| **検閲** | 基準V9による100% YouTube Safe — 残虐描写を避け、犯罪心理・行動と法的結果に焦点 |

## B2. 5幕構成

* **第1幕 · トスカーナの丘の亡霊と最初の警鐘**
* **第2幕 · 新月の夜の心理的シグネチャーと覗き魔の暗部**
* **第3幕 · 心理戦の法廷と自己愛の崩壊**
* **第4幕 · おやつ仲間たちと共犯者の後悔メカニズム**
* **第5幕 · 世代を超えた傷痕とレッドアラートの生存則**

## B3. Technical checklist

- [x] Source script (markdown, canonical) — `01_KICH_BAN/Ho_So_Toi_Pham/Tap36_JA/kichban_tap36_JA.md`
- [x] Sentence split (`parse_kichban.py`) — 237 sentences / 31 elements
- [x] Parity 1:1 with the Vietnamese master (same sentence codes) — verified
- [ ] TTS synthesis (`generate_higgs_prod_t36.py` / Higgs Audio v3) — **blocked: no Florence audio exists yet**
- [ ] Audio QC (`qc_pause_gate.py`, `qc_wave_gate.py`, LUFS) 
- [ ] Shot table (`map_shot_anh.py --shots 36 --lang ja`)
- [ ] Render (`build_video3.py --stills all`)
- [ ] Packaging (`package.py --mux`) + QC
