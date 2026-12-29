# QUY TẮC SỬ DỤNG HIGGS AUDIO v3 TRÊN MÁY MAC (APPLE SILICON) — BẢN 1 (02/11/2026)

> **Phạm vi áp dụng:** Dành cho mọi AI và kỹ thuật viên vận hành mô hình sinh giọng nói **Higgs Audio v3** (`bosonai/higgs-audio-v3-tts-4b` / `bosonai/higgs-tts-3-4b`) trên các dòng máy Mac sử dụng chip Apple Silicon (M1/M2/M3/M4) trong dự án kênh Amber Eyes.
> **Văn bản gốc liên quan:** `AGENTS.md`, `00_TIEU_CHUAN/QUY_TAC_AUDIO_HIGGS.md` (bản Kaggle), `00_TIEU_CHUAN/QUY_TAC_GIONG_MAU_VOXCPM2.md`.
> **Cơ sở thực nghiệm:** Xây dựng từ quy trình sản xuất thực tế thành công 100% trên **Mac mini M2 (RAM 16 GB)** cho Tập 04 EN (163 câu) và Tập 05 EN (164 câu), giải quyết triệt để vấn đề tràn bộ nhớ (memory bottleneck), đạt tốc độ ~6–7 s/câu và chất lượng kiểm định chuẩn công nghiệp.

Từ khoá bắt buộc: **PHẢI** · **CẤM** · **NÊN** (tuân thủ nguyên tắc dự án).

---

## 0. Tóm tắt cốt lõi (1 phút đọc)

| # | Luật sống còn trên Mac | Vì sao & Lỗi thực tế đã khắc phục |
|---|---|---|
| **M1** | **BẮT BUỘC Pre-encode giọng mẫu 1 lần duy nhất cho mỗi vai** | Nếu gọi `encode_reference_audio` lặp lại trong vòng lặp sinh câu, Unified Memory bị dồn ứ (leak) làm máy tràn RAM và tốc độ chậm gấp 3 lần. |
| **M2** | **Tách biệt pha sinh TTS (MLX) và pha kiểm tra chất lượng (Whisper + UTMOS)** | Chạy đồng thời cả 3 mô hình lớn trên 16 GB Unified Memory sẽ gây cạnh tranh tài nguyên và swap ổ cứng. Sinh xong toàn bộ WAV $\to$ mới khởi động QC. |
| **M3** | **BẮT BUỘC cắt đuôi câm (`trim_silence_tail`) $> 0.8\text{ s}$ ở ngưỡng $-45\text{ dBFS}$** | Higgs Audio v3 thường sinh phần câm tĩnh dài 1.0–3.5 s ở cuối câu. Không cắt sẽ làm timeline phình to giả tạo, lệch khớp với kịch bản và video. |
| **M3b** | **BẮT BUỘC kiểm TỪNG FILE CÂU bằng `.work/qc_voice_sentence.py` ngay sau khi sinh (trước Bước 4) — câm ở ĐẦU/GIỮA/CUỐI, không chỉ đuôi.** Câm = dưới max(−45 dBFS, mức nói trung vị − 30 dB). **REGEN** (sinh lại variant khác): câm giữa > 1,0 s · có lời < 70 % · [`--asr`] từ cuối Whisper cách cuối file > 0,8 s hoặc 2 từ cách > 1,5 s. **TRIM** (`--fix`): câm đầu > 0,5 s / đuôi > 0,8 s ⇒ còn 0,1 / 0,3 s + fade 30 ms, bản gốc lưu `_truoc_trim/`. **NGHE**: dài > 1,6 × dự kiến ⇒ nghe kiểm. Xuất `qc_voice_sentence.json` (số đo + sha256) + `regen_ids.txt` — **chép cả 2 file sang Windows cùng WAV**. Exit 1 ⇒ CẤM giao | Tập 10 EN: file câu chứa **21–26 s không có lời** (12/11: câu 2.06#3–#6; 15/11: sau câu 2.08#1) ⇒ master mất giọng, CER/UTMOS/LUFS/V4 vẫn xanh. `trim_silence_tail` (M3) dò ngược từ cuối và **dừng ở cửa sổ 20 ms đầu tiên ≥ −45 dB** ⇒ 1 tiếng tách/xì ở đuôi là thoát, và không xét câm đầu/giữa. Thử trên bộ Tập 08 EN lưu trữ: bắt ngay câu 1.02#6 **47,6 s, chỉ 12 % có lời** |
| **M3c** | **Cờ "có lời < 70 %" CÓ THỂ LÀ HIỆN TƯỢNG ĐO — phải xác minh bằng 2 phép độc lập trước khi sinh lại vô hạn.** Với giọng trầm (F0 ≲ 90 Hz, vai D `D_NEW_subbass-husky` ~80 Hz) nhiều khung 20 ms rất nhỏ nhưng **không câm**. Phép xác minh: (1) **đo khoảng câm thật bên trong file** — nếu max gap ≤ 1,0 s thì tiêu chí lỗi thật **không** bị vi phạm; (2) **NGHE** (model đa phương thức `audios_understand` hoặc tai người) — đủ chữ, không lặp, không cắt ghép. Nếu cả 2 đạt ⇒ giữ bản đó, ghi rõ "hiện tượng đo" trong báo cáo, **CẤM** sinh lại hàng loạt (A15). | Tập 43 VI (08/12/2026): câu `2.08#2` bị gắn REGEN với lý do "có lời 66 %" qua **4 take liên tiếp** (65,8 → 61,3 %), nhưng đo thật cho thấy max gap trong file chỉ **0,56 s** (ngưỡng lỗi: > 1,0 s) và nghe thì rõ, đủ chữ ⇒ là hiện tượng đo của giọng trầm, **không phải lỗi TTS**. Cùng lúc, câu `3.02#2` chỉ bị gắn **NGHE** (cảnh báo, không REGEN) nhưng nghe thật lại phát hiện **lặp + cắt ghép** (dur 11,4 s) ⇒ cờ NGHE cũng phải nghe thật, không được bỏ qua. **Bài học: cả REGEN lẫn NGHE đều cần NGHE THẬT trước khi quyết định.** |
| **M4** | **CẤM mọi thẻ `<|emotion:...|>`** | Thẻ cảm xúc làm F0 giọng nam vọt lên quãng tám (110 Hz $\to$ 220 Hz), biến Host/Điều tra viên thành giọng nữ. Cảm xúc kịch tính được tạo qua nhịp nghỉ kịch bản và nhạc nền. |
| **M6** | **Tối thiểu 30 phút kiểm tra tiến trình 1 lần (Quy tắc L11)** | Khi chạy sinh audio dài hàng trăm câu, AI PHẢI kiểm tra log định kỳ mỗi 30 phút (tiến độ câu, tốc độ gen, CER Whisper, cảnh báo kẹt vòng lặp multi-take). Tuyệt đối không để tiến trình chạy thả nổi không giám sát. |
| **M7** | **CẤM 2 tiến trình Higgs chạy SONG SONG — kể cả khi chờ quá thời gian.** Hàm `wait_for_free_higgs()` phải chờ tới **6 giờ** và khi hết giờ thì **DỪNG HẲN (exit 1)**, KHÔNG được "vẫn tiếp tục". | Tập 43 (08/12/2026): bản cũ `wait_for_free_higgs(max_wait_s=3600)` hết giờ chờ sau **60 phút** rồi **vẫn tiếp tục sinh** ⇒ 2 tiến trình cùng ghi WAV + cùng ghi `higgs_manifest.json` (mất dòng manifest, đè audio, tranh GPU). Đã vá: `max_wait_s = 6*3600` + `raise SystemExit(1)` khi hết giờ. **Cách tránh:** chạy MỘT tiến trình gen; nếu cần chạy lại thì đợi tiến trình cũ thoát hẳn (`pgrep -f generate_higgs_prod` rỗng) rồi mới khởi động. |
| **M3d** | **Phải phát hiện lỗi "ĐỌC THỪA TỪ" ở đuôi câu (hallucination) — M3b KHÔNG bắt được loại lỗi này.** M3b đo đuôi **CÂM** bằng mốc thời gian từ Whisper; lỗi đọc thừa từ thì đuôi **không câm** ⇒ M3b vẫn trả `OK`. Dấu hiệu: **CER cao bất thường ở câu ngắn** + ASR có phần dư ngoài kịch bản. Cách bắt: (1) so **số từ** ASR với số từ kịch bản (nhiều hơn ⇒ nghi ngờ); (2) **NGHE THẬT** phần đuôi (model đa phương thức `audios_understand`, prompt hỏi rõ "có từ thừa ở cuối không"); (3) **sinh take mới** cho câu bị nghi ngờ, rồi nghe lại. Quét tự động: `.work/_t43_scan_extra.py <lang>` (so token + lọc CER ≥ 5 %) — nhưng với VI/JA (CER nền cao) phải **NGHE** mọi câu bị nghi ngờ, không được kết luận chỉ từ số đo. | Tập 43 EN (08/12/2026): element 4.09 (3 tầng hối hận) sinh 3 câu có **đọc thừa từ ở đuôi**: `4.09#4` thêm "K" · `4.09#6` thêm "Sever nuer" (CER 31,58 %) · `4.09#9` thêm "and decease". **M3b trả `OK` cho cả 3 câu** (đuôi không câm) ⇒ nếu chỉ tin M3b thì 3 lỗi lọt vào master. Nghe thật đã bắt được cả 3. Kết quả nghe cũng phân định được `4.09#2` (CER 15,79 %) là **sạch** — chỉ là lỗi ASR "First tier"→"First tear" ⇒ **CER cao KHÔNG đồng nghĩa lỗi TTS**, phải nghe mới biết. |
| **M3g** | **Phán đoán bằng model đa phương thức về "đầu câu có bị cắt không" là KHÔNG ĐÁNG TIN — model tự mâu thuẫn. Phải dùng phép đo TẤT ĐỊNH.** | Tập 43 (08/12/2026): cùng MỘT file VI, cùng MỘT prompt "nghe toàn câu + chép nguyên văn + đánh giá âm đầu", hai lần cho **kết quả ngược nhau**: `2.06#1` → lần 1 *"chỉ nghe thấy phần vần …ưới"* (CUT) rồi lần 2 *"âm đầu đầy đủ, rõ ràng"* (OK); `1.02#1` → OK rồi CUT; `1.02#12` → OK rồi CUT. Ngoài ra **bộ lọc an toàn chặn ~45/240 câu VI và ~45/240 câu JA** ⇒ không phủ được toàn bộ. ⇒ **KHÔNG được kết luận lỗi đầu-câu chỉ từ lời model.** Phép đo chuẩn: **Whisper CHẠY LOCAL trên crop 2,5 s ĐẦU file** (không có ngữ cảnh câu để "đoán bù" từ bị cắt) rồi so vị trí đoạn chép trong kịch bản: offset = 0 ⇒ đầu đầy đủ; offset > 0 ⇒ đầu bị cắt. Script: `.work/_t43_whisper_head.py <lang>`. **Ghi nhớ thêm: khi phải dùng connector vì không có công cụ cục bộ, PHẢI chạy lại 2 lần trên cùng file và chỉ giữ kết luận cả 2 lần khớp nhau.** |
| **M3e** | **Phải phát hiện lỗi "ĐẦU CÂU BỊ CẮT MẤT" (truncated beginning) — KHÔNG phép đo nào bằng văn bản bắt được.** Higgs v3 đôi khi **cắt mất âm đầu của từ đầu tiên**; Whisper **tự điền chỉnh** từ bị cắt theo ngữ cảnh ⇒ **CER = 0 %**, **M3b = OK**, **không có phép đo văn bản nào** phát hiện được ⇒ **bắt buộc NGHE THẬT phần đầu câu**. Cách bắt: **cắt ~2,5 s đầu file** rồi nghe/chép lại đoạn đó (model phải nói đúng cái nó nghe: "…しんが", "…ưới", "…uing"). **CỔNG CHUNG (dùng cho mọi tập × ngôn ngữ): `python3 .work/qc_head_gate.py --lang <vi|en|ja> --dir <audio_s_higgs…> --manifest <tts_manifest…> [--tail] [--ids …]`** — đo toàn bộ câu bằng Whisper cục bộ (offset đầu câu), exit 1 khi còn CUT/EXTRA, xuất `regen_head_ids.txt`; `--selftest` kiểm logic. Các script `_t43_*` bên dưới chỉ là bản gốc của Tập 43, không dùng cho tập mới. Quét tự động (bản Tập 43): `.work/_t43_fullscan.py <lang>` (nghe toàn câu) + `.work/_t43_cropscan.py <lang>` (dự phòng cho câu bị lọc chặn) + `.work/_t43_whisper_head.py <lang>` (bản tất định, ưu tiên). | Tập 43 (08/12/2026) — lỗi có ở **cả 3 ngôn ngữ**: JA 90/240 (37,5 %), VI ~117/240 (48,8 %), EN ~28/240 (11,7 %) bị gắn cờ. **M3b trả `OK` cho tất cả** (đuôi không câm) và **CER trung vị JA chỉ 11,11 %** ⇒ lỗi này lọt vào master nếu chỉ tin M3b+CER. **Không phải lỗi payload** (đã kiểm: không ký tự thừa đầu câu) ⇒ là hành vi của mô hình ⇒ phải **sinh take mới** (G14(b), cùng giọng mẫu ⇒ không phá G8/G13) và **chọn take có đầu sạch**. |

| **M3f** | **Quét "đọc thừa từ" bằng ĐẾM TỪ chỉ đúng cho VI/EN — VỚI JA phải dùng CĂN CHỈNH KÝ TỰ.** Whisper tự chèn khoảng trắng trong tiếng Nhật ⇒ mọi câu JA đều "thừa từ" ⇒ **46/240 câu bị cờ giả**. Script đúng cho JA: `qc_head_gate.py --tail` (căn chỉnh ký tự; bản gốc Tập 43: `.work/_t43_extra_tail.py <lang>`) (chuẩn hoá kana + số rồi `difflib` dò khối `insert`/`replace` ở **cuối** chuỗi hyp). | Tập 43 (08/12/2026): `_t43_scan_extra.py ja` báo 46/240 câu nghi ngờ, nhưng nghe thật cho thấy toàn bộ chỉ là lệch kanji/kana của Whisper ⇒ **0 câu đọc thừa thật**. `_t43_extra_tail.py` (căn chỉnh ký tự) ⇒ JA **0/240**, VI **1/240** (lỗi ASR "bốn"→"dreamturd"), EN **1/240** (ASR thêm " in tia") ⇒ **0 lỗi thành phẩm** ở cả 3 ngôn ngữ. Bài học: **đếm token chỉ là chỉ báo**, phải xác minh bằng phép đo khác (M3c/M3d/M3e). |
| **M3h** | **Phải phát hiện lỗi "CẮT ĐÚNG RANH GIỚI TỪ" ở đầu câu — M3e/M3g KHÔNG bắt được.** Higgs v3 cắt mất từ đầu tiên ("The moment…" → "moment…") thì âm đầu nghe vẫn TRỌN VẸN (đầu của một từ) ⇒ câu hỏi "âm đầu có bị cắt giữa từ không?" trả lời **OK** ⇒ lọt vào master. Phép đo bắt buộc: **hỏi thẳng từ đầu tiên của kịch bản có mặt ở đầu audio không** (`HAS_WORD: YES/NO` + `FIRST_WORD`) ⇒ **2 vòng độc lập, cả 2 phải YES**. Cổng chung `qc_head_gate.py` (offset ≥ 2 ⇒ CUT bắt cả cắt đúng ranh giới từ, không cần connector). Hỏi connector chỉ là phép phụ — script Tập 43: `.work/_t43_takecheck2.py <lang> <vartag> <ids>` (gộp ONSET + HAS_WORD trong 1 lần gọi) hoặc `.work/_t43_wordprobe.py <lang> <vartag> <ids>`. Kèm **căn chỉnh vị trí** chép nguyên văn với kịch bản (`offset > 0` ⇒ đầu bị cắt). | Tập 43 (08/12/2026): câu hỏi "bắt đầu giữa từ?" cho **10/36 take JA** và **17/31 take EN** kết luận OK, nhưng probe từ đầu cho thấy âm thanh **thật sự thiếu từ đầu**: `そして`→`して`, `残され`→`こされた`, `鉄格子`→`ちとうごうし`, `第一に`→`いちに`, `The moment…`→`Moment…`, `Within…`→`thin…`, `I know…`→`know…` ⇒ **lỗi cắt ở ranh giới từ**. Hai phép đo độc lập (chép nguyên văn + hỏi HAS_WORD) **cùng kết luận** ⇒ đáng tin. ⇒ **Tiêu chí nhận take mới: 2 lần nghe ONSET = OK VÀ 2 vòng probe HAS_WORD = YES.** Bài học thêm: **sinh lại KHÔNG bảo đảm tốt hơn bản gốc** — có câu bản gốc còn tốt nhưng take sinh lại lại hỏng ⇒ chỉ thay thế file khi take mới đạt đủ tiêu chí, nếu không **giữ bản gốc**. |
| **M8** | **Clip giọng mẫu PHẢI có khoảng 150 ms lặng ở đầu nếu giọng đó làm câu vào tiếng ngay (≤ 10 ms).** Tạo bản `_PAD150` riêng, không ghi đè clip gốc; đo lại cao độ (G8/G9). Tìm clip đúng bộ ngôn ngữ, CẤM glob giữa các bộ. Cổng `qc_head_gate.py` dùng base + small. Tập 52 còn thêm thẻ `<\|prosody:pause\|> ` ở đầu câu khi gửi Higgs (EN/JA từ lượt đầu, VI ở các vòng sinh lại); `text` trong manifest và phụ đề không chứa thẻ. | Thử nghiệm 24/12/2026: câu nghi mất đầu 10/40 → 3/40; một lượt chạy Tập 52 phải bỏ vì lấy nhầm Host bộ KO. `90_LUU_TRU/BaoCao_ThuNghiem_DauCau_GiongMau_20261224.md` |
| **M5** | **Mô hình UTMOSv2 trên Mac BẮT BUỘC đặt `device="cpu"`** | PyTorch trên macOS không có CUDA; nếu không chỉ định `device="cpu"`, UTMOSv2 sẽ mặc định gọi `cuda:0` và crash `AssertionError`. |

> [!IMPORTANT]
> **Vì sao qua nhiều lớp kiểm tra mà audio vẫn có thể mất tiếng (4 điểm mù cần nhớ):**
> 1. **Lỗi ngẫu nhiên của TTS + giới hạn của `trim_silence_tail` (M3):** Higgs đôi khi sinh khoảng câm dài (21–26 s) ở giữa/đầu câu; `trim_silence_tail` chỉ cắt đuôi và dừng ngay khi gặp tiếng tách/nhiễu $\ge -45\text{ dBFS}$.
> 2. **Nhạc nền che lấp ở cổng V4:** Cổng V4 đo trên master đã trộn nhạc nên nhạc nền lấp mất khoảng lặng giọng.
> 3. **CER & stems giả không bắt được mất giọng:** CER chỉ đo nội dung chữ; `make_pseudo_stems.py` cắt từ master có sẵn nhạc nên không thay thế được kiểm tra mất giọng (phải dùng `qc_master_voice_presence.py`).
> 4. **Lệch lượt trộn / dùng lại ASR cũ:** Dùng kết quả ASR của kịch bản cũ hoặc `stems` / `timeline` / `master` lệch lượt trộn (`mtime` cách nhau $> 120\text{ s}$) sẽ cho kết quả xanh giả.
>
> $\Rightarrow$ Luôn chạy đủ **2 tầng**: `qc_voice_sentence.py --fix --asr` trên máy TTS (M3b) và `qc_voice_gap.py` trên stems giọng gộp sau `build_audio3.py` (`AGENTS.md` A14).

---

## 1. Môi trường phần cứng và Cài đặt phần mềm

### 1.1 Yêu cầu phần cứng
- **Máy:** Apple Silicon Mac (M1, M2, M3, M4) — tối thiểu 16 GB Unified Memory.
- **Hệ điều hành:** macOS Sonoma hoặc macOS Sequoia.
- **Python:** Python 3.11 hoặc 3.12 trong môi trường ảo độc lập (ví dụ `/Users/duonganhhai/ai/.venv`).

### 1.2 Các gói phần mềm cốt lõi
```bash
# Thư viện MLX cho Apple Silicon
pip install mlx mlx-audio

# ASR & Đo CER
pip install faster-whisper "av<14"  # Thay thế openai-whisper bằng faster-whisper CTranslate2

# Đo độ tự nhiên MOS (UTMOSv2)
pip install git+https://github.com/sarulab-speech/UTMOSv2.git
pip install librosa timm torchaudio
```

### 1.3 Bản vá bắt buộc trên macOS (UTMOSv2 Download Patch)
Mặc định gói `utmosv2` gọi lệnh shell `wget` để tải trọng số, nhưng macOS không có sẵn `wget`.
- **Cách khắc phục:** Sửa file `.../site-packages/utmosv2/utils/_download.py`:
  - Thay thế lệnh gọi `subprocess.run(["wget", ...])` bằng `urllib.request.urlretrieve` hoặc `curl -sSL`.
  - Checkpoint tự động lưu tại `~/.cache/utmosv2/models/fusion_stage3/fold0_s42_best_model.pth`.

---

## 2. Quản lý Bộ nhớ & Tối ưu hóa MLX trên Mac 16GB

### 2.1 Cơ chế Pre-encoding (Tiết kiệm 70% thời gian)
Trong MLX Higgs Audio v3, hàm `encode_reference_audio` chuyển đổi file âm thanh mẫu thành các token biểu diễn giọng (audio codes).
- **Quy tắc:** Chỉ chạy 1 lần ở đầu script cho mỗi vai diễn, lưu vào biến `ref_cache[role] = (codes, ref_text, ref_name)`.
- Khi sinh câu thoại: Truyền trực tiếp `ref_audio_codes=codes` vào `model.generate()`.
- **Hiệu năng đo được trên Mac mini M2:**
  - Nạp mô hình `bosonai/higgs-audio-v3-tts-4b`: ~10.5 giây.
  - Pre-encode 5 giọng mẫu: ~15 giây tổng cộng (3 s/giọng).
  - Tốc độ sinh câu: trung bình **6.0 – 7.5 giây/câu** (thay vì 18–25 s nếu phải encode lại).
  - Cả tập 164 câu hoàn tất trong **~18 phút**.

### 2.2 Quản lý Tiến trình (Process Isolation)
- **Không khởi tạo lại model:** Giữ biến `model = load_higgs(...)` trong suốt quá trình sinh của tập.
- **Giải phóng bộ nhớ trước khi QC:** Khi sinh xong 100% file `.wav`, thoát script sinh hoặc xóa biến model và dọn rác trước khi nạp mô hình Whisper và UTMOSv2.

---

## 3. Quản lý Giọng mẫu Tham chiếu (VoxCPM2)

### 3.1 Phân định Thư mục Tiếng Anh & Tiếng Việt
Tuân thủ nghiêm ngặt nguyên tắc độc lập ngôn ngữ (quy tắc 31/10/2026):
- **Bộ tiếng Anh (EN):**
  - Thư mục: `assets/voice_ref_voxcpm2_en/` và `.work/kaggle_higgs/dataset_voxcpm2_en/`
  - Bảng gán vai: `.work/g9_role_map_EN.json`
  - Tên file: `H_EN.wav`, `D_EN.wav`, `C_EN.wav`, `N1_EN.wav`, `N2_EN.wav`
- **Bộ tiếng Việt (VI):**
  - Thư mục: `assets/voice_ref_voxcpm2/`
  - Bảng gán vai: `.work/g9_role_map.json`
  - Tên file: `H.wav`, `D3_SH.wav`, `C2_AB03.wav`, `W6_LOW.wav`, `W5_HIGH.wav`
- **CẤM:** Không được copy, đổi tên hay ghi đè clip giữa 2 bộ.

### 3.2 Chuẩn hóa File Giọng Mẫu
Mọi file giọng mẫu đưa vào Mac đều **PHẢI** đạt chuẩn kỹ thuật:
- **Định dạng:** WAV mono, tần số lấy mẫu đúng **24,000 Hz**, 16-bit PCM.
- **Thời lượng:** Từ **5.0 s đến 10.0 s** (tốt nhất là 6–8 s). Quá ngắn (< 3 s) Higgs không học đủ âm sắc; quá dài (> 12 s) gây tốn bộ nhớ đệm.
- **Độ lớn:** Chuẩn hóa $-18\text{ LUFS}$, true peak $\le -1.5\text{ dBFS}$.
- **File văn bản kèm theo:** Mỗi file `.wav` bắt buộc có file `.txt` cùng tên chứa chính xác 100% nội dung chữ được đọc trong file âm thanh mẫu.

---

## 4. Quy tắc Sinh Âm thanh & Prompting

### 4.1 Thẻ điều khiển được phép và bị cấm
- **CẤM:** Thẻ cảm xúc dạng `<|emotion:sadness|>`, `<|emotion:surprise|>`, `<|emotion:anger|>`.
  - *Hậu quả đã chứng minh:* Làm vọt F0 giọng nam lên $200–250\text{ Hz}$, phá vỡ ranh giới nhận diện nhân vật (G9).
- **ĐƯỢC PHÉP:** Thẻ ngắt nhịp `<|prosody:pause|>`:
  - Chỉ đặt sau dấu hai chấm `:` trước câu trích dẫn quan trọng, hoặc trước các tiêu đề/thuật ngữ then chốt (ví dụ: `The first mechanism: <|prosody:pause|> Absolute Compartmentalization.`).
  - Không lạm dụng thẻ ngắt giữa câu thông thường.

### 4.2 Thiết lập Tham số sinh chuẩn trên MLX
```python
res = list(model.generate(
    text=text,
    ref_audio_codes=codes,
    ref_text=ref_text,
    temperature=0.8,
    top_p=0.95,
    seed=seed,
    fade_in_ms=30.0,
    fade_out_ms=15.0
))
```
- **Hạt giống ngẫu nhiên (Seed):** Phải tạo có tính chất tiền định (deterministic) dựa trên mã câu và lượt sinh (variant):
  ```python
  seed = int(hashlib.sha256(f"{sid}|{role}|{ref_name}|0.8|{variant}".encode()).hexdigest()[:8], 16)
  ```
  Giúp tái tạo chính xác 100% file âm thanh khi cần dựng lại.

---

## 5. Xử lý Hậu kỳ Từng Câu (Post-processing)

### 5.1 Cắt tỉa đuôi câm (`trim_silence_tail`)
Higgs Audio v3 sinh âm thanh thường để lại khoảng lặng kéo dài sau khi đọc hết chữ.
- **Thuật toán bắt buộc:**
  1. Quét từ cuối file âm thanh ngược về trước theo các cửa sổ 20 ms.
  2. Xác định điểm cuối cùng có độ lớn $\ge -45\text{ dBFS}$ (hoặc $-50\text{ dBFS}$).
  3. Nếu phần câm phía sau dài $> 0.8\text{ s}$: Cắt bỏ phần dư thừa, chỉ giữ lại đúng $0.3\text{ s}$ đệm tự nhiên.
  4. Áp dụng $30\text{ ms}$ fade-out ở đuôi cắt để triệt tiêu tiếng click/pop.

---

## 6. Kiểm soát Chất lượng (QC) & Tiêu chuẩn Vượt qua

### 6.1 Đo Tách bạch Cao độ (Quy tắc G9)
- Sau khi sinh, đo F0 trung vị (Hz) của toàn bộ file audio của từng vai bằng thuật toán autocorrelation hoặc YIN.
- **Công thức tính khoảng cách nửa cung:**
  $$\Delta = 12 \times \log_2\left(\frac{F0_2}{F0_1}\right)$$
- **Tiêu chuẩn ĐẠT:** Mọi cặp vai xuất hiện liền kề nhau phải cách nhau **$\ge 4.0\text{ nửa cung}$**.
- *Bảng chuẩn thực nghiệm (Tập 04 & 05 EN trên Mac):*
  - Điều tra viên (D · Sói): $84–89\text{ Hz}$
  - Host (H · Cú): $110–113\text{ Hz}$ ($\Delta_{\text{D}\to\text{H}} \approx 4.9–5.1\text{ nc}$ ✅)
  - Nhân chứng (N1 · Cừu): $160–165\text{ Hz}$ ($\Delta_{\text{H}\to\text{N1}} \approx 6.6\text{ nc}$ ✅)
  - Chuyên gia (C · Cáo): $189–200\text{ Hz}$ ($\Delta_{\text{H}\to\text{C}} \approx 9.0\text{ nc}$ ✅)
  - Khách mời (N2 · Mèo): $220–240\text{ Hz}$

### 6.2 Đo Tỉ lệ Lỗi Ký tự (Whisper CER)
- Sử dụng mô hình `faster-whisper` (`base` model, CTranslate2 đa luồng chạy CPU qua adapter `whisper_fast`).
- Chuẩn hóa văn bản trước khi so sánh qua thư viện `en_cer` (bỏ dấu câu, chuyển chữ hoa/thường).
- **Tiêu chuẩn ĐẠT:**
  - CER trung vị toàn tập: **$0.00\%$**.
  - CER trung bình toàn tập: **$< 2.0\%$** (Tập 04 đạt 1.34%, Tập 05 đạt 1.04%).
- **Lưu ý phân biệt lỗi ASR:**
  - *Lỗi chấp nhận được (Không phải lỗi đọc):* ASR nghe tên riêng có phiên âm tương đồng ("Rader" $\to$ "Raider", "Rawson" $\to$ "Rossin", "Beattie" $\to$ "Beatie") hoặc số thứ tự (`19th` $\to$ `19`).
  - *Lỗi bắt buộc sinh lại:* Mất chữ đầu câu, nuốt từ khóa chính, nói lặp từ.

### 6.3 Đo Độ Tự Nhiên (UTMOSv2 MOS)
- Sử dụng mô hình `sarulab-speech/UTMOSv2` (`wav2vec2-base` + stage3 checkpoint).
- Chạy đánh giá trên CPU: `utmos_model.predict(input_path=..., device="cpu")`.
- **Tiêu chuẩn ĐẠT:** Điểm MOS trung bình toàn tập phải đạt **$\ge 3.0 / 5.0$** (Thực tế trên Mac đạt $3.37 – 3.46$, dải điểm từ $2.11$ đến $4.09$).

### 6.4 Tối ưu hóa Vòng 2 (Multi-take Optimization)
- **Cơ chế kích hoạt theo ngôn ngữ (Tối ưu hóa tránh bẫy Whisper CPU):**
  - **Tiếng Anh (EN):** Kích hoạt Multi-take khi $\text{CER} > 2.0\%$ (Whisper Base nhận diện tiếng Anh chuẩn xác, tỷ lệ tái sinh chỉ ~10–15% số câu).
  - **Tiếng Việt (VI) & Tiếng Nhật (JA):** Kích hoạt Multi-take khi $\text{CER} > 15.0\%$.
    - *Lý do kỹ thuật:* Whisper Base trên CPU không phân biệt chuẩn các dấu thanh, danh từ riêng nước ngoài phiên âm hoặc dạng chính tả tự do (hòa/hoà, kanji/hiragana), khiến CER nền thường dao động 8–12% dù âm thanh Higgs đọc chuẩn 100%. Nếu đặt ngưỡng $2\%$, script sẽ tái sinh gần như toàn bộ tập (269/272 câu ở Tập 11), làm lãng phí 1–2 giờ vô ích. Ngưỡng $> 15\%$ cô lập chính xác các câu thật sự có lỗi vấp, nuốt chữ hoặc lặp âm.
- Tự động sinh bổ sung Variant 1 (seed mới) cho các câu vượt ngưỡng.
- So sánh kết quả Whisper CER giữa Variant 0 và Variant 1:
  - Nếu Variant 1 có CER thấp hơn $\to$ Tự động ghi đè file chính thức và cập nhật manifest.

---

## 7. QUY TRÌNH TẠO AUDIO CHÍNH THỨC trên Mac (từ 25/12/2026, người dùng chốt)

Áp dụng cho mọi tập mới. Rút từ Tập 52; số liệu: `90_LUU_TRU/BaoCao_QC_Audio_Tap52_20261225.md`.

### 7.1 Chuẩn bị (một lần mỗi tập)

| # | Việc | Đạt khi |
|---|---|---|
| 1 | Kịch bản VI/EN/JA đã được người dùng duyệt (H23, K1–K10, V9) | Cùng mã câu ở 3 bản |
| 2 | Khai tập trong `.work/edition.py` (`EPISODES["XX"]`, gồm `n_element` cho vai N1/N2); tách câu ra `script_tapXX{,_EN,_JA}.json` | `qc_script_vs_kichban.py` ĐẠT |
| 3 | Diễn xuất `acting_tapXX{,_EN,_JA}.json` (nhịp nghỉ A13), tiếng động `sfx_tapXX.json` | Đủ 3 file diễn xuất, 0 mã câu lạ |
| 4 | Bảng gán vai `g9_role_map{,_EN,_JA}_tXX.json`. Giọng làm câu vào tiếng ngay thì dùng clip `_PAD150` (M8) | Mọi clip và file `.txt` tồn tại trong đúng bộ ngôn ngữ |
| 5 | Chép `generate_higgs_prod_t52.py` thành `generate_higgs_prod_tXX.py`: đổi mọi `t52`, `Tap52`, `tap52`, `Tập 52`, `"52"`, `ep52` và **`n_map`** (phải khớp `n_element`) | `grep -n 52` không còn sót |
| 6 | `run_audio_qc.py --ep XX --lang vi --dry-run` | In đủ các bước, không báo thiếu file |

### 7.2 Chạy

```bash
source /Users/duonganhhai/ai/.venv/bin/activate   # bắt buộc: python3 của Xcode (3.9) không nạp được Higgs (Tập 53)
nohup caffeinate -i python3 .work/run_audio_all.py --ep XX > .work/logs/run_tXX_all.log 2>&1 &
```

Chạy lần lượt VI → EN → JA (M7). Không chạy việc nặng khác cùng lúc. Kiểm log mỗi 30 phút (L11). Bị ngắt thì chạy lại đúng lệnh đó, máy làm tiếp từ chỗ dừng.

| Bước | Việc | Trượt thì |
|---|---|---|
| **0. Khoảng cách giọng (G16)** | Hai vai nói liền nhau cách ≥ 4 nửa cung, đo trên bản Higgs đọc. Giọng chưa có số đo: đọc thử 12 câu/vai, đạt thì dùng lại | **DỪNG trước khi sinh cả tập** |
| 1. Sinh giọng | Thẻ `<\|prosody:pause\|> ` đầu câu: EN/JA mọi lượt, VI ở các vòng sinh lại | |
| 2. Khoảng lặng (M3b) | Câm giữa câu, đuôi câm, tỉ lệ có lời | Lỗi cứng |
| 3. Sai chữ (CER) | Ngưỡng VI/JA 15%, EN 2% | Lỗi mềm |
| 4. Đầu và đuôi câu (M3e/M3h/M3f) | Mất chữ đầu, đọc thừa; Whisper base và small phải cùng báo | Lỗi cứng, cả 3 ngôn ngữ |
| 5. Sinh lại | Tối đa 3 vòng, chỉ nhận bản sạch hơn | |
| 6. Đo lại bộ cuối | Khoảng lặng (A16) và khoảng cách giọng | Lỗi cứng / G9 trượt |
| 7. Độ tự nhiên (UTMOS) | Chỉ ghi báo cáo, không chặn | |
| 8. Trộn master | Timeline, phụ đề, `build_audio3.py` | |
| 9. Bốn cổng master | Nhịp nghỉ, mất giọng, sóng giọng, nhạc intro | Ngôn ngữ đó CHƯA ĐẠT |

### 7.3 Kết thúc

- `KẾT QUẢ: vi ĐẠT · en ĐẠT · ja ĐẠT` ⇒ người dùng nghe duyệt master.
- `CHƯA ĐẠT` ⇒ đọc `.work/logs/run_audio_qc_<TAG>_ketqua.md`, chép các câu bị nêu tên cho người dùng nghe. CẤM báo "xong" khi còn lỗi cứng.
- Khoảng cách giọng trượt ⇒ gửi người dùng nghe đoạn hai vai nói liền nhau TRƯỚC khi đề xuất đổi giọng (phép đo chỉ xét cao độ). Nghe khác rõ ⇒ ghi cặp vào `.work/g9_cap_da_duyet.json`, mọi tập sau không bị chặn. Nghe giống ⇒ đổi giọng mẫu (L4, G13). Chỉ chấp nhận cho một tập: `run_audio_qc.py --ep XX --lang ja --accept-g9 "lý do"`. AI KHÔNG tự dùng cờ này.
- Đổi giọng sau khi đã sinh ⇒ dời thư mục `audio_s_higgs…_tXX` vào `.work/_cu/` và chạy `--fresh`; pha sinh chỉ so lời, không so giọng, nên file giọng cũ sẽ bị giữ lại.
- Ghi `provenance.json` (L7), cập nhật checklist trong `KeHoach_Video_TapXX.md`. Chưa dựng hình trước khi chốt audio (H14).

### 7.4 Các bước thủ công cũ (tham khảo khi luồng tự động hỏng)

> `run_audio_qc.py` (một ngôn ngữ): `python3 .work/run_audio_qc.py --ep XX --lang vi|en|ja --notify` chạy trọn bước 1–7 (gen → M3b → ASR → `qc_head_gate` → tối đa 3 vòng sinh lại + chọn take có xét đầu câu → A16 → UTMOS → finalize), có watchdog 30 phút (L11), chạy lại = chạy tiếp. Xem tình trạng: `.work/logs/run_audio_qc_<TAG>.status.json` · kết quả + danh sách cần nghe: `.work/logs/run_audio_qc_<TAG>_ketqua.md`. Exit 0 ĐẠT · 1 còn lỗi cứng (người quyết) · 2 lỗi vận hành. Cần script tập có `--phase` (mẫu: `generate_higgs_prod_t43.py`). `--dry-run` để xem trước lệnh. Tiêu chuẩn A11 #206.

```mermaid
flowchart TD
    A["Bước 1: Chuẩn bị Payload & Manifest (Kịch bản EN)"] --> B["Bước 2: Nạp Higgs & Pre-encode 5 Giọng mẫu (MLX)"]
    B --> C["Bước 3: Sinh Audio Hàng loạt (Variant 0) + Cắt tỉa đuôi câm"]
    C --> D["Bước 4: Đo Whisper CER & Sinh Vòng 2 cho câu CER > 2%"]
    D --> E["Bước 5: Chạy Kiểm định Hợp nhất Whisper CER & UTMOS MOS"]
    E --> F["Bước 6: Tính Timeline & Xuất Phụ đề SRT"]
    F --> G["Bước 7: Lập Báo cáo CanNghe.md & Cập nhật Kế hoạch Tập"]
```

1. **Bước 1 — Chuẩn bị kịch bản & manifest:**
   Khai báo tập trong `.work/edition.py`. Xuất file `.work/kaggle_higgs/higgs_payload_EN_tXX.json` và `.work/tts_manifest_EN_tXX.json`.
2. **Bước 2 & 3 — Chạy script sinh sản xuất:**
   Chạy `.work/generate_higgs_prod_tXXen.py`:
   - Nạp model MLX.
   - Pre-encode 5 giọng mẫu vào RAM.
   - Sinh lần lượt 164 câu, tự động cắt đuôi câm $> 0.8\text{ s}$ @ $-45\text{ dBFS}$.
   - **Bước 3c (M3e/M3h/M3f, bắt buộc):** `AE_EP=XX AE_LANG=en python3 .work/qc_head_gate.py --lang en --dir .work/audio_s_higgs_EN_tXX --manifest .work/tts_manifest_EN_tXX.json --tail` ⇒ **0 CUT, 0 EXTRA**; câu trong `regen_head_ids.txt` sinh lại variant khác, rồi chạy lại với `--ids` đến khi ĐẠT. UNKNOWN: nghe tay, không được báo "sạch". Chạy sau bước 3b.
   - **Bước 3b (M3b, bắt buộc):** tắt MLX rồi chạy `AE_EP=XX AE_LANG=en python3 .work/qc_voice_sentence.py --dir .work/audio_s_higgs_EN_tXX --manifest .work/tts_manifest_EN_tXX.json --fix --asr`. Câu trong `regen_ids.txt` ⇒ sinh lại variant 1, 2… ⇒ chạy lại đến khi **0 REGEN, 0 TRIM**; câu NGHE ⇒ nghe tay. Giao sang Windows: WAV + `qc_voice_sentence.json` + `regen_ids.txt` (rỗng).
3. **Bước 4 — Đo CER ban đầu & Chạy Multi-take vòng 2:**
   Tự động sinh thêm take cho câu có CER $> 2\%$, chọn take tối ưu.
4. **Bước 5 — Kiểm định chất lượng toàn diện:**
   Chạy công cụ chuẩn:
   ```bash
   python3 .work/measure_quality_utmos.py --ep XX --lang en
   ```
   Lưu file số đo chi tiết vào `.work/quality_qc_utmos_epXX_en.json`.
5. **Bước 6 — Xuất Timeline & Phụ đề:**
   - Tạo file `.work/timeline_s_EN_tXX.json` (tính start/end từng câu, intro 22.4 s, outro 9.0 s).
   - Xuất phụ đề chuẩn `02_SAN_XUAT/Ho_So_Toi_Pham/TapXX_EN/xuat_ban/TapXX_EN.srt`.
6. **Bước 7 — Báo cáo & Tài liệu:**
   - Xuất bảng câu cần nghe kiểm tra: `02_SAN_XUAT/Ho_So_Toi_Pham/TapXX_EN/CanNghe_TapXX_EN_higgs.md`.
   - Cập nhật mục 7 trong kế hoạch sản xuất: `02_SAN_XUAT/Ho_So_Toi_Pham/TapXX_EN/KeHoach_Video_TapXX_EN.md`.

---

## 8. Bảng Đối chiếu & Xử lý Sự cố Thường gặp

| Triệu chứng | Nguyên nhân | Cách xử lý |
|---|---|---|
| `AssertionError: Torch not compiled with CUDA enabled` | UTMOSv2 gọi mặc định `device="cuda:0"` | Truyền rõ ràng tham số `device="cpu"` vào `model.predict()` |
| `FileNotFoundError: 'wget'` | Script download của UTMOSv2 gọi lệnh `wget` không có trên macOS | Sửa `utmosv2/utils/_download.py` dùng `urllib.request.urlretrieve` |
| Quá trình sinh chậm dần sau 30 câu | Encode giọng mẫu lặp đi lặp lại hoặc leak bộ nhớ đệm | Áp dụng luật **M1**: Pre-encode 1 lần duy nhất ở đầu script |
| Timeline tập dài $> 25\text{ phút}$ (kịch bản chỉ 21 phút) | Higgs sinh đuôi câm tĩnh dài 1–3s ở mỗi câu | Áp dụng hàm `trim_silence_tail` (ngưỡng $-45\text{ dBFS}$, cắt đuôi $> 0.8\text{ s}$) |
| Giọng Host nghe thé thé như giọng nữ | Bị dính thẻ `<|emotion:...|>` trong text | Xóa bỏ toàn bộ thẻ emotion khỏi kịch bản, chỉ để text thuần + pause |
| Hai vai nam nghe giống hệt nhau | Cả hai vai dùng giọng mẫu có F0 rơi vào vùng dồn $110–125\text{ Hz}$ | Chọn lại giọng mẫu: 1 giọng siêu trầm ($< 90\text{ Hz}$) và 1 giọng trung ($110–125\text{ Hz}$) |

---

## Cổng nhịp nghỉ giữa câu — áp dụng cho MỌI engine (07/11/2026)

Higgs trên Mac chỉ sinh **từng câu**; nhịp chậm rãi của cả tập do `_pause_after` trong file diễn xuất + `build_audio3.py` quyết định. Trước khi trộn chạy `py -3 .work/qc_pause_gate.py --pre`, sau khi trộn chạy `py -3 .work/qc_pause_gate.py` (đặt `AE_EP`, `AE_LANG`). ĐẠT: trung vị nghỉ ≥ 0,60 s · ≤ 25% khoảng nghỉ < 0,40 s. Chi tiết: tiêu chuẩn A4.3b · AGENTS A13.

---

## 9. Ngân sách thời gian sản xuất (đo thật 09/12/2026 — Tập 30, 3 ngôn ngữ)

**Số đo nền để lên kế hoạch — không phải để "đạt":**

| Chỉ số | Giá trị |
|---|---:|
| Tốc độ suy luận Higgs v3 (MLX, 4B) | **21,0 s/câu** (trung vị 20,5 s · p90 25,4 s) |
| Tốc độ thực tế | 0,39× thời gian thực (câu 8,3 s âm thanh / 21 s máy) |
| Tỷ trọng suy luận trong tổng thời gian | **86,9%** (QC chỉ 13,0%) |
| Công suất 1 tập 3 ngôn ngữ (240 câu × 3) | ~4,2 h sinh gốc + ~1,4 h QC = **~5,6 h** |

**Quy tắc lên kế hoạch:** mỗi câu sinh thừa tốn đúng 21 s ⇒ **tiết kiệm thời gian chỉ đến từ việc sinh ít câu hơn**, không từ việc làm QC kỹ hơn hay trộn nhanh hơn.

**Bài học cảnh báo — phép đo QC sai tiêu chuẩn đắt hơn nhiều lần so với thiếu phép đo:**
- Tập 30: cổng `qc_head_gate.py` cờ "đầu câu bị cắt" **177/240 câu (74%) với tiếng Việt** (EN 21% · JA 25%); trong đó **47% số câu bị cờ chỉ lệch 1–2 ký tự** trong chuẩn hoá ⇒ dấu hiệu Whisper Base đọc sai âm đầu, không phải âm thanh bị cắt (đối chiếu Tập 43: VI 117/240 — cùng cơ chế).
- Vì `run_audio_qc.py` gắn thẳng tiền tố `CỨNG` cho verdict CUT ⇒ mỗi câu bị cờ sai bắt buộc sinh lại (21 s). Hệ quả Tập 30: **867 lượt sinh lại (5,07 h) chỉ đổi được 143 câu (tỷ lệ trúng 17,8%)** — lớn hơn toàn bộ thời gian QC (1,40 h) gấp 3,6 lần.
- ⇒ **Mọi phép đo bằng Whisper Base trên tiếng Việt phải được coi là có sai số lớn khi dùng để quyết định tự động** (sàn CER ~11% ở Tập 30, ~10% ở Tập 43).
- ⇒ **Phải tách "cổng đo" khỏi "cổng quyết định"**: mọi cải tiến về độ nhạy của phép đo sẽ tự động biến thành tăng tốc độ sản xuất.

> **Đề xuất đang chờ người dùng duyệt (chưa áp dụng — sửa script dùng chung ⇒ bắt buộc kiểm hồi quy Tập 01 theo L9):**
> 1. Cổng đầu câu: chỉ tính **offset ≥ 4** là lỗi cứng; offset ≤ 3 ⇒ "nghi vấn" → đưa vào bảng nghe tay.
> 2. Dùng Whisper `small`/`medium` cho **riêng cổng đầu câu** (`--asr-model`, hiện mặc định `base`) — cổng này chỉ tốn 11 phút cho 3 ngôn ngữ nên nâng cấp rẻ hơn nhiều so với sinh lại.
> 3. Giới hạn **2 vòng multi-take** cho VI/EN (hiệu quả biên giảm: vòng 3 chỉ nhận 8–15% take).
> 4. Giữ cách chạy `nohup … & disown` — lệnh nền bị cắt ở mốc 4 giờ đã làm mất 21,9 phút suy luận ở Tập 30.
> 5. **KHÔNG** batch nhiều câu: `mlx_audio` chỉ có `generate()` một câu/lần gọi ⇒ cần vá thư viện, rủi ro cao.

Báo cáo đầy đủ kèm số đo từng pha: `90_LUU_TRU/BaoCao_TocDo_SanXuat_Tap30_20261209.md`.

---

## 10. Nhạc intro kênh `bgm_music_box.mp3` — lỗi đã phát hiện & ĐÃ SỬA 09/12/2026 (luật A17)

> **Đã áp dụng 09/12/2026 (sau khi người dùng duyệt):** vá `build_audio3.py` + thêm cổng `qc_intro_gate.py` + tự kiểm trong lúc trộn. Tập 30 đã dựng lại cả 3 ngôn ngữ.

**Quy tắc (A4.4 — `TIEU_CHUAN_DUNG_VIDEO.md`):** `bgm_music_box.mp3` trọn **22,41 s**, đặt ở **t = 0** trong master, **thấp hơn lời 4 dB**. Đây là intro nhận diện kênh — **mọi tập** đều phải có (V8).

**Lỗi:** `build_audio3.py` chèn nhạc intro ở dòng 185, nhưng dòng 258 **xoá mất**:
```python
silence_id = ED.EP.get("silence_cue")                                   # None cho tập không khai báo
m109 = next((m for m in markers if m.get("id") == silence_id), None)     # None == None ⇒ KHỚP MARKER "INTRO"
...
music[i:j] = floor[i:j]                                                 # ghi đè 0–22,41 s bằng sàn nền
```
Marker `INTRO` (`{"type":"INTRO","start":0.0,"end":22.41}`) **không có trường `"id"`** ⇒ khi `silence_id` là `None`, phép so khớp trả True ⇒ **toàn bộ nhạc intro bị xoá**.

**Phạm vi đã đo:** 12 tập không khai báo `silence_cue` (30, 31, 32, 35, 36, 39, 40, 41, 42, 43, 70, JH) — **cả 15 master T30/T36/T41/T42/T43 đều thiếu intro** (hệ số `bgm_music_box` = −92 dB khi phân rã âm thanh). 35 tập có `silence_cue` **không bị lỗi**.

**Bản vá ĐÃ ÁP DỤNG (đã kiểm hồi quy L9 — 35 tập có `silence_cue`: marker được chọn y hệt trước/sau):**
```python
silence_id = ED.EP.get("silence_cue")
m109 = (next((m for m in markers if m.get("id") and m.get("id") == silence_id), None)
        if silence_id else None)
```

**CỔNG BẮT BUỘC (luật A17 trong `AGENTS.md`) — `.work/qc_intro_gate.py`:**
`AE_EP=XX [AE_LANG=..] python3 .work/qc_intro_gate.py` (exit 1 = TRƯỢT ⇒ DỪNG, không bàn giao) — đo trực tiếp trên master: ① hệ số LSQ music_box trong 22,41 s đầu ≥ 0,05 · ② năng lượng do nhạc intro chiếm ≥ 25 % · ③ tương quan nửa sau intro ≥ 0,5 · ④ mức dựng lại ∈ [−35, −12] dBFS · ⑤ nhạc chạy tới ≥ 21,5 s. `build_audio3.py` **tự kiểm trong lúc trộn**: tương quan intro/intro_mb < 0,5 ⇒ DỪNG, không xuất bản.

**Quy tắc áp dụng từ nay:**
1. **Cổng đo nền đầu file KHÔNG đủ để kết luận "đã có intro".** Phải có cổng riêng kiểm tra **bắt buộc có**: đúng file `bgm_music_box.mp3`, đúng độ dài 22,41 s, đúng mốc 0 s, mức ≈ −4 dB so với giọng. Dải đo sàn nền −52…−38 dBFS chỉ áp dụng **từ 22,41 s trở đi**.
2. **Mốc đối chiếu phải được kiểm chứng đúng quy tắc trước khi dùng.** Mốc T43 (mất intro) từng được dùng để "xác nhận" Tập 30 đạt ⇒ phép đối chiếu khớp với **cùng một lỗi**.
3. **Cấu hình tùy chọn (`silence_cue`) không được so khớp bằng `None`.** Luôn kiểm tra `if <biến cấu hình>` trước, và luôn yêu cầu marker có `"id"` thật.
4. **Sau khi trộn phải có phép đo xác nhận các lớp âm thanh bắt buộc** (theo bảng A4.4) — không suy ra từ phép đo của tập khác.

Chi tiết đầy đủ: `90_LUU_TRU/BaoCao_Loi_Intro_MusicBox_Tap30_20261209.md`.

> **Log ổ cứng (27/12/2026):** lượt chạy Tập 55 lỗi "No space left on device" ở bản JA (trống 49 → 3,1 GB rồi tự hồi), nguyên nhân CHƯA chứng minh (nghi swap). `run_audio_all.py` nay tự bật `.work/giam_sat_o_cung.py`; sau lượt chạy (hoặc khi lỗi) đọc: `python3 .work/giam_sat_o_cung.py --tom-tat`.
