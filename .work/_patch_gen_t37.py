#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vá bản sao generate_higgs_prod_t43.py -> generate_higgs_prod_t37.py (Tập 37)."""
import pathlib, re
P = pathlib.Path(__file__).resolve().parent / "generate_higgs_prod_t37.py"
s = P.read_text(encoding="utf-8")
def rep(a, b, n=1):
    global s
    assert a in s, f"KHÔNG THẤY: {a[:80]!r}"
    s = s.replace(a, b, n)
# --- hằng số tập
rep('os.environ["AE_EP"] = "43"', 'os.environ["AE_EP"] = "37"')
s = s.replace("Tập 43", "Tập 37").replace("Tap43", "Tap37").replace("t43", "t37")
s = s.replace('env["AE_EP"] = "43"', 'env["AE_EP"] = "37"').replace("ep43", "ep37")
s = s.replace("_t43", "_t37")
# --- ROLE_REF_MAP: thay toàn bộ khối giữa comment giọng mẫu và def fname
new_refs = '''# Bộ giọng mẫu VoxCPM2 — TÁCH BIỆT hoàn toàn theo ngôn ngữ (§3.1)
# VI: đúng bộ lượt T37 trước (29/11) — H/D/C/N1/N2 như higgs_manifest cũ.
# EN/JA: clip dataset cũ (H_EN.wav...) đã mất khỏi đĩa (dọn kaggle_higgs) ⇒ dùng
# CÙNG giọng trong assets/voice_ref_voxcpm2_en|ja (refs.json cùng nguồn), N1/N2
# theo tiền lệ T36 (nam trẻ unified + W5_HIGH). Đã báo người dùng trong báo cáo lượt chạy.
if LANG == "vi":
    ROLE_REF_MAP = {
        "H": (ROOT / "assets/voice_ref_voxcpm2/H.wav", ROOT / "assets/voice_ref_voxcpm2/H.txt"),
        "D": (ROOT / "assets/voice_ref_voxcpm2_dc3/D_NEW_subbass-husky_t02.wav",
              ROOT / "assets/voice_ref_voxcpm2_dc3/D_NEW_subbass-husky_t02.txt"),
        "C": (ROOT / "assets/voice_ref_voxcpm2_dc2/C_NEW_alto-brisk_t03.wav",
              ROOT / "assets/voice_ref_voxcpm2_dc2/C_NEW_alto-brisk_t03.txt"),
        "N1": (ROOT / "assets/voice_ref_voxcpm2_g9/W5_HIGH.wav", ROOT / "assets/voice_ref_voxcpm2_g9/W5_HIGH.txt"),
        "N2": (ROOT / "assets/voice_ref_voxcpm2_extra/M_MID.wav", ROOT / "assets/voice_ref_voxcpm2_extra/M_MID.txt"),
    }
elif LANG == "en":
    _EN = ROOT / "assets/voice_ref_voxcpm2_en"
    ROLE_REF_MAP = {
        "H": (_EN / "H.wav", _EN / "H.txt"), "D": (_EN / "D.wav", _EN / "D.txt"),
        "C": (_EN / "C.wav", _EN / "C.txt"),
        "N1": (_EN / "W_MALE_YOUNG_unified_s456.wav", _EN / "W_MALE_YOUNG_unified_s456.txt"),
        "N2": (_EN / "W5_HIGH_EN.wav", _EN / "W5_HIGH_EN.txt"),
    }
else:
    _JA = ROOT / "assets/voice_ref_voxcpm2_ja"
    ROLE_REF_MAP = {
        "H": (_JA / "H.wav", _JA / "H.txt"), "D": (_JA / "D.wav", _JA / "D.txt"),
        "C": (_JA / "C.wav", _JA / "C.txt"),
        "N1": (_JA / "W_MALE_YOUNG_unified_s456.wav", _JA / "W_MALE_YOUNG_unified_s456.txt"),
        "N2": (_JA / "W5_HIGH_JA.wav", _JA / "W5_HIGH_JA.txt"),
    }
'''
s2 = re.sub(r"# Bộ giọng mẫu VoxCPM2.*?^def fname", new_refs + "\n\ndef fname", s, flags=re.S | re.M)
assert s2 != s and "W5_HIGH_EN" in s2
s = s2
# --- builder payload+manifest chèn trước phase_gen, và thay khối manifest trong phase_gen
builder = '''
def build_payload_and_manifest():
    """Payload + tts_manifest dựng THẲNG từ script_tap37{,_EN,_JA}.json hiện tại
    (payload cũ trong kaggle_higgs đã mất; JA manifest cũ lệch chuẩn). Text qua
    higgs_text() của export_higgs_payload (G1/G7/M4) + vi_numbers cho VI (G11)."""
    import export_higgs_payload as EXP
    script = json.loads((HERE / f"script_tap37{SUF}.json").read_text(encoding="utf-8"))
    n_map = {"1.05": "N2", "2.03": "N1", "3.05": "N2"}  # 14/12/2026: map theo kich ban Tap37 (Nguyen Duc Anh) — 1.05/3.05 = nguoi dan Buu Chu (N2), 2.03 = ban than (N1); ban goc dung map cu cua vu Shipman
    pa_path = HERE / f"acting_tap37{SUF}.json"
    pa = json.loads(pa_path.read_text(encoding="utf-8")).get("_pause_after", {}) if pa_path.exists() else {}
    items, man = [], []
    for e in script:
        if e.get("kind") != "LOI":
            continue
        role = n_map.get(e["id"], e.get("role", "H"))
        for sent in e.get("sentences", []):
            txt = sent["text"]
            if LANG == "vi":
                import tts_sentences as TS
                txt = TS.vi_numbers(txt)
            txt = EXP.higgs_text(txt)
            txt = re.sub(r"<\\|emotion:[^|]*\\|>", "", txt).strip()
            items.append({"id": sent["id"], "role": role, "ref_wav": "", "ref_txt": "",
                          "text_plain": txt, "text": txt, "emotion": "", "emotion_tag": "",
                          "speed": None, "speed_base": None, "file": fname(sent["id"]), "display": txt})
            man.append({"id": sent["id"], "role": role, "text": txt, "display": txt,
                        "file": fname(sent["id"]), "duration": 0,
                        "pause_after": pa.get(sent["id"], 0.55), "emotion": "neutral", "speed": 0.95})
    PAYLOAD_PATH.parent.mkdir(parents=True, exist_ok=True)
    PAYLOAD_PATH.write_text(json.dumps({"episode": "37", "lang": LANG,
        "model": "bosonai/higgs-audio-v3-tts-4b", "items": items}, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / f"tts_manifest{SUF}_t37.json").write_text(json.dumps(man, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Payload {len(items)} câu -> {PAYLOAD_PATH.name} · manifest {len(man)} câu", flush=True)
    return items


def phase_gen():'''
rep("\ndef phase_gen():", "\n" + builder, 1)
old_block = '''    # Manifest (dùng cho M3b + build_audio3) — viết ở đầu để mọi phase sau đều có
    import tts_sentences as TS
    mi = TS.plan_items()
    for m in mi:
        m["file"] = fname(m["id"])
    (HERE / f"tts_manifest{SUF}_t37.json").write_text(
        json.dumps(mi, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Manifest: tts_manifest{SUF}_t37.json ({len(mi)} câu)", flush=True)'''
rep(old_block, '''    build_payload_and_manifest()''')
assert 'import re\n' in s or s.startswith("import re") or "\nimport re" in s, "thiếu import re cho builder"
# --- finalize: bỏ plan_items, giữ manifest đã ghi ở phase gen
old_fin = '''    import tts_sentences as TS
    manifest_items = TS.plan_items()
    for m in manifest_items:
        m["file"] = fname(m["id"])
    manifest_p = HERE / f"tts_manifest{SUF}_t37.json"
    manifest_p.write_text(json.dumps(manifest_items, ensure_ascii=False, indent=1), encoding="utf-8")'''
rep(old_fin, '''    build_payload_and_manifest()  # ghi lại manifest đồng bộ payload (finalize chạy ở tiến trình riêng)''')
P.write_text(s, encoding="utf-8")
left = [ln for ln in s.splitlines() if "43" in ln and "1443" not in ln]
print("OK · dòng còn chứa '43':", len(left))
for ln in left[:10]: print("  ", ln.strip()[:110])
