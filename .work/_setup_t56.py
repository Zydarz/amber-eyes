# -*- coding: utf-8 -*-
"""Chuẩn bị audio Tập 56 (mục 7.1 QUY_TAC_HIGGS_MAC). Chạy lại được."""
import json, re, shutil, subprocess, sys
from pathlib import Path
W = Path(__file__).resolve().parent; R = W.parent
for suf in ["", "_EN", "_JA"]:
    md = next(f for f in sorted((R / f"01_KICH_BAN/Ho_So_Toi_Pham/Tap56{suf}").glob("kichban_tap56*.md")) if "_cu" not in f.name)
    subprocess.run([sys.executable, str(W/"parse_kichban.py"), str(md), str(W/f"script_tap56{suf}.json")], check=True, stdout=subprocess.DEVNULL)
    sc = json.loads((W/f"script_tap56{suf}.json").read_text(encoding="utf-8"))
    base = 0.3 if suf == "_JA" else 0.4
    pa = {}
    for e in sc:
        ss = e.get("sentences") or []
        for i, s in enumerate(ss):
            pa[s["id"]] = 0.8 if i == len(ss)-1 else base
    (W/f"acting_tap56{suf}.json").write_text(json.dumps({"_meta": {"episode": "56", "total_sentences": len(pa)}, "_pause_after": pa}, ensure_ascii=False, indent=1), encoding="utf-8")
    m = json.loads((W/f"g9_role_map{suf}_t55.json").read_text(encoding="utf-8"))
    m["_comment"] = "Gán vai Tập 56: giữ bộ giọng Tập 55 (H/D/C; hai lời nhân chứng W5_HIGH)."
    (W/f"g9_role_map{suf}_t56.json").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    print(suf or "_VI", md.name, len(pa), "câu")
(W/"sfx_tap56.json").write_text(json.dumps({"_doc": "Âm thanh Tập 56 theo thẻ [SFX]. Không dùng amb_basement, keyboard_night (A11 #215).", "ambience": [], "cues": [
    ["1.04#1","start",0.0,"lock_door.wav",-29], ["1.06#1","start",0.0,"police_siren_distant.wav",-29], ["1.09#1","start",0.0,"paper_rustle.wav",-27],
    ["2.04#1","start",0.0,"footsteps.wav",-29], ["3.04#1","start",0.0,"lock_door.wav",-28], ["4.04#1","start",0.0,"police_siren_distant.wav",-29],
    ["5.05#8","end",0.0,"chime_warm.wav",-26]]}, ensure_ascii=False, indent=1), encoding="utf-8")
# edition.py
p = W/"edition.py"; s = open(p, encoding="utf-8", newline="").read()
if '\n    "56": {' not in s:
    (W/"_cu").mkdir(exist_ok=True); shutil.copy2(p, W/"_cu/edition_truoc_t56.py")
    a = s.index('\n    "55": {'); b = s.index('\n    "70": {', a)
    blk = s[a:b].replace("Tap55", "Tap56").replace("tap55", "tap56").replace('"55": {', '"56": {').replace("t55_a1_01", "t56_a1_01")
    def sub(pat, new):
        global blk
        blk, n = re.subn(pat, lambda _: new, blk, count=1, flags=re.S); assert n == 1, pat
    sub(r'"title": "[^"]*"', '"title": "Bộ Ba Garanhuns — Cuồng giáo trong một mái nhà"')
    sub(r'"case": "Kurten"', '"case": "Garanhuns"')
    sub(r'"click_cues": \([^)]*\)', '"click_cues": ("1.02", "4.02")')
    sub(r'"act_titles": \{.*?\n        \},', '"act_titles": {\n            1: "Hồi 1 · Tiếng chuông báo động",\n            2: "Hồi 2 · Vỏ bọc ngụy trang",\n            3: "Hồi 3 · Đấu trí trong phòng thẩm vấn",\n            4: "Hồi 4 · Công lý bẻ gãy dối trá",\n            5: "Hồi 5 · Bản án và cảnh báo đỏ",\n        },')
    sub(r'# bed theo thẻ.*?"bed": \{.*?\},', '# bed theo thẻ [BGM] đầu mỗi hồi (A10), chỉ dùng bản "_sach" (A11 #215).\n        "bed": {1: "bgm_sub_drone_sach.mp3", 2: "bgm_piano_minimal_v2_sach.mp3", 3: "bgm_sub_drone_sach.mp3",\n                4: "bgm_cello_sad_v2_sach.mp3", 5: "bgm_piano_warm_sach.mp3"},')
    sub(r'# Cả hai lời nhân chứng.*?\n        "n1"', '# Hai lời nhân chứng dùng cùng clip W5_HIGH (G9).\n        "n1"')
    sub(r'"n1": \([^)]*\)', '"n1": ("NGƯỜI BÌNH THƯỜNG", "Nhân chứng · lời minh họa", "NGƯỜI BÌNH THƯỜNG")')
    sub(r'"n2": \([^)]*\)', '"n2": ("NGƯỜI BÌNH THƯỜNG 2", "Isabel Cristina · lời minh họa", "NGƯỜI BÌNH THƯỜNG")')
    sub(r'"n_element": \{[^}]*\}', '"n_element": {"1.07": "N1", "4.06": "N2"}')
    blk = blk.replace("Peter Kürten Case File", "Garanhuns Case File").replace("キュルテン事件記録", "ガラニュンス事件記録")
    sub(r'"summary": \([^)]*\)', '"summary": ("1.02#2", "5.05#1")')
    sub(r'"thumb": .*?\n        "thumb_bg"', '"thumb": (("GARANHUNS", "BRAZIL 2012") if EN else ("ガラニュンス", "2012年") if JA else ("BỘ BA GARANHUNS", "BRAZIL 2012")),\n        "thumb_bg"')
    sub(r'"hashtags": "[^"]*"', '"hashtags": "#TrueCrime #Garanhuns #Brazil #CriminalPsychology #TamLyToiPham #AmberEyes #HoSoVuAn"')
    open(p, "w", encoding="utf-8", newline="").write(s[:b] + blk + s[b:])
g = (W/"generate_higgs_prod_t55.py").read_text(encoding="utf-8")
for x, y in [('n_map = {"3.05": "N1", "4.05": "N2"}', 'n_map = {"1.07": "N1", "4.06": "N2"}'), ("t55","t56"), ("Tap55","Tap56"), ("tap55","tap56"), ("Tập 55","Tập 56"), ('"55"','"56"'), ("ep55","ep56")]:
    assert x in g, x; g = g.replace(x, y)
(W/"generate_higgs_prod_t56.py").write_text(g, encoding="utf-8")
