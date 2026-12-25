# -*- coding: utf-8 -*-
"""Tạo generate_higgs_prod_tJL.py từ mẫu Tập 44 (generate_higgs_prod_t44.py).
Mỗi thay thế đều assert đúng số lần xuất hiện — lệch mẫu là DỪNG, không đoán."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
src_p = Path(__file__).with_name("generate_higgs_prod_t44.py")
dst_p = Path(__file__).with_name("generate_higgs_prod_tJL.py")
s = src_p.read_text(encoding="utf-8")

def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, f"mẫu {old[:70]!r}: tìm thấy {c}, kỳ vọng {n}"
    s = s.replace(old, new)

rep('"""Production Audio Generator — Tập 44 (VI / EN / JA) dùng Higgs Audio v3 trên MLX.',
    '"""Production Audio Generator — Tập đặc biệt JL: Tin nóng Jacky Liang (VI / EN / JA), Higgs Audio v3 trên MLX.\n\nTạo 19/12/2026 từ mẫu generate_higgs_prod_t44.py (.work/_jl_make_gen.py). Khác mẫu Tập 44:\n  · AE_EP=JL, hậu tố _tJL; thư mục thành phẩm theo ED.OUT_DIR (BayTamLyVaHanhVi/TinNong_JieCaiLiang/...).\n  · Payload dựng trực tiếp từ tts_sentences.plan_items() trên script_tJL_elem*.json\n    (KHÔNG dùng file kaggle higgs_payload như Tập 44).')
rep('os.environ["AE_EP"] = "44"', 'os.environ["AE_EP"] = "JL"')
rep('TAG = {"vi": "t44", "en": "EN_t44", "ja": "JA_t44"}[LANG]',
    'TAG = {"vi": "tJL", "en": "EN_tJL", "ja": "JA_tJL"}[LANG]')
rep('PAYLOAD_PATH = HERE / "kaggle_higgs" / f"higgs_payload{SUF}_t44.json"',
    '# JL: không dùng higgs_payload (xem phase_gen) — items lấy từ plan_items().')
rep('AUDIO_OUT = HERE / f"audio_s_higgs{SUF}_t44"', 'AUDIO_OUT = HERE / f"audio_s_higgs{SUF}_tJL"')
rep('RAW_OUT = HERE / "kaggle_higgs" / f"out_higgs_prod{SUF}_t44"',
    'RAW_OUT = HERE / "kaggle_higgs" / f"out_higgs_prod{SUF}_tJL"')
rep('OUT_DIR = ROOT / "02_SAN_XUAT" / "Ho_So_Toi_Pham" / f"Tap44{SUF}" / "xuat_ban"',
    'OUT_DIR = ED.OUT_DIR  # 02_SAN_XUAT/BayTamLyVaHanhVi/TinNong_JieCaiLiang/<dir>/xuat_ban (tập đặc biệt JL)')
rep('CER_ROWS_P = HERE / f"higgs_cer_rows_{TAG}.json"', 'CER_ROWS_P = HERE / f"higgs_cer_rows_{TAG}.json"')  # giữ nguyên (TAG đã đổi)
rep('QC_REPORT_P = HERE / f"quality_qc_utmos_ep44_{LANG}.json"',
    'QC_REPORT_P = HERE / f"quality_qc_utmos_epJL_{LANG}.json"')
rep('SUMMARY_P = HERE / f"_qc_summary_t44_{LANG}.json"', 'SUMMARY_P = HERE / f"_qc_summary_tJL_{LANG}.json"')
rep("""# Bộ giọng mẫu VoxCPM2 — theo g9_role_map*.json của CHÍNH Tập 44 (bản cũ generate_higgs_prod_t44.py,
# sao lưu .work/_cu/t44_oldgen_20261217/). KHÔNG đổi giọng nếu chưa qua G8-G10+G12 và chưa có người dùng đồng ý (AGENTS L4/G13).""",
    """# Bộ giọng mẫu VoxCPM2 — theo g9_role_map*.json của kênh (cùng bộ đã chốt cho Tập 43/44).
# KHÔNG đổi giọng nếu chưa qua G8-G10+G12 và chưa có người dùng đồng ý (AGENTS L4/G13).""")
rep('f"tts_manifest{SUF}_t44.json"', 'f"tts_manifest{SUF}_tJL.json"', n=2)
rep("""    payload = json.loads(PAYLOAD_PATH.read_text(encoding="utf-8"))
    items = payload["items"]""",
    """    # JL: items từ plan_items() (script element + acting + vi_numbers cho VI) — cùng nguồn manifest ở trên.
    items = [{"id": m["id"], "role": m["role"], "text": m["text"]} for m in TS.plan_items()]""")
rep('audio_s_higgs{SUF}_t44_var*', 'audio_s_higgs{SUF}_tJL_var*')
# finalize: thêm mkdir OUT_DIR ngay đầu hàm
rep("""def phase_finalize():
    import statistics as st""",
    """def phase_finalize():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    import statistics as st""")
rep('env["AE_EP"] = "44"; env["AE_LANG"] = LANG; env["AE_AUDIO_DIR"] = "audio_s_higgs"',
    'env["AE_EP"] = "JL"; env["AE_LANG"] = LANG; env["AE_AUDIO_DIR"] = "audio_s_higgs"')
rep('master_mp3 = OUT_DIR / f"Tap44{SUF}_master.mp3"', 'master_mp3 = OUT_DIR / f"{ED.MASTER}.mp3"')
rep('master_wav = HERE / f"audio_master{SUF}_t44.wav"', 'master_wav = HERE / f"audio_master{SUF}_tJL.wav"')
rep('shutil.copy2(master_wav, OUT_DIR / f"Tap44{SUF}_master.wav")',
    'shutil.copy2(master_wav, OUT_DIR / f"{ED.MASTER}.wav")')
rep('''can = [f"# Câu cần nghe — Tập 44 ({LANG.upper()}) (Higgs Audio v3) — {time.strftime('%d/%m/%Y')}\\n",''',
    '''can = [f"# Câu cần nghe — Tập đặc biệt JL ({LANG.upper()}) (Higgs Audio v3) — {time.strftime('%d/%m/%Y')}\\n",''')
rep('''           f"Master: `02_SAN_XUAT/Ho_So_Toi_Pham/Tap44{SUF}/xuat_ban/Tap44{SUF}_master.mp3` · "''',
    '''           f"Master: `{ED.OUT_DIR.relative_to(ROOT)}/{ED.MASTER}.mp3` · "''')
rep('(OUT_DIR / f"CanNghe_Tap44{SUF}_higgs.md")', '(OUT_DIR / f"CanNghe_JL{SUF}_higgs.md")')
rep('"episode": "44"', '"episode": "JL"')

rep('print(f"Manifest: tts_manifest{SUF}_t44.json ({len(mi)} câu)", flush=True)',
    'print(f"Manifest: tts_manifest{SUF}_tJL.json ({len(mi)} câu)", flush=True)')
leftovers = [l for l in s.splitlines() if "t44" in l and "generate_higgs_prod_t44.py" not in l]
assert not leftovers, "còn sót t44:\n" + "\n".join(leftovers)
assert "Tap44" not in s, "còn sót Tap44"
dst_p.write_text(s, encoding="utf-8")
print(f"ĐÃ TẠO {dst_p.name} ({len(s.splitlines())} dòng) từ generate_higgs_prod_t44.py")
