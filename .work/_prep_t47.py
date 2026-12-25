#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chuẩn bị Tập 47: edition + acting + sfx + generate_higgs_prod (theo mẫu Tập 46)."""
import json, re, shutil, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

bak = WORK / "_cu" / "edition_truoc_t47_20261220.py"
bak.parent.mkdir(exist_ok=True)
if not bak.exists():
    shutil.copy2(WORK / "edition.py", bak); print("backup:", bak)
else:
    print("backup đã có:", bak)

ed_p = WORK / "edition.py"
ed = ed_p.read_text(encoding="utf-8")
if '"47": {' not in ed:
    block = '''    # Hồ Sơ Thùng Xi Măng Tân Trang (phần B) — Tân Bắc, Đài Loan 2018. Kịch bản VN:
    # 01_KICH_BAN/Ho_So_Toi_Pham/Tap47/kichban_tap47_19112026.md (240 câu) + Tap47_EN/_JA.
    "47": {
        "script": WORK / ("script_tap47_EN.json" if EN else "script_tap47.json"),
        "script_ja": WORK / "script_tap47_JA.json",
        "dir": "Tap47_EN" if EN else "Tap47",
        "dir_ja": "Tap47_JA",
        "plan": "Production_Plan_Tap47_EN.md" if EN else "KeHoach_Video_Tap47.md",
        "plan_ja": "Production_Plan_Tap47_JA.md",
        "master": "Tap47_EN_master" if EN else "Tap47_master",
        "master_ja": "Tap47_JA_master",
        "srt": "Tap47_EN.srt" if EN else "Tap47.srt",
        "srt_ja": "Tap47_JA.srt",
        "acting": WORK / ("acting_tap47_EN.json" if EN else "acting_tap47.json"),
        "acting_ja": WORK / "acting_tap47_JA.json",
        "sfx_sheet": WORK / "sfx_tap47.json",
        "title": "Hồ Sơ Thùng Xi Măng Tân Trang — Nấm Mồ Bê Tông Trong Phòng Ngủ & 15 Năm Thù Hận Dưới Mái Nhà",
        "case": "XinzhuangCementTomb",
        "cast": None,
        "act1_cue": "1.02",
        "click_cues": ("1.02", "4.02"),
        "act_titles": {
            1: "Hồi 1 · Không khí ngột ngạt đường Dân An & sự biến mất của nữ kế toán mẫn cán",
            2: "Hồi 2 · Điểm gãy tâm lý sau 15 năm & cơn cuồng nộ buổi sáng định mệnh",
            3: "Hồi 3 · Kế hoạch đổ bê tông kỳ dị & nỗi bàng quan khó hiểu của người chồng",
            4: "Hồi 4 · Khai quật nấm mồ bê tông & bản chất của sự sám hối trước vành móng ngựa",
            5: "Hồi 5 · Phán quyết tối cao Đài Loan & bài học về ranh giới không gian đô thị",
        },
        "bed": {1: "bgm_cello_sad.mp3", 2: "bgm_ambient_deep.mp3",
                3: "bgm_ambient_deep.mp3", 4: "bgm_cello_sad.mp3", 5: "bgm_piano_warm.mp3"},
        "n1": ("TRƯƠNG PHƯƠNG HINH (TÁI HIỆN)", "Lời tự sự tái hiện của Trương Phương Hinh", "TRƯƠNG PHƯƠNG HINH"),
        "n2": ("ĐỒNG NGHIỆP CỦA TÚ PHƯỢNG", "Đồng nghiệp thân thiết của Diệp Tú Phượng", "ĐỒNG NGHIỆP"),
        # N1 = hung thủ Trương Phương Hinh (4.05, 6 câu) · N2 = đồng nghiệp Tú Phượng (1.08/3.07/5.05, 20 câu)
        "n_element": {"1.08": "N2", "3.07": "N2", "5.05": "N2", "4.05": "N1"},
        "roles_en": {"H": ("HOST", "Your Narrator"), "D": ("INVESTIGATOR", "Xinzhuang Cement Tomb Case File"),
                     "C": ("PSYCHOLOGIST", "Behavioral & Forensic Psychology"),
                     "N1": ("ZHANG FANGXIN (RE-ENACTMENT)", "Re-enacted testimony of Zhang Fangxin"),
                     "N2": ("XIUFENG'S COLLEAGUE", "Close colleague of Ye Xiufeng")},
        "roles_ja": {"H": ("ホスト", "ナレーター"), "D": ("捜査官", "新荘セメント箱事件記録"),
                     "C": ("心理学者", "犯罪心理学"),
                     "N1": ("張芳馨（再現）", "張芳馨の再現証言"),
                     "N2": ("秀鳳の同僚", "葉秀鳳の親しい同僚")},
        "sub_tags_en": {"H": "HOST", "D": "INVESTIGATOR", "C": "PSYCHOLOGIST", "N1": "Z. FANGXIN", "N2": "COLLEAGUE"},
        "sub_tags_ja": {"H": "ホスト", "D": "捜査官", "C": "心理学者", "N1": "張芳馨", "N2": "同僚"},
        "summary": ("1.02#1", "5.06#1"),
        "thumb": (("THE CEMENT TOMB", "XINZHUANG 2018") if EN else ("ベトンの墓", "新荘 2018") if JA else ("NẤM MỒ BÊ TÔNG", "TÂN TRANG 2018")),
        "thumb_bg": "t47_a1_01_rainy_lane_xinzhuang_2018",
        "hashtags": "#TrueCrime #Xinzhuang #CementTomb #CriminalPsychology #TamLyToiPham #AmberEyes #HoSoVuAn",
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
    print("đã thêm EPISODES['47']")
else:
    print("EPISODES['47'] đã có sẵn")

NMAP = '{"1.08": "N2", "3.07": "N2", "5.05": "N2", "4.05": "N1"}'
# acting từ mẫu t46
src = (WORK / "make_acting_tap46.py").read_text(encoding="utf-8")
src = src.replace("tap46", "tap47").replace("Tap 46", "Tap 47").replace('"46"', '"47"').replace("Tap46", "Tap47")
src = src.replace('N_ELEMENT = {"1.07": "N1", "4.05": "N2"}', f'N_ELEMENT = {NMAP}')
src = src.replace('("4", "N2"): ("sad", -0.03),', '("4", "N1"): ("sad", -0.03),\n    ("1", "N2"): ("sad", -0.02),\n    ("3", "N2"): ("sad", -0.02),')
(WORK / "make_acting_tap47.py").write_text(src, encoding="utf-8", newline="")
print("đã tạo make_acting_tap47.py")

# generator từ mẫu t46
src = (WORK / "generate_higgs_prod_t46.py").read_text(encoding="utf-8")
src = src.replace("t46", "t47").replace("Tap46", "Tap47").replace("tap46", "tap47")
src = src.replace('"46"', '"47"').replace("ep46", "ep47").replace("Tập 46", "Tập 47")
src = src.replace('n_map = {"1.07": "N1", "4.05": "N2"}', f'n_map = {NMAP}')
src = src.replace('n_map = {"1.07": "N1", "4.05": "N2"}', f'n_map = {NMAP}')
assert "t47" in src and "1.08" in src, "generator replace failed"
(WORK / "generate_higgs_prod_t47.py").write_text(src, encoding="utf-8", newline="")
print("đã tạo generate_higgs_prod_t47.py")

# sfx_tap47.json
script = json.loads((WORK / "script_tap47.json").read_text(encoding="utf-8"))
act_first, act_last = {}, {}
for e in script:
    if e.get("kind") != "LOI": continue
    a = str(e["act"]); ids = [s["id"] for s in e["sentences"]]
    act_first.setdefault(a, ids[0]); act_last[a] = ids[-1]
amb_files = ["t2/amb_road_night.wav", "t2/amb_basement.wav", "t2/amb_interrogation.wav", "t2/amb_courtroom.wav", "t2/amb_office_night.wav"]
for f in amb_files: assert (ROOT / "assets" / "sfx" / f).exists(), f
amb = [[act_first[str(a)], act_last[str(a)], amb_files[a - 1], -31] for a in range(1, 6)]
def first_of(el):
    v = [s["id"] for e in script if e.get("id") == el for s in e.get("sentences", [])]
    assert v, el; return v[0]
cues_raw = [("1.04",0.0,"fx_phone_ring.wav",-26),("1.09",0.0,"fx_paper_folder.wav",-26),
            ("2.02",0.0,"fx_door_metal_slam.wav",-22),("3.02",0.0,"fx_tension_tick.wav",-24),
            ("3.06",0.0,"fx_paper_folder.wav",-26),("4.02",0.0,"fx_chair_scrape.wav",-24),
            ("4.07",0.0,"fx_gavel_triple.wav",-22),("5.04",0.0,"fx_heartbeat_slow.wav",-26)]
cues = []
for el, off, f, db in cues_raw:
    assert (ROOT/"assets"/"sfx"/f).exists() or (ROOT/"assets"/"sfx"/"t2"/f).exists(), f
    cues.append([first_of(el), "start", off, f, db])
sfx = {"_doc": "Bảng âm thanh stereo Tập 47 — Thùng Xi Măng Tân Trang (Tân Bắc 2018). Mẫu: sfx_tap46.json; khoảng hồi theo script_tap47.json (240 câu); mọi file đã kiểm tồn tại trong assets/sfx/.",
       "ambience": amb, "cues": cues}
(WORK / "sfx_tap47.json").write_text(json.dumps(sfx, ensure_ascii=False, indent=1), encoding="utf-8")
print("đã tạo sfx_tap47.json:", len(amb), "ambience,", len(cues), "cues")
print("OK")
