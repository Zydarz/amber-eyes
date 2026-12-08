# PRODUCTION PLAN EPISODE 36 · ENGLISH EDITION · "THE MONSTER OF FLORENCE" (PART B)

**Standard Applied:** `00_TIEU_CHUAN/TIEU_CHUAN_DUNG_VIDEO.md` (Part A)
**Source script:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap36_EN/kichban_tap36_EN.md`
**Deliverables:** `02_SAN_XUAT/Ho_So_Toi_Pham/Tap36_EN/xuat_ban/`

## B1. Episode Metadata

| Item | Value |
|---|---|
| **Episode title** | Episode 36: The Monster of Florence — The Tuscan Hills Nightmare & Behavioral Geographic Profiling |
| **Subject** | Eight double murders of courting couples in the hills around Florence, Italy, 1968–1985 |
| **Psychological focus (K10)** | Behavioral geographic profiling · the moonless-night signature · sexual inadequacy and hatred · the Guardoni voyeuristic underworld · the accomplice's remorse (Pentito) |
| **Script size (measured)** | 31 elements · 19 spoken turns · **237 sentences** · 4940 words |
| **Cast split (sentences)** | H 102 · D 52 · C 66 · N1 6 · N2 11 |
| **Backgrounds** | 157 rendered stills `assets/bg/t36_*.png` (shot table `Bang_Shot_Anh_Tap36.md`, 157 shots) |
| **Estimated duration** | 24–30 min (measured from the master audio once generated) |
| **Censorship** | 100% YouTube Safe per Standard V9 — no graphic depiction of violence; focus on criminal psychology, behaviour and the legal outcome |

## B2. Five-act production plan

* **Act 1 · The Phantom on the Tuscan Hills & the First Alarm**
* **Act 2 · The Moonless-Night Psychological Signature & the Voyeuristic Underworld**
* **Act 3 · The Psychological Duel & the Collapse of the Narcissist**
* **Act 4 · The Snack Buddies & the Remorse Mechanism of the Accomplice**
* **Act 5 · Generational Trauma & the Red Alert Survival Lessons**

## B3. Technical checklist

- [x] Source script (markdown, canonical) — `01_KICH_BAN/Ho_So_Toi_Pham/Tap36_EN/kichban_tap36_EN.md`
- [x] Sentence split (`parse_kichban.py`) — 237 sentences / 31 elements
- [x] Parity 1:1 with the Vietnamese master (same sentence codes) — verified
- [ ] TTS synthesis (`generate_higgs_prod_t36.py` / Higgs Audio v3) — **blocked: no Florence audio exists yet**
- [ ] Audio QC (`qc_pause_gate.py`, `qc_wave_gate.py`, LUFS) 
- [ ] Shot table (`map_shot_anh.py --shots 36 --lang en`)
- [ ] Render (`build_video3.py --stills all`)
- [ ] Packaging (`package.py --mux`) + QC
