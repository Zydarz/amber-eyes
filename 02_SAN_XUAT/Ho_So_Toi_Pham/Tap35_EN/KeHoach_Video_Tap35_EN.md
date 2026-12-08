# PRODUCTION PLAN EPISODE 35 · ENGLISH EDITION · "THE HELLO KITTY CASE" (PART B)

**Standard Applied:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Part A), `00_TIEU_CHUAN/QUY_TAC_AUDIO_HIGGS.md`
**Master plan (VI):** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap35/KeHoach_Video_Tap35.md`
**Script:** `.work/script_tap35_EN.json` (34 elements / 238 sentences — same sentence IDs as the VI script)
**Master audio:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap35_EN/xuat_ban/Tap35_EN_master.mp3`
**Publish output:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap35_EN/xuat_ban/`

---

## B1. Episode Metadata

| Item | Value |
|---|---|
| **Episode** | Ep. 35: The Hello Kitty Case — Gang Psychology & the Escalation of Dehumanization in Hong Kong (1999) |
| **Subject** | The abduction, captivity and killing of Fan Man-yee (23), held in a third-floor flat at 31 Granville Road, Tsim Sha Tsui, March–April 1999, by a debt-collection trio linked to the Wo Shing Wo triad; arrests in May 1999 |
| **Psychological focus (K10 / §A2c)** | Groupthink & peer de-individuation · Escalation of dehumanization · Compartmentalization · Trauma in a teenage witness |
| **Length** | 1 781,63 s (≈ 29 min 42 s) — measured from the EN master |
| **Casts** | HOST (Cú) 42,4 % · INVESTIGATOR (Sói) 29,4 % · PSYCHOLOGIST (Cáo) 23,1 % · WITNESS (Cừu, 14-y/o) 5,1 % |
| **Censorship rule** | 100 % YouTube Safe per Standard V9 — no graphic depiction of the violence; the episode stays on the psychological mechanisms and the legal outcome |

## B2. Five-act production plan

* **Act 1 (49 sentences):** The shadows behind Tsim Sha Tsui's neon, the confession of the 14-year-old witness A Fong, and the Kowloon West task force entering No. 31 Granville Road.
* **Act 2 (48 sentences):** A small debt becomes a coercive trap; the portrait of the pack leader and the recruitment of his accomplices.
* **Act 3 (50 sentences):** The escalation of dehumanization, the collapse of the self inside the group, and the logic of compartmentalization.
* **Act 4 (48 sentences):** The 2000 trial, Justice Peter Nguyen's sentence and the 2004 retrial of the only appellant.
* **Act 5 (43 sentences):** The city's aftermath, the bystander effect, and three practical survival lessons about black credit.

## B3. Technical checklist

- [x] EN script (`.work/script_tap35_EN.json`) — 238 sentences, sentence IDs identical to VI
- [x] EN master audio (given) — 1 781,63 s, matches `timeline_s_EN_t35.json` (± 0,00 s, gate T20)
- [x] Background images — 150/150 `t35_*.png` present, shared across languages
- [x] H27 `qc_bg_mapping.py 35` — ĐẠT · H28 `map_shot_anh.py --check 35` — ĐẠT
- [x] Shot table — `map_shot_anh.py --shots 35 --lang en` → `.work/shots_EN_t35.json` (151 shots, 238/238 sentences covered)
- [x] H24 wave badge gate `qc_wave_gate.py` (AE_LANG=en) — ĐẠT
- [x] H9 stills 151/151 + eyeball (`.work/video3_EN_t35/stills/`)
- [x] `picture.mp4` rendered (`.work/_render_t35.py --lang en`)
- [x] Subtitles + mux + thumbnail (`subtitles.py`, `package.py --mux`)
- [x] Description (`_make_desc_t35.py`) — EN 4 998 chars ≤ 5 000, 9 source links, all verified openable

## B4. Packaging log (07/12/2026)

- **Intro:** `intro_kenh_EN.mov` (added to `EPISODES["35"]["intro"]`; T33/T34 had no `intro` key and silently fell back to the Vietnamese bumper).
- **Thumbnail:** `thumb_bg = t35_a1_01_tsim_sha_tsui_granville_road_neon_crowds` (H11 — background of this episode, not the Tập 01 default).
- **`edition.py` keys added for Tập 35** (episode-scoped, L8): `intro`, `combo`, `inset`, `bg2`, `flag_hold_shots`, `route_pins`, `thumb`, `thumb_bg`, `title`, `act_titles`, `need`, `hashtags`. `build_video3.py` reads `EP["flag_hold_shots"]` **without** `.get()` — a missing key aborts the render.
- **Description:** `package.py`'s EN branch needs `CHU_CO_DINH_EN.md`, which does not exist for Tập 35 — exactly the failure mode of Tập 34. The EN/JA descriptions are therefore produced by `.work/_make_desc_t35.py` (same pattern as `.work/_make_desc_t34.py`).
- **Backups:** `.work/_cu/edition_t35_20261207_151346/` (edition.py before patch) · `.work/_cu/t35_desc_20261207/` (descriptions before write).

## B5. Script markdown restored (07/12/2026)

`01_KICH_BAN/Ho_So_Toi_Pham/Tap35_EN/` did not exist — the EN script only lived in `.work/script_tap35_EN.json`. The folder was created and `kichban_tap35_EN.md` was rendered from that JSON (34 elements / **238 sentences**, identical to the shipped EN master): metadata taken from B1 above, dialogue text verbatim from the JSON. Tool: `.work/_gen_kichban_t35.py`. Full log: B5 of `Tap35/KeHoach_Video_Tap35.md`.

## B6. Render + packaging results (07/12/2026)

- **Render:** `picture.mp4` 660,0 MB — 4/4 lots verified complete by ffprobe (`_chk_segs_t35.py EN`): each lot 445,400 s · 13 362 frames, matching `timeline.total / 4` = 445,408 s.
- **Packaging:** `Tap35_EN_master.mp4` = 703 936 411 B (704 MB) + `Tap35_EN.srt` (537 cues, 0 cues > 6 s trimmed) + `thumbnail.png` + `description.txt` / `mo_ta.txt` (4 998 chars, restored by `_make_desc_t35.py` after `package.py --mux`).
- **QC on the shipped file:** h264 1920×1080 @ 30 fps · video 1 781,600 s / audio 1 781,580 s / timeline 1 781,63 s (lệch −0,03 s · V-A 20 ms) · **−16,4 LUFS** · **TP −3,9 dBTP** · **0 decode errors** · endcard visible at `total−6 s` · **wave badge ĐẠT** (140 columns change, 1 965 px / 1 854 px spread).
- **Known pipeline behaviour:** the EN branch of `package.py` aborts at `description_en()` because `CHU_CO_DINH_EN.md` does not exist for Tập 35 (same as Tập 34). The mux and thumbnail complete **before** that point, and `_pkg_t35.ps1` re-runs `_make_desc_t35.py` afterwards so the curated description is the one shipped.
- **Fixed a wrong measurement:** `_qc_pkg_t35.py` originally measured the wave strip over the whole badge block (500×150 @ 60,40), which also contains static text ⇒ identical profiles across frames ⇒ false TRƯỢT. Now measured on the real strip (500×52 @ 60,118, threshold 140).
