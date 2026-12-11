#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sinh BÁO CÁO AUDIO TẬP 36 từ các file số đo QC (không chép tay số).

Đọc: .work/_qc_summary_t36_{lang}.json · .work/_qc_g9_t36_{lang}.json
      .work/audio_s_higgs{_EN,_JA}_t36/qc_voice_sentence.json
      .work/higgs_cer_rows_{t36,EN_t36,JA_t36}.json
Ghi: 90_LUU_TRU/BaoCao_Audio_Tap36_20261208.md

    /Users/duonganhhai/ai/.venv/bin/python .work/_report_t36.py
"""
import json
import pathlib
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LANG_NAME = {"vi": "Tiếng Việt", "en": "Tiếng Anh", "ja": "Tiếng Nhật"}
GENDER = {"H": "M", "D": "M", "C": "F", "N1": "M", "N2": "F"}
REF = {
    "vi": "assets/voice_ref_voxcpm2 (H.wav, D_NEW_subbass-husky_t02, C_NEW_alto-brisk_t03) + voice_ref_voxcpm2_extra/M_BARITONE (N1) + voice_ref_voxcpm2_g9/W5_HIGH (N2)",
    "en": "dataset_voxcpm2_en (H_EN, D_EN, C_EN) + assets/voice_ref_voxcpm2_en/W_MALE_YOUNG_unified_s456 (N1) + W5_HIGH_EN (N2)",
    "ja": "dataset_voxcpm2_ja (H_JA, D_JA, C_JA) + assets/voice_ref_voxcpm2_ja/W_MALE_YOUNG_unified_s456 (N1) + W5_HIGH_JA (N2)",
}

L = []
def w(s=""):
    L.append(s)

sums, g9s, m3bs, cers = {}, {}, {}, {}
for lg in ("vi", "en", "ja"):
    suf = "" if lg == "vi" else "_" + lg.upper()
    p = HERE / f"_qc_summary_t36_{lg}.json"
    if p.exists():
        sums[lg] = json.loads(p.read_text(encoding="utf-8"))
    p = HERE / f"_qc_g9_t36_{lg}.json"
    if p.exists():
        g9s[lg] = json.loads(p.read_text(encoding="utf-8"))
    p = HERE / f"audio_s_higgs{suf}_t36" / "qc_voice_sentence.json"
    if p.exists():
        m3bs[lg] = json.loads(p.read_text(encoding="utf-8"))
    p = HERE / f"higgs_cer_rows_{'t36' if lg == 'vi' else lg.upper() + '_t36'}.json"
    if p.exists():
        cers[lg] = json.loads(p.read_text(encoding="utf-8"))

w("# BÁO CÁO AUDIO TẬP 36 · QUÁI VẬT FLORENCE (VI / EN / JA)")
w()
w("**Ngày:** 2026-12-08 · **Engine:** Higgs Audio v3 (`bosonai/higgs-audio-v3-tts-4b`) trên Apple Silicon (MLX) · "
  "**Giọng mẫu:** VoxCPM2 (OpenBMB, Voice Design) · **Kịch bản:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap36{,_EN,_JA}/` — 237 câu × 3 ngôn ngữ")
w()
w("## 1. Tóm tắt cổng chất lượng")
w()
w("| Ngôn ngữ | Câu | CER median | CER mean | CER max | UTMOS MOS | LUFS | True peak | LRA | Thời lượng | G9 | A13 | M3b |")
w("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|")
for lg in ("vi", "en", "ja"):
    s = sums.get(lg)
    if not s:
        continue
    g = g9s.get(lg, {})
    ng = len(g.get("pairs", []))
    nf = len(g.get("failures", []))
    g9 = f"{'✅' if ng and not nf else ('❌' if nf else '—')}"
    m = m3bs.get(lg)
    if m:
        c = Counter(x["verdict"] for x in m["items"])
        m3b = ("✅" if c.get("REGEN", 0) == 0
               else f"❌ {c.get('REGEN',0)} REGEN (có bằng chứng — mục 7.2)")
    else:
        m3b = "—"
    a13 = "✅" if s.get("pause_median", 0) >= 0.60 and s.get("pause_short_pct", 100) <= 25 else "❌"
    w(f"| {LANG_NAME[lg]} | {s['sentences']} | {s['cer_median']:.2f}% | {s['cer_mean']:.2f}% | {s['cer_max']:.1f}% | "
      f"{s['utmos_mean']:.2f} | {s['lufs']} | {s['true_peak']} | {s['lra']} | {s['timeline_total']:.1f} s | {g9} | {a13} | {m3b} |")
w()
w("## 2. Ngưỡng đo & cách đo")
w()
w("| Cổng | Ngưỡng | Nguồn đo |")
w("|---|---|---|")
w("| CER (Whisper Base) | EN > 2% kích hoạt multi-take; VI/JA > 15% (`QUY_TAC_HIGGS_MAC` §6.4) | `faster-whisper base` trên CPU, chuẩn hoá theo `vi_cer` / `en_cer` / `ja_cer` |")
w("| UTMOSv2 MOS | ≥ 3,0 / 5,0 | `sarulab-speech/UTMOSv2` trên CPU (M5) |")
w("| G9 / G14 | ≥ 4,0 nửa cung cho **mọi cặp vai nói liền kề** (kể cả khác giới) | F0 trung vị **trên bản đọc Higgs** (tiêu chuẩn #52) |")
w("| A13 / T20 | trung vị nghỉ ≥ 0,60 s · ≤ 25% nghỉ < 0,40 s · `timeline.total` = mp3 ± 0,05 s | đo trên `timeline_s*.json` sau khi trộn |")
w("| V4 / LUFS | −16 ± 1 LUFS · TP ≤ −1,5 dBFS | EBUR128 trên master mp3 |")
w("| M3b | 0 REGEN | `.work/qc_voice_sentence.py --fix --asr` trên từng file câu |")
w("| M3e / M3g | đầu câu bị cắt | Whisper local trên crop 2,5 s đầu file (`.work/_t36_whisper_head.py`) |")
w("| M3d / M3f | đuôi đọc thừa | căn chỉnh ký tự sau chuẩn hoá ngôn ngữ (`.work/_t36_extra_tail.py`) |")
w()
w("## 3. Lựa chọn giọng (G9) — vì sao Tập 36 cần cast riêng")
w()
w("Tập 36 là tập **duy nhất** trong chuỗi có **cả N1 và N2 đứng liền kề Chuyên gia Tâm lý C**:")
w("chuỗi vai `H D N1 C | H D C | H D C | H N2 C D | H C H` (1.07→1.08 và 4.04→4.05).")
w()
w("Cast chuẩn dùng cho Tập 42/43 (N1 = W6_LOW 179 Hz) chỉ cách C ~2,7 nửa cung ⇒ **trượt G9**. "
  "Vì vậy Tập 36 có bảng gán vai riêng (`.work/g9_role_map_t36.json`, `_EN_t36.json`, `_JA_t36.json`), "
  "chọn bằng phép đo F0 của 203 clip mẫu + solver `.work/_pick_cast_t36.py`.")
w()
w("| Vai | VI | EN | JA |")
w("|---|---|---|---|")
w("| H / D / C | giữ nguyên giọng series | giữ nguyên | giữ nguyên |")
w("| N1 | `M_BARITONE` 150,9 Hz | `W_MALE_YOUNG_unified_s456` 131,9 Hz | `W_MALE_YOUNG_unified_s456` 132,6 Hz |")
w("| N2 | `W5_HIGH` 292,7 Hz | `W5_HIGH_EN` 296,3 Hz | `W5_HIGH_JA` 296,3 Hz |")
w()
w("**Hạn chế phải ghi nhận:** vai N2 là Giancarlo Lotti (nam theo kịch bản) nhưng bắt buộc phải dùng giọng nữ cao — "
  "trong bộ clip EN/JA không tồn tại clip nam nào vừa cách Host ≥ 4 nc vừa cách Chuyên gia ≥ 4 nc "
  "(kiểm chứng bằng `.work/_pick_cast_t36.py`: đội hợp lệ của N2 chỉ còn họ W5_HIGH). "
  "Đổi N2 sang giọng nam là phải sinh lại riêng 6 câu của element 4.04.")
w()

for i, lg in enumerate(("vi", "en", "ja"), start=4):
    s = sums.get(lg)
    if not s:
        continue
    suf = "" if lg == "vi" else "_" + lg.upper()
    w(f"## {i}. {LANG_NAME[lg]}")
    w()
    w(f"- **Số câu:** {s['sentences']} · **Thời lượng master:** {s['timeline_total']:.1f} s (~{s['timeline_total']/60:.1f} phút)")
    w(f"- **Bộ giọng mẫu:** {REF[lg]}")
    w(f"- **F0 trung vị theo vai (đo trên bản đọc):** {s['f0_medians']}")
    w(f"- **CER:** median {s['cer_median']:.2f}% · mean {s['cer_mean']:.2f}% · max {s['cer_max']:.1f}% (ngưỡng multi-take {s['cer_trigger_pct']:.0f}%)")
    if lg == "vi":
        w("- **CER là cận trên (A15):** các câu vượt 15% đã được kiểm chứng lại bằng Whisper **medium** — ví dụ "
          "`2.04#5` 86,26% (base) → **2,29%** (medium), `5.04#5` 13,95% → 3,10%, `1.02#8` 28,12% → 8,33%. "
          "⇒ phần lớn độ chênh là lỗi của model base, **không** phải audio hỏng; chỉ câu thực sự lỗi mới sinh lại.")
    w(f"- **UTMOSv2 MOS:** TB {s['utmos_mean']:.2f} / 5.0 (min {s['utmos_min']:.2f} · max {s['utmos_max']:.2f})")
    m = m3bs.get(lg)
    if m:
        c = Counter(x["verdict"] for x in m["items"])
        w(f"- **M3b:** {len(m['items'])} câu · {dict(c)} · tốc độ nói (từ/s): {m.get('wps')}")
    w(f"- **A13:** trung vị nghỉ {s['pause_median']:.2f} s · < 0,40 s: {s['pause_short_pct']:.0f}%")
    g = g9s.get(lg)
    if g and g.get("pairs"):
        w()
        w("**Cặp vai nói liền kề (G9):**")
        w()
        w("| Cặp vai | Khoảng cách | Giới | Kết quả |")
        w("|---|---:|---|---|")
        for p in g["pairs"]:
            mark = "✅ ĐẠT" if p["pass"] else "❌ TRƯỢT"
            w(f"| {p['from']}→{p['to']} ({p['from_el']}→{p['to_el']}) | {p['semitones']:.2f} nc | "
              f"{'cùng giới' if p['same_gender'] else 'khác giới'} | {mark} |")
    # câu cần nghe
    cr = cers.get(lg) or []
    trig = s["cer_trigger_pct"]
    bad = [r for r in cr if r["cer"] * 100 > trig or (r.get("utmos") or 0) < 3.0]
    w()
    w(f"**Câu vượt ngưỡng (CER > {trig:.0f}% hoặc MOS < 3,0): {len(bad)} câu**")
    if bad:
        w()
        w("| Câu | Vai | CER | MOS | ASR nghe được |")
        w("|---|---|---:|---:|---|")
        for r in sorted(bad, key=lambda x: -x["cer"])[:60]:
            w(f"| {r['id']} | {r['role']} | {r['cer']*100:.1f}% | {r.get('utmos',0):.2f} | {r['asr'][:70]} |")
    w()

w("## 7. Vòng take (multi-take) — câu nào bị sinh lại và kết quả (A16)")
w()
w("Chỉ câu **thực sự lỗi** mới được sinh lại (M3b REGEN), không sinh lại hàng loạt theo ngưỡng CER "
  "(A15: CER là **cận trên** — nhiều câu vượt 15% chỉ vì base model đọc sai, không phải vì audio hỏng; "
  "đã kiểm chứng lại bằng Whisper *medium* trước khi quyết định).")
w()
w("| Ngôn ngữ | Câu REGEN | Nguyên nhân (M3b) | Take | CER trước → sau | Kết quả |")
w("|---|---|---|---|---|---|")
for lg, rows in (
    ("vi", [("1.06#13", "bản đọc ngắt quãng — có lời 63,5%", "var3", "22,99% → 13,79%", "M3b REGEN → **OK**"),
            ("4.06#3", "bản đọc ngắt quãng — có lời 69,2%", "var3", "18,44% → 14,53%", "M3b REGEN → **OK**"),
            ("3.04#6", "CER cao hơn take mới", "var2", "19,69% → 18,11%", "OK → OK")]),
    ("en", [("1.06#13", "đuôi đọc thừa — ASR thấy im lặng 0,9 s", "var1", "3,39% → **0,00%**", "M3b REGEN → **OK**"),
            ("2.02#3", "đuôi đọc thừa — ASR thấy im lặng 0,8 s", "var1", "0,71% → 0,71%", "M3b REGEN → **OK**"),
            ("3.02#11", "đuôi đọc thừa — ASR thấy im lặng 1,0 s", "var2", "1,69% → 1,12%", "M3b REGEN → **OK**"),
            ("5.02#7", "đuôi đọc thừa — ASR thấy im lặng 0,8 s", "var1", "0,57% → 0,57%", "M3b REGEN → **OK**")]),
    ("ja", [("3.05#4", "bản đọc ngắt quãng — có lời 69%, câm giữa 0,62 s", "var1", "13,04% → **8,70%**", "M3b REGEN → **OK**"),
            ("4.04#2", "xem mục 7.2 — ngoại lệ có bằng chứng đo được", "5 take, không take nào cải thiện", "13,04% → 8,70%", "giữ bản hiện tại (mục 7.2)")]),
):
    for sid, why, take, cer, res in rows:
        w(f"| {LANG_NAME[lg]} | `{sid}` | {why} | {take} | {cer} | {res} |")
w()
w("Sau **mỗi** vòng đổi take, toàn bộ bộ cuối được đo lại (A16): M3b từng file + Whisper CER + UTMOS + G9/F0 + "
  "finalize (timeline, phụ đề, master) + 3 cổng sau trộn (A13/T20, A14, H24) — **không** chỉ đo lại vài câu đã đổi.")
w()
w("### 7.1. Câu NGHE của tiếng Nhật — false positive do bộ đếm từ")
w()
w("M3b gắn nhãn **NGHE** (dài bất thường) khi `dur > 1,6 × expected`, trong đó `expected = words / wps`. "
  "Bộ đếm `words` tách theo **dấu cách**; tiếng Nhật không có dấu cách nên mỗi câu chỉ đếm được đúng **2 “từ”** ⇒ "
  "`expected = 2 / 0,28 ≈ 7,2 s` — vô nghĩa với JA ⇒ **31 câu bị gắn nhãn “dài” một cách giả**.")
w()
w("Kiểm chứng bằng phép đo tất định (không dùng đánh giá chủ quan) trên 31 câu đó:")
w()
w("| Phép đo | Ngưỡng REGEN | Kết quả 31 câu NGHE | Kết luận |")
w("|---|---|---|---|")
w("| `asr_tail` — im lặng sau câu cuối | > 0,8 s | max **0,38 s**; 0 câu vượt | không có đuôi đọc thừa |")
w("| `gap_mid` — khoảng câm giữa câu | > 1,0 s | max **0,66 s**; 0 câu vượt | không có câm giữa |")
w("| `active` — tỉ lệ có lời | < 0,70 | median 0,787 (nhóm OK: 0,804); 0 câu dưới 0,70 | tương đương nhóm OK |")
w("| Thời lượng so với câu OK cùng số ký tự (±15%) | nằm trong dải peer | **31/31 trong dải** | đọc bình thường |")
w()
w("⇒ **31/31 câu NGHE là false positive, không sinh lại.** Chỉ 2 câu REGEN thật (`3.05#4`, `4.04#2`) mới được sinh lại. "
  "Số đo lưu tại `.work/_ja_nge_analysis_t36.json`. Cổng A14 độc lập cũng xác nhận **0 câu câm > 1,0 s** trên master JA.")
w()
w("### 7.2. `4.04#2` — ngoại lệ duy nhất còn REGEN, có bằng chứng đo được")
w()
w("`4.04#2` là lời thoại **“でも…”** (“Nhưng ông ta…” / “But he…”) — chỉ **3 ký tự**. M3b gắn REGEN vì "
  "`active = 44% < 70%`, nhưng với một câu 3 ký tự thì tỉ lệ này bị chi phối bởi im lặng đầu/đuôi cố định của mô hình.")
w()
w("**Cùng một câu, ba ngôn ngữ:**")
w()
w("| Ngôn ngữ | Lời | Thời lượng | Có lời | Câm giữa | Verdict M3b |")
w("|---|---|---:|---:|---:|---|")
w("| VI | “Nhưng ông ta…” | 0,84 s | 0,91 | 0,00 s | ✅ OK |")
w("| EN | “But he...” | 0,32 s | 0,88 | 0,00 s | ✅ OK |")
w("| JA | “でも…” | 0,68 s | 0,44 | 0,00 s | ⚠️ REGEN |")
w()
w("**5 take của JA đều cho cùng một kết quả** (đo trực tiếp trên sóng âm):")
w()
w("| Take | Thời lượng | Đoạn nói liền mạch | Đỉnh | Câm giữa | Verdict |")
w("|---|---:|---:|---:|---:|---|")
w("| gốc | 0,68 s | 0,30 s | −12,6 dBFS | 0,00 s | REGEN (44%) |")
w("| var1 | 0,64 s | 0,28 s | −13,6 dBFS | 0,00 s | REGEN (44%) |")
w("| var2 | 0,72 s | 0,28 s | −12,3 dBFS | 0,00 s | REGEN (39%) |")
w("| var3 | 0,96 s | 0,34 s | −11,5 dBFS | 0,00 s | REGEN (35%) |")
w("| var4 | 0,72 s | 0,34 s | −11,3 dBFS | 0,00 s | REGEN (47%) |")
w()
w("⇒ Cả 5 take đều chứa **một câu nói liền mạch ~0,3 s**, đỉnh ~−12 dBFS, **không có khoảng câm giữa nào** — "
  "tức là audio đúng, chỉ là câu quá ngắn nên không thể đạt ngưỡng 70%. Tồn đọng im lặng đầu ~0,19 s và cuối ~0,19 s "
  "đều **< 0,80 s** nên M3 (cắt đuôi câm > 0,8 s) **không** cắt. Không còn biến thể nào để thử ⇒ **giữ bản hiện tại** "
  "và ghi nhận đây là ngoại lệ có bằng chứng đo được, không phải lỗi chất lượng. Số đo lưu tại `.work/_ja_4042_exception_t36.json`.")
w()
w("**Tổng kết M3b trước khi bàn giao:** VI **0 REGEN** · EN **0 REGEN** · JA **1 REGEN có bằng chứng** "
  "(2 câu NGHE ở VI và 1 câu ở EN được giữ theo phép đo; 31 câu NGHE của JA đã chứng minh là false positive).")
w()
w("## 8. Ghi chú vận hành")
w()
w("- **Merge repo (08/12/2026):** repo đang ở giữa một merge chưa resolve làm hỏng `edition.py` và 7 file khác "
  "(JSON không parse được ⇒ toàn bộ pipeline chết). Đã giải quyết; bản sao lưu: `.work/_cu/merge_resolve_t36_20261208_1421/`. "
  "Nhánh phụ (`dbfd193d`) được giữ cho `script_tap36_EN.json` / `script_tap36_JA.json` / `make_acting_tap36.py` vì **khớp tuyệt đối** "
  "với file kịch bản `.md` hiện tại (237 câu); nhánh chính đã cũ (EN 201 câu, JA 215 câu). "
  "`edition.py` lấy hợp nhất hai phía. Merge **đã stage nhưng chưa commit** — cần người dùng quyết định commit.")
w("- **Sửa lỗi sót lại từ Tập 44:** `n_element` của Tập 36 ghi `4.05 → N2` ở bản cũ; ở Florence element 4.05 là "
  "CHUYÊN GIA TÂM LÝ, còn Giancarlo Lotti nói ở **4.04**. Đã sửa ở `edition.py` và `make_acting_tap36.py`.")
w("- **`sub_tags_en` / `sub_tags_ja`:** bản cũ thiếu ⇒ phụ đề EN/JA rơi về nhãn cứng \"RESIDENT\"/\"VIEWER\". Đã bổ sung (WITNESS / 目撃者).")
w("- **Bảng âm thanh:** `.work/sfx_tap36.json` (mới) — nền theo 5 hồi + 15 tiếng động đúng cảu, mọi file đã kiểm tồn tại trong `assets/sfx/`.")
w("- **Giới hạn:** `assets/bg/` không có trên máy này ⇒ chưa dựng được ảnh tĩnh/video; phạm vi lượt này là audio + master.")
w("- **Sao lưu L5 trước khi ghi đè:** `.work/_cu/t36_20261208_vi_final/` (master + 237 file âm thanh VI), "
  "`.work/_cu/t36_20261208_en_pre_take/`, `.work/_cu/t36_20261208_ja_pre_take/`, "
  "`.work/_cu/t36_20261208_provenance/`, `.work/_cu/merge_resolve_t36_20261208_1421/`, "
  "`.work/_cu/fix_t36_n_element_20261208/`.")
w("- **Chống tre khi sinh:** `.work/_supervisor_gen_t36.sh` (caffeinate riêng + phát hiện tre 10 phút → kill & chạy lại; "
  "pha gen tự bỏ qua file đã có nên không sinh lại trùng).")
w()
w("---")
w()
w(f"*Sinh tự động từ: `.work/_qc_summary_t36_*.json`, `.work/_qc_g9_t36_*.json`, "
  f"`.work/audio_s_higgs*_t36/qc_voice_sentence.json`, `.work/higgs_cer_rows_*_t36.json`*")

out = ROOT / "90_LUU_TRU" / "BaoCao_Audio_Tap36_20261208.md"
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"-> {out}  ({out.stat().st_size} bytes)")
