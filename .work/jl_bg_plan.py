# -*- coding: utf-8 -*-
"""Tin nóng Jacky Liang (AE_EP=JL): gán nền cho shot + sinh prompt 4 tầng (H21) + kiểm H22/H25.
Dùng: py -3 .work/jl_bg_plan.py  -> ghi .work/bg_jobs_jl.json + Bang_Shot_Anh_JieCaiLiang.md
Theo mẫu jh_bg_plan.py. Cần .work/jl_shots.py.
Ràng buộc nội dung (người dùng chốt 18/12/2026): KHÔNG vẽ nạn nhân kể cả dạng bóng (H1),
KHÔNG vẽ ba nghi phạm vị thành niên, KHÔNG cảnh bạo lực (H4) — chỉ không gian trống, đồ vật, ẩn dụ,
đám đông nhìn xa dạng bóng. Không chữ (H26).
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import jl_shots as S

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "01_KICH_BAN/BayTamLyVaHanhVi/TinNong_JieCaiLiang"

STYLE = ("A masterpiece graphic novel noir illustration, dark investigative dossier aesthetic, "
         "bold black ink linework, high contrast psychological chiaroscuro lighting, deep pitch-black shadows, ")
MOOD = (", cold steel-blue and sodium-amber palette, quiet grief and tension, urban night noir atmosphere, "
        "faded retro colors, fine 35mm film grain, David Fincher meets vintage crime comic style, ")
NEG = ("Every person is a featureless silhouette with the face completely hidden in shadow, "
       "no recognizable real person, no violence, no injury, no blood, no weapons, no children, "
       "all screens, papers, walls and surfaces completely blank and unmarked with no writing at all. "
       "Strictly no vibrant colors, no cheerful sunlight, no 3D render, no CGI, no photorealism, "
       "strictly no text, no letters, no words, no numbers, no signs, no route symbols, no labels, "
       "no logos, no flags, no watermark, full-bleed {ar}.")
SAFE = (", every person a featureless silhouette with the face hidden in shadow, no recognizable real person, "
        "no violence, no children, all screens, papers, walls and surfaces completely blank and unmarked with no writing at all")


def scene_only(scene):
    if scene.startswith("[EMPTY] "):
        scene = scene[len("[EMPTY] "):]
        return (scene[0].upper() + scene[1:] + ", an empty scene with absolutely no people, no human figures, "
                "no silhouettes, all surfaces completely blank and unmarked with no writing at all.")
    return scene[0].upper() + scene[1:] + SAFE + "."


EMPTY_TAG = "[EMPTY] "


def prompt(scene, ar):
    # [EMPTY] = cảnh không người: bỏ câu "every person is a silhouette" (câu đó tự gọi bóng người ra)
    if scene.startswith(EMPTY_TAG):
        neg = NEG.replace("Every person is a featureless silhouette with the face completely hidden in shadow, ",
                          "An empty scene with no people, no human figures, no silhouettes, no bodies, ")
        return STYLE + scene[len(EMPTY_TAG):] + MOOD + neg.format(ar=ar)
    return STYLE + scene + MOOD + NEG.format(ar=ar)


# (tên, [shot...], mô tả VN, cảnh EN) — shot theo jl_shots.py
LONG = [
 ("a1_01_subway_tunnel_lights", [1, 2], "Đường hầm tàu điện ngầm về đêm, đèn tín hiệu xa dần", "a long dark subway tunnel at night, rails gleaming, a row of small signal lamps fading into the distance"),
 ("a1_02_restaurant_kitchen_empty", [3], "Bếp nhà hàng Quảng Đông sau giờ làm, chảo và hơi nước, không người", "extreme close view of a blackened steel wok resting on a cold gas burner, a ladle laid across it, a last thin wisp of steam, dark tiled background out of focus"),
 ("a1_03_empty_train_car_night", [4, 5], "Toa tàu điện ngầm trống về đêm, ghế nhựa, đèn huỳnh quang", "the interior of an empty subway car at night, rows of plastic seats under harsh flickering fluorescent light, dark windows reflecting the lights"),
 ("a1_04_bridge_lanterns_two_shores", [6], "Cây cầu treo về đêm nối hai bờ, đèn lồng đỏ trôi trên mặt nước", "a great suspension bridge at night spanning dark water, a few red paper lanterns floating on the water below, distant city lights on both shores"),
 ("a1_05_bus_commenter_phone", [7], "Người phụ nữ trên xe buýt đêm đọc điện thoại", "a woman silhouette sitting on a night bus, face lit from below by a blank glowing phone screen, blurred street lights through the window"),
 ("a1_06_apron_on_hook", [8, 9], "Tạp dề đầu bếp treo trên móc ở cửa sau nhà bếp", "a worn white chef's apron hanging alone on a metal hook on a plain bare door at night, rain streaks on a small dark window beside it, nothing else on the walls"),
 ("a1_07_platform_night_empty", [10], "Sân ga tàu điện ngầm vắng về đêm", "[EMPTY] macro still life of two steel railway rails and gravel at night, wet metal glinting under cold blue light, deep black shadows, empty landscape, nature morte composition"),
 ("a1_08_hospital_corridor_night", [11], "Hành lang bệnh viện về đêm, một cửa phòng hắt sáng", "a quiet hospital corridor at night, one closed door with soft light leaking underneath, an empty chair beside it"),
 ("a1_09_unused_ticket_suitcase", [12, 13], "Tấm vé máy bay trắng cạnh chiếc vali nhỏ chưa mở", "a small closed suitcase on a neatly made bed in a modest dark rented room, a plain unfolded blank white envelope resting on top, a window with soft distant city lights"),
 ("a1_10_psychologist_study", [14, 15, 16], "Phòng làm việc chuyên gia tâm lý: ghế bành, sổ ghi chép trống", "a psychologist's study at night, an empty leather armchair beside a small table with a closed dark leather notebook and a pen, heavy curtains, warm lamp glow, no books open"),
 ("a2_01_train_car_wide_fluorescent", [17], "Toa tàu nhìn dọc, cửa đóng, đèn chập chờn", "a long view down the aisle of a subway car at night, doors closed, one fluorescent tube flickering, the far end in deep shadow"),
 ("a2_02_doors_open_to_platform", [18], "Cửa tàu mở ra sân ga, ánh sáng tràn vào toa", "subway doors sliding open onto a dim platform, cold light spilling into the car, the platform beyond empty"),
 ("a2_03_empty_courtroom_bench", [19], "Ghế thẩm phán trống dưới luồng đèn", "close view of a tall empty high-backed leather judge's chair behind a dark wooden bench, a single cone of pale light from above, pure black background"),
 ("a2_04_cap_on_seat", [20, 21], "Chiếc mũ len nằm trên ghế tàu trống", "close view of a plain dark knitted wool beanie lying alone on an empty orange plastic subway seat, harsh overhead light, the windows behind are dark black glass"),
 ("a2_05_young_man_couch_phone", [22], "Thanh niên ngồi sofa đọc điện thoại trong phòng tối", "a young man silhouette sitting on a couch in a dark living room, reading a phone with a blank glowing screen"),
 ("a2_06_shadows_on_wall_small_front", [23, 24], "Hàng cột gỗ cao hắt bóng dài, một cột thấp đứng phía trước (ẩn dụ, không người)", "a row of tall bare wooden posts casting long shadows across an empty tiled floor, one short post standing slightly in front of the others, no people at all"),
 ("a2_07_audience_bleachers_dark", [25], "Khán đài tối với những bóng người đang nhìn xuống", "dark bleachers filled with faceless silhouettes all looking down toward a single lit empty spot on the ground"),
 ("a2_08_closing_doors_gap", [26], "Cửa tàu đang khép, khe sáng hẹp dần", "subway doors closing, a narrowing vertical gap of cold light between them, darkness on both sides"),
 ("a2_09_corridor_light_exit", [27, 28], "Lối đi hẹp, cuối đường là một khung cửa sáng", "a narrow tiled passageway in a subway station, at the far end a bright open doorway, the walls bare and plain"),
 ("a2_10_platform_floor_puddle", [29], "Nền bê tông sân ga ướt phản chiếu đèn", "a close view of a wet concrete platform floor reflecting the amber station lights, a puddle trembling, nothing else"),
 ("a2_11_brain_sketch_noir", [30, 31], "Bản phác thảo não người kiểu sổ tay cổ, vùng trán sáng mờ", "an old anatomical ink sketch of a human brain on aged blank paper, the frontal lobe area softly glowing, no annotations"),
 ("a2_12_bench_wilted_flower", [32], "Băng ghế sân ga trống với một bông hoa héo", "an empty platform bench at night with a single wilted white flower lying on it"),
 ("a3_01_courtroom_clock", [33], "Đồng hồ cát cạn dần trên bàn phòng xử", "an hourglass with sand running out on a dark wooden table in an empty courtroom, a single beam of pale light on it"),
 ("a3_02_prosecutor_desk_folders", [34, 35], "Bàn công tố chất đầy tập hồ sơ trống", "a prosecutor's desk stacked with plain blank folders and a desk lamp, an empty chair, venetian blind shadows"),
 ("a3_03_two_projectors", [36, 37], "Hai máy chiếu phim cũ chiếu hai luồng sáng chéo nhau", "two old film projectors in a dark room casting two crossing beams of light onto a plain blank screen"),
 ("a3_04_dominoes_finger", [38, 39], "Hàng quân domino, một ngón tay chọn điểm bắt đầu", "a long line of plain black dominoes on a dark table, a single finger hovering over the middle of the line deciding where to start"),
 ("a3_05_red_string_board", [40], "Bảng ghim với sợi chỉ đỏ nối các tấm thẻ trống", "a corkboard with blank index cards connected by red string, one pin pulled out, lamp light from the side"),
 ("a3_06_older_woman_kitchen_phone", [41], "Bóng người phụ nữ quay lưng bên cửa sổ bếp, cầm điện thoại", "a woman seen entirely from behind as a pitch-black silhouette standing at a dark kitchen window at night, holding a phone at her side, her head and face fully turned away"),
 ("a3_07_umbrella_small_shadow", [42, 43], "Chiếc ô đen nằm mở trên nền đá ướt dưới mưa", "top-down view of a black open umbrella lying on dark wet cobblestones in heavy rain, ripples in puddles around it, only stones and rain fill the frame"),
 ("a3_08_interrogation_mirror", [44, 45], "Phòng thẩm vấn trống với tấm gương một chiều", "an empty interrogation room with a bare table and two chairs, a large dark one-way mirror reflecting a single bulb"),
 ("a3_09_vigil_crowd_back", [46, 47], "Đám đông thắp nến nhìn từ phía sau", "a crowd seen from behind holding candles at night, blank plain cardboard placards raised, soft warm glow on their shoulders"),
 ("a3_10_scale_feather_papers", [48, 49], "Cân hai đĩa: một chiếc lông vũ và chồng giấy trống", "an antique brass balance scale, one pan holding a single feather, the other a stack of blank papers, rim light"),
 ("a3_11_chinatown_street_shuttered", [50, 51], "Hàng đèn lồng đỏ đung đưa dưới mưa đêm", "close view of a row of round red paper lanterns swaying on a wire against a dark misty night sky, rain falling, nothing else in the frame"),
 ("a4_01_three_diverging_tracks", [52], "Ba đường ray tách ra trong đêm", "three railway tracks diverging at a junction at night, each disappearing into a different darkness"),
 ("a4_02_courthouse_columns_night", [53, 54], "Toà án đá với hàng cột lớn về đêm", "a monumental stone building with tall plain columns at night seen from the foot of wide empty steps, a single lit window, completely plain stone facade"),
 ("a4_03_family_court_waiting", [55, 56], "Phòng chờ Toà gia đình: hàng ghế nhỏ, hành lang dài", "a long institutional waiting corridor with rows of plain plastic chairs, fluorescent lights, a closed door at the end, nobody seated"),
 ("a4_04_locked_and_open_doors", [57], "Một cánh cửa thép khoá và một cánh cửa gỗ hé", "two plain doors side by side in a bare grey hallway, one heavy grey steel door closed with a big padlock, one plain wooden door slightly ajar with warm light spilling out, bare walls"),
 ("a4_05_suburban_porch_light", [58, 59], "Ngôi nhà ngoại ô yên tĩnh về đêm, đèn hiên sáng", "a quiet suburban house at night under bare trees, a single porch light on, the windows dark"),
 ("a4_06_two_phones_glow", [60, 61], "Hai bàn tay cầm hai điện thoại sáng trong bóng tối", "two hands holding two phones with blank glowing screens toward each other in darkness, as if arguing"),
 ("a4_07_law_books_gavel", [62, 63], "Sách luật cũ xếp chồng và chiếc búa toà", "a stack of old thick leather law books with plain blank spines and a wooden gavel on a desk, lamp light"),
 ("a4_08_prison_wall_moon", [64, 65], "Bức tường nhà tù cao với dây thép gai dưới trăng", "a tall plain concrete prison wall topped with razor wire under a pale moon, a lone floodlight"),
 ("a4_09_calendar_torn_page", [66, 67], "Chiếc lá khô rơi qua ô cửa tối (ẩn dụ vài ngày trên lịch)", "a single dry autumn leaf falling past a tall dark window at night, a few other leaves on the sill, a dim empty room"),
 ("a4_10_case_files_rubber_band", [68, 69], "Chồng hồ sơ dày buộc dây thun", "thick stacks of blank case files bound with rubber bands on a metal shelf, dust in a shaft of light"),
 ("a4_11_broken_lamp_playground", [70, 71], "Cột đèn hỏng chập chờn trong sương trên khung xích đu trống", "a single broken street lamp flickering in thick fog at night above an empty metal swing frame with no swings, bare trees, no people at all"),
 ("a4_12_window_late_empty_table", [72, 73], "Cửa sổ căn hộ sáng đèn, bàn ăn trống", "a lit apartment window seen from the street at night, inside an empty dinner table with plates, nobody home"),
 ("a5_01_platform_memorial_flowers", [74], "Hoa và nến tưởng niệm bên cột sân ga", "flowers and small candles laid at the base of a subway platform pillar at night, soft candle glow on the concrete"),
 ("a5_02_crowd_on_bridge_far", [75], "Đoàn người tuần hành trên cầu nhìn từ xa lúc chạng vạng", "a long procession of tiny silhouettes crossing a great suspension bridge at dusk, seen from far away, blank placards"),
 ("a5_03_guard_on_platform", [76], "Bóng lính vệ binh đứng gác trên sân ga", "two uniformed guard silhouettes standing watch on a subway platform at night, plain uniforms with no insignia"),
 ("a5_04_plane_wing_ocean_night", [77], "Cánh máy bay trên đại dương đêm", "an airplane wing over a dark ocean at night, a faint line of dawn on the horizon, seen from a cabin window"),
 ("a5_05_white_chrysanthemums", [78], "Hoa cúc trắng trong phòng tang lễ, không người", "white chrysanthemum wreaths in a dim quiet funeral hall, an empty row of chairs, soft candle light, nobody present"),
 ("a5_06_one_lit_window_city", [79, 80], "Một ô cửa sáng giữa hàng nghìn ô cửa tối", "a vast dark apartment block at night with thousands of dark windows and only one window warmly lit"),
 ("a5_07_apron_suitcase_chair", [81, 82], "Tạp dề và vali trên ghế gỗ bên cửa sổ", "a folded white chef's apron and a small plain suitcase resting on a wooden chair by a window at dawn, pale mist outside"),
 ("a5_08_kitchen_phone_call", [83], "Bóng người quay lưng gọi điện trong bếp nhỏ ban đêm", "a figure seen from behind as a pitch-black silhouette in a small dark kitchen at night holding a phone to the ear, a kettle steaming on the stove, the head turned away toward the window"),
 ("a5_09_printing_press_blank", [84, 85], "Máy in báo quay những tờ giấy trắng", "a large printing press running at night, endless sheets of blank white paper rushing through the rollers"),
 ("a5_10_many_candles_together", [86], "Nhiều bàn tay khác nhau cùng cầm nến", "many different hands holding candles close together in the dark, the flames merging into one glow"),
 ("a5_11_hands_pull_rope", [87, 88], "Nhiều bàn tay cùng giành một bánh lái về nhiều phía", "several hands from different sides gripping a thick wooden ship's steering wheel in the dark, each pulling it a different way"),
 ("a5_12_rush_hour_motion_blur", [89, 90], "Ga tàu giờ cao điểm, đám đông nhoè chuyển động", "a busy subway platform at rush hour seen from behind the crowd, silhouettes blurred in motion, the side of a plain silver train with no markings, everything ordinary"),
 ("a5_13_magnifier_bright_dot", [91, 92, 93], "Kính lúp phóng to một chấm sáng trên tấm bản đồ tối", "a magnifying glass over a single bright dot on a large dark unmarked map, the rest of the map in shadow"),
 ("a6_01_open_folder_lamp", [94], "Tập hồ sơ đóng dưới đèn bàn", "a closed plain dark cardboard folder under a desk lamp, a fountain pen resting on it, the rest of the room in darkness"),
 ("a6_02_witness_stand_screen", [95, 96], "Bục nhân chứng và màn hình trống trong phòng xử", "a courtroom witness stand beside a large blank screen on a stand, empty seats, pale light"),
 ("a6_03_state_capitol_night", [97], "Toà nhà nghị viện bang về đêm", "a grand state capitol building with towers at night, wide empty plaza, a few lit windows"),
 ("a6_04_empty_jury_box", [98], "Ghế bồi thẩm đoàn trống", "an empty jury box with twelve wooden chairs in a dark courtroom, a single beam of light across them"),
 ("a6_05_kitchen_dawn_cold_wok", [99, 100], "Bếp lúc bình minh, chảo nguội, nắng sớm qua cửa sổ", "close view of a folded white chef's cap lying on a clean steel counter beside a cold wok, pale dawn light falling across them, plain dark background"),
 ("a6_06_train_into_tunnel_light", [101], "Đoàn tàu chạy vào đường hầm hướng về vệt sáng", "a subway train pulling away into a tunnel toward a distant soft light"),
]
ENDCARD = ("endcard_lantern_bridge", "Thẻ kết: cầu đêm với một chiếc đèn lồng (chữ AMBER EYES do Pillow vẽ, H12)",
           "a dark empty riverside at night, a single red paper lantern glowing on a railing, a large empty dark sky above")


def build(shots):
    by = {s["shot"]: s for s in shots}
    jobs, rows, used = [], [], []
    for name, ids, desc, scene in LONG:
        name = f"jl_{name}"
        used += ids
        jobs.append({"name": name, "shots": ids,
                     "sentences": ",".join(x for i in ids for x in by[i]["sentences"]), "desc": desc,
                     "prompt": scene_only(scene), "prompt_full": prompt(scene, "16:9"), "aspect": "16:9"})
        for i in ids:
            s = by[i]
            rows.append((i, s["sentences"][0] + (".." + s["sentences"][-1] if len(s["sentences"]) > 1 else ""),
                         s["role"], s["dur"], name, s["text"]))
    rows.sort()
    order_ok = used == sorted(used)
    viol = [(j["name"], len(j["shots"]), round(sum(by[i]["dur"] for i in j["shots"]), 1))
            for j in jobs if len(j["shots"]) > 3 or sum(by[i]["dur"] for i in j["shots"]) > 30]
    short = [s["shot"] for s in shots if s["dur"] < 3]
    return jobs, rows, {"shots": len(by), "bg": len(jobs), "shot_per_bg": round(len(by) / len(jobs), 2),
                        "missing_shots": sorted(set(by) - set(used)), "dup_shot": len(used) != len(set(used)),
                        "order_ok": order_ok, "h22_viol": viol, "short_lt3s": short,
                        "prompt_unique": f"{len({j['prompt'] for j in jobs})}/{len(jobs)}"}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    shots = S.shots(S.sentences())
    jobs, rows, st = build(shots)
    end = {"name": "jl_" + ENDCARD[0], "shots": ["endcard"], "sentences": "", "desc": ENDCARD[1],
           "prompt": scene_only(ENDCARD[2]), "prompt_full": prompt(ENDCARD[2], "16:9"), "aspect": "16:9"}
    # 19/12/2026: tách shot dài theo timeline THẬT VI/EN/JA (.work/jl_shot_split.json, max 15 s/shot, H10/H22)
    SP = json.loads((ROOT / ".work/jl_shot_split.json").read_text(encoding="utf-8"))
    by_bg = {}
    for p in SP: by_bg.setdefault(p["bg"], []).append(p)
    for j in jobs:   # cắt lại mã câu của job cũ theo phần còn giữ (H28e)
        j["sentences"] = ",".join(x for p in by_bg[j["name"]] for x in p["sentences"])
        j["shots"] = [p["shot"] if p["part"] == 0 else f'{p["shot"]}.{p["part"]}' for p in by_bg[j["name"]]]
    for name, ps in by_bg.items():
        if any(j["name"] == name for j in jobs): continue
        sc = ps[0]["scene"]
        jobs.append({"name": name, "shots": [f'{p["shot"]}.{p["part"]}' for p in ps],
                     "sentences": ",".join(x for p in ps for x in p["sentences"]), "desc": ps[0]["desc"],
                     "prompt": scene_only(sc), "prompt_full": prompt(sc, "16:9"), "aspect": "16:9"})
        for p in ps:
            ids = p["sentences"]
            rows.append((p["shot"] + p["part"] / 10, ids[0] + (".." + ids[-1] if len(ids) > 1 else ""), "", p["maxdur"], name, ""))
    rows.sort(key=lambda r: r[0])
    st["split_shots"] = len(SP); st["bg"] = len(jobs); st["new_bg_split"] = sum(1 for p in SP if p["part"] > 0)
    st["prompt_unique"] = f"{len({j['prompt'] for j in jobs})}/{len(jobs)}"
    jobs.append(end); st["bg"] += 1; st["note"] = "+1 nền thẻ kết riêng (H12/H22)"
    (ROOT / ".work/bg_jobs_jl.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
    L = ["# BẢNG SHOT ↔ ẢNH — TIN NÓNG JACKY LIANG (16:9)", "",
         "*Sinh tự động bởi `.work/jl_bg_plan.py` từ `kichban_JieCaiLiang_NHAP.md` (v1, duyệt 18/12/2026) · mã câu `<hồi>.<lượt>#<câu>` (Kết = hồi 6) · "
         "thời lượng ƯỚC (3,6 tiếng/s + 0,45 s) — thời lượng thật lấy từ timeline sau khi đọc giọng (H14)*", "",
         "> Ràng buộc ảnh: không vẽ nạn nhân (kể cả bóng), không vẽ ba nghi phạm vị thành niên, không cảnh bạo lực, không chữ.", "",
         "| Chỉ số | Giá trị |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in st.items()]
    L += ["", "| Shot | Câu | Vai | Ước (s) | Nền | Lời (rút gọn) |", "|---:|---|---|---:|---|---|"]
    for i, ids, role, d, bg, text in rows:
        t = text.replace("|", "/")
        L.append(f"| {i} | `{ids}` | {role} | {d} | `{bg}` | {t[:90]}{'…' if len(t) > 90 else ''} |")
    L.append(f"| kết | — | — | 6,0 | `{end['name']}` | Thẻ kết HỒ SƠ · AMBER EYES (Pillow, H12) |")
    (OUT / "Bang_Shot_Anh_JieCaiLiang.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(st, ensure_ascii=False))
    ok = not (st["missing_shots"] or st["dup_shot"] or st["h22_viol"] or not st["order_ok"])
    print("KET QUA:", "DAT" if ok else "TRUOT")
    sys.exit(0 if ok else 1)
