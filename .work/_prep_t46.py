#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chuẩn bị Tập 46: edition + acting + sfx + generate_higgs_prod (theo mẫu Tập 45)."""
import json, re, shutil, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

# 1) Backup edition.py (L5)
bak = WORK / "_cu" / "edition_truoc_t46_20261220.py"
bak.parent.mkdir(exist_ok=True)
if not bak.exists():
    shutil.copy2(WORK / "edition.py", bak)
    print("backup:", bak)
else:
    print("backup đã có:", bak)

# 2) Thêm EPISODES['46'] trước khối "70"
ed_p = WORK / "edition.py"
ed = ed_p.read_text(encoding="utf-8")
if '"46": {' not in ed:
    block = '''    # Hồ Sơ Marc Dutroux (phần B) — Marcinelle, Bỉ 1996. Kịch bản VN:
    # 01_KICH_BAN/Ho_So_Toi_Pham/Tap46/kichban_tap46_19112026.md (242 câu) + Tap46_EN/_JA.
    "46": {
        "script": WORK / ("script_tap46_EN.json" if EN else "script_tap46.json"),
        "script_ja": WORK / "script_tap46_JA.json",
        "dir": "Tap46_EN" if EN else "Tap46",
        "dir_ja": "Tap46_JA",
        "plan": "Production_Plan_Tap46_EN.md" if EN else "KeHoach_Video_Tap46.md",
        "plan_ja": "Production_Plan_Tap46_JA.md",
        "master": "Tap46_EN_master" if EN else "Tap46_master",
        "master_ja": "Tap46_JA_master",
        "srt": "Tap46_EN.srt" if EN else "Tap46.srt",
        "srt_ja": "Tap46_JA.srt",
        "acting": WORK / ("acting_tap46_EN.json" if EN else "acting_tap46.json"),
        "acting_ja": WORK / "acting_tap46_JA.json",
        "sfx_sheet": WORK / "sfx_tap46.json",
        "title": "Hồ Sơ Marc Dutroux — Ngôi Nhà Nỗi Sợ Marcinelle & Sự Phản Kháng Của Lương Tri Xã Hội",
        "case": "MarcDutroux",
        "cast": None,
        "act1_cue": "1.02",
        "click_cues": ("1.02", "4.02"),
        "act_titles": {
            1: "Hồi 1 · Khởi nguồn cơn ác mộng & tiếng chuông báo động",
            2: "Hồi 2 · Vỏ bọc ngụy trang & dấu vết hành vi ngầm",
            3: "Hồi 3 · Cuộc đấu trí trong phòng thẩm vấn & bản ngã vỡ vụn",
            4: "Hồi 4 · Khoa học hình sự lật mở bí ẩn & ánh sáng công lý",
            5: "Hồi 5 · Bản án cuối cùng & bài học cảnh báo đỏ sinh tồn",
        },
        "bed": {1: "bgm_cello_sad.mp3", 2: "bgm_ambient_deep.mp3",
                3: "bgm_cello_sad.mp3", 4: "bgm_piano_minimal.mp3", 5: "bgm_piano_warm.mp3"},
        "n1": ("NGƯỜI DÂN MARCINELLE", "Nhân chứng thị trấn Marcinelle", "NGƯỜI DÂN"),
        "n2": ("MICHELLE MARTIN (TÁI HIỆN)", "Lời tự sự tái hiện của Michelle Martin", "MICHELLE MARTIN"),
        # N1 = người dân Marcinelle (1.07) · N2 = lời tự sự tái hiện của Michelle Martin (4.05)
        "n_element": {"1.07": "N1", "4.05": "N2"},
        "roles_en": {"H": ("HOST", "Your Narrator"), "D": ("INVESTIGATOR", "Marc Dutroux Case File"),
                     "C": ("PSYCHOLOGIST", "Behavioral & Forensic Psychology"),
                     "N1": ("MARCINELLE RESIDENT", "Eyewitness Neighbor"),
                     "N2": ("MICHELLE MARTIN (RE-ENACTMENT)", "Re-enacted testimony of Michelle Martin")},
        "roles_ja": {"H": ("ホスト", "ナレーター"), "D": ("捜査官", "事件記録 マルク・デュトロウ"),
                     "C": ("心理学者", "犯罪心理学"),
                     "N1": ("マルシネル住民", "目撃した隣人"),
                     "N2": ("ミシェル・マルタン（再現）", "ミシェル・マルタンの再現証言")},
        "sub_tags_en": {"H": "HOST", "D": "INVESTIGATOR", "C": "PSYCHOLOGIST", "N1": "RESIDENT", "N2": "M. MARTIN"},
        "sub_tags_ja": {"H": "ホスト", "D": "捜査官", "C": "心理学者", "N1": "住民", "N2": "マルタン"},
        "summary": ("1.02#1", "5.05#1"),
        "thumb": (("THE HOUSE OF FEAR", "MARC DUTROUX 1996") if EN else ("恐怖の家", "マルク・デュトロウ 1996") if JA else ("NGÔI NHÀ NỖI SỢ", "MARC DUTROUX 1996")),
        "thumb_bg": "t46_a1_04_marcinelle_red_brick_house",
        "hashtags": "#TrueCrime #MarcDutroux #Marcinelle #CriminalPsychology #TamLyToiPham #AmberEyes #HoSoVuAn",
        "mux_af": ("alimiter=limit=0.63:attack=5:release=50:level=disabled:latency=1" if (EN or JA) else
                   "alimiter=limit=0.7943:attack=5:release=50:level=disabled:latency=1"),
        "bg2": {}, "combo": {}, "flag_hold_shots": (), "inset": {}, "need": [],
        "route_pins": {}, "sfx_cues": [], "text_scrim": [],
    },
'''
    anchor = '    # Tin nóng Jensen Huang'
    assert anchor in ed
    ed = ed.replace(anchor, block + anchor, 1)
    ed_p.write_text(ed, encoding="utf-8", newline="")
    print("đã thêm EPISODES['46']")
else:
    print("EPISODES['46'] đã có sẵn")

# 3) make_acting_tap46.py từ mẫu t45: đổi số + N map + bỏ SPECIAL riêng của t45
src = (WORK / "make_acting_tap45.py").read_text(encoding="utf-8")
src = src.replace("tap45", "tap46").replace("Tap 45", "Tap 46").replace('"45"', '"46"')
src = src.replace('N_ELEMENT = {"1.06": "N1", "5.03": "N2"}', 'N_ELEMENT = {"1.07": "N1", "4.05": "N2"}')
src = re.sub(r"SPECIAL_EMOTIONS = \{.*?\n\}", "SPECIAL_EMOTIONS = {}", src, flags=re.S)
(WORK / "make_acting_tap46.py").write_text(src, encoding="utf-8", newline="")
print("đã tạo make_acting_tap46.py")

# 4) generate_higgs_prod_t46.py từ mẫu t45
src = (WORK / "generate_higgs_prod_t45.py").read_text(encoding="utf-8")
src = src.replace("t45", "t46").replace("Tap45", "Tap46").replace("tap45", "tap46")
src = src.replace('"45"', '"46"').replace("ep45", "ep46").replace("Tập 45", "Tập 46")
src = src.replace('n_map = {"1.06": "N1", "5.03": "N2"}', 'n_map = {"1.07": "N1", "4.05": "N2"}')
(WORK / "generate_higgs_prod_t46.py").write_text(src, encoding="utf-8", newline="")
print("đã tạo generate_higgs_prod_t46.py")

# 5) sfx_tap46.json — mẫu sfx_tap45 nhưng mốc theo câu thật của Tập 46
script = json.loads((WORK / "script_tap46.json").read_text(encoding="utf-8"))
sent_ids = [s["id"] for e in script if e.get("kind") == "LOI" for s in e.get("sentences", [])]
act_first, act_last = {}, {}
for e in script:
    if e.get("kind") != "LOI":
        continue
    a = str(e["act"])
    ids = [s["id"] for s in e["sentences"]]
    act_first.setdefault(a, ids[0]); act_last[a] = ids[-1]
print("act ranges:", {a: (act_first[a], act_last[a]) for a in sorted(act_first)})
amb_files = ["t2/amb_road_night.wav", "t2/amb_basement.wav", "t2/amb_interrogation.wav",
             "t2/amb_courtroom.wav", "t2/amb_office_night.wav"]
for f in amb_files:
    assert (ROOT / "assets" / "sfx" / f).exists(), f
amb = [[act_first[str(a)], act_last[str(a)], amb_files[a - 1], -31] for a in range(1, 6)]
def first_of(el):
    v = [s["id"] for e in script if e.get("id") == el for s in e.get("sentences", [])]
    assert v, el
    return v[0]
cues_raw = [
    ("1.04", 0.0, "fx_police_radio.wav", -24),
    ("1.09", 0.0, "fx_phone_ring.wav", -26),
    ("2.02", 0.0, "fx_door_metal_slam.wav", -22),
    ("3.02", 0.0, "fx_tension_tick.wav", -24),
    ("3.06", 0.0, "fx_paper_folder.wav", -26),
    ("4.02", 0.0, "fx_chair_scrape.wav", -24),
    ("4.07", 0.0, "fx_gavel_triple.wav", -22),
    ("5.04", 0.0, "fx_heartbeat_slow.wav", -26),
]
cues = []
for el, off, f, db in cues_raw:
    assert (ROOT / "assets" / "sfx" / f).exists() or (ROOT / "assets" / "sfx" / "t2" / f).exists(), f
    cues.append([first_of(el), "start", off, f, db])
sfx = {
    "_doc": "Bảng âm thanh stereo Tập 46 — Marc Dutroux (Marcinelle, Bỉ 1996). Mẫu: sfx_tap45.json; khoảng hồi theo script_tap46.json (242 câu); mọi file đã kiểm tồn tại trong assets/sfx/.",
    "ambience": amb,
    "cues": cues,
}
(WORK / "sfx_tap46.json").write_text(json.dumps(sfx, ensure_ascii=False, indent=1), encoding="utf-8")
print("đã tạo sfx_tap46.json:", len(amb), "ambience,", len(cues), "cues")
print("OK")
