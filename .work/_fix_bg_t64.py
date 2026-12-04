import importlib.util, json, glob, re
spec = importlib.util.spec_from_file_location("pk", ".work/parse_kichban.py")
pk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pk)
f = sorted(g for g in glob.glob("01_KICH_BAN/Ho_So_Toi_Pham/Tap64/kichban_tap64_*.md")
           if not re.search(r"_cu|_EN|_JA|_KO|backup", g))[-1]
codes = [s["id"] for e in pk.parse_file(f) for s in (e.get("sentences") or [])]
pos = {c: i for i, c in enumerate(codes)}


def rng(a, b=None):
    b = b or a
    return ",".join(codes[pos[a]:pos[b] + 1])


OLD = json.load(open(".work/_cu/bg_jobs_old_20261204/bg_jobs_tap64.json", encoding="utf-8"))
byact = {a: [x for x in OLD if str(x["sentences"]).startswith(f"{a}.")] for a in range(1, 6)}
S = ("graphic novel noir, silhouettes only with faces hidden in shadow, completely blank and "
     "unmarked surfaces with no writing at all, deep shadows, moody amber light")
P = []


def J(a, i, x, y=None):
    P.append((a, i, x, y, None))


def N(a, name, x, y, desc, prompt):
    P.append((a, None, x, y, (name, desc, prompt + ", " + S)))


# ---- HỒI 1
J(1, 0, "1.02#1"); J(1, 1, "1.02#2"); J(1, 2, "1.02#3"); J(1, 8, "1.02#4"); J(1, 4, "1.02#5")
J(1, 6, "1.02#6"); J(1, 3, "1.02#7"); J(1, 7, "1.02#8")
J(1, 5, "1.02#9", "1.02#11"); J(1, 12, "1.02#12"); J(1, 14, "1.02#13"); J(1, 16, "1.02#14")
J(1, 17, "1.02#15", "1.02#16")
J(1, 24, "1.03#1", "1.03#2"); J(1, 9, "1.03#3", "1.03#4"); J(1, 10, "1.03#5"); J(1, 13, "1.03#6")
J(1, 11, "1.03#7"); J(1, 25, "1.03#8", "1.03#9")
J(1, 26, "1.03#10"); J(1, 27, "1.03#11", "1.03#12"); J(1, 30, "1.03#13", "1.03#15")
J(1, 31, "1.03#16", "1.03#18")
J(1, 22, "1.04#1"); J(1, 18, "1.04#2"); J(1, 19, "1.04#3"); J(1, 20, "1.04#4", "1.04#5")
J(1, 21, "1.04#6"); J(1, 23, "1.04#7", "1.04#8")
J(1, 28, "1.04#9", "1.04#10"); J(1, 29, "1.04#11", "1.04#12")
N(1, "a1_33_banks_guards_suspicion_door", "1.04#13", "1.04#14",
  "Nghi kỵ bao trùm, ngân hàng tăng bảo vệ túc trực ngoài cửa.",
  "Wide shot of a bank entrance with glass doors at dusk, two silhouetted security guards standing outside, a few hurrying pedestrian silhouettes glancing around nervously, rainy street")
N(1, "a1_34_public_spaces_losing_safety", "1.05#1", "1.05#2",
  "Không gian công cộng mất cảm giác an toàn, người dân bước vội.",
  "Empty public plaza at night with a bench and street lamps, a few lone silhouettes hurrying away looking over their shoulders, wet pavement reflections")
N(1, "a1_35_chessboard_shadow_above_system", "1.05#3", "1.05#4",
  "Kẻ thủ ác tin mình hơn cả hệ thống pháp luật, kiểm soát ván cờ sinh tử.",
  "Close view of a chessboard on a dark table, pieces casting long shadows, a huge looming silhouette above the board, amber lamp light")
N(1, "a1_36_euphoria_rising_silhouette", "1.05#5", "1.05#6",
  "Cái tôi kiêu ngạo dâng cao qua từng lần thoát vây.",
  "Low angle view of a lone silhouette standing atop a tall stack of concrete steps above a misty city skyline at dawn, arms slightly raised, triumphant posture")
N(1, "a1_37_giant_shadow_over_small_city", "1.05#7", "1.05#8",
  "Bóng khổng lồ phủ lên thành phố nhỏ, quyền lực tuyệt đối trong ảo tưởng.",
  "Aerial view of a small city at night with a gigantic silhouette shadow stretching across its rooftops from a single distant figure, amber windows below")
N(1, "a1_38_cracking_pedestal_arrogance", "1.05#9", "1.05#10",
  "Bệ đỡ kiêu ngạo nứt rạn báo hiệu sụp đổ.",
  "Dramatic shot of a tall stone pedestal with a hairline crack running up its length, a small dark silhouette standing on top, dust falling, dim spotlight")
N(1, "a1_39_tightening_thread_dawn_clock", "1.05#11", "1.05#12",
  "Những dấu vết nhỏ siết chặt dần, ngày định mệnh đến gần.",
  "Close view of a plain wall clock without numbers, a frayed red thread stretched tight across a dark wall, first pale dawn light through a window")
N(1, "a1_40_opening_blank_dossier_lamp", "1.06#1", "1.06#2",
  "Lật mở hồ sơ nhân thân trên bàn dưới ngọn đèn.",
  "Overhead view of a dark wooden desk with a closed blank folder being opened by a silhouetted hand, an amber desk lamp, rain streaking a window behind")
# ---- HỒI 2
J(2, 0, "2.02#1"); J(2, 2, "2.02#2"); J(2, 4, "2.02#3"); J(2, 6, "2.02#4"); J(2, 8, "2.02#5")
J(2, 9, "2.02#6"); J(2, 10, "2.02#7"); J(2, 11, "2.02#8", "2.02#10")
J(2, 12, "2.03#1", "2.03#2"); J(2, 13, "2.03#3"); J(2, 14, "2.03#4"); J(2, 15, "2.03#5", "2.03#6")
J(2, 16, "2.04#1", "2.04#2"); J(2, 17, "2.04#3"); J(2, 1, "2.04#4", "2.04#5"); J(2, 3, "2.04#6")
N(2, "a2_33_safe_solitude_sealed_room_mask", "2.04#7", "2.04#9",
  "Cô lập triệt để là trạng thái an toàn, chỉ đeo mặt nạ tạm thời khi tiếp xúc.",
  "Bare sealed room with one small window, a lone silhouette sitting on the floor, a plain blank mask hanging on a wall hook beside the door, thin amber light")
N(2, "a2_34_fortress_of_self_justification_wall", "2.05#1", "2.05#2",
  "Bức tường tự bào chữa kiên cố nhiều lớp bao quanh một bóng người.",
  "Tall layered stone walls forming a fortress ring around a small lone silhouette in the center, seen from above, fog at the base")
N(2, "a2_35_outcast_warrior_alone_at_gate", "2.05#3", "2.05#4",
  "Kẻ tự coi là chiến binh bị ruồng bỏ đứng một mình trước cánh cổng đóng.",
  "Lone silhouette standing before huge closed iron gates at night in rain, back to the viewer, a distant city glow behind the gates")
J(2, 28, "2.05#5"); J(2, 29, "2.05#6")
N(2, "a2_36_blind_spot_prejudice_crowd_scale", "2.05#7", "2.05#9",
  "Điểm mù định kiến: đám đông không nhìn thấy người bình thường lẫn trong họ.",
  "Crowd of identical silhouettes walking on a city street in daylight haze, one silhouette among them subtly highlighted by a faint amber rim light, everyone looking elsewhere")
N(2, "a2_37_invisible_ordinary_man_paying_stall", "2.05#10", "2.05#12",
  "Người đàn ông bình thường trả tiền sòng phẳng, tàng hình trước mắt mọi người.",
  "Street food stall at dusk with steam, a plain silhouetted man in worn clothes handing over coins, vendor silhouette not noticing him, ordinary evening crowd")
J(2, 30, "2.05#13"); J(2, 31, "2.05#14")
J(2, 18, "2.06#1", "2.06#2"); J(2, 20, "2.06#3"); J(2, 24, "2.06#4"); J(2, 26, "2.06#5")
J(2, 27, "2.06#6"); J(2, 25, "2.06#7", "2.06#8"); J(2, 19, "2.06#9")
N(2, "a2_38_cash_split_hidden_stashes", "2.06#10", "2.06#10",
  "Tiền cướp được chia nhỏ cất giấu cẩn thận qua nhiều năm.",
  "Close view of several plain cloth bundles hidden in different dark crevices of a rock wall, a silhouetted hand placing one of them, flashlight glow")
N(2, "a2_39_ascetic_bare_room_no_trace", "2.06#11", "2.06#12",
  "Lối sống khổ hạnh cực đoan, không để lại dòng tiền hay dấu vết nào.",
  "Austere empty room with only a thin mat and a water bottle, bare concrete walls, a single silhouette sitting upright, cold blue-gray light through a high window")
N(2, "a2_40_old_wolf_returns_to_den_cliff", "2.07#1", "2.07#2",
  "Con sói già quay về hang ổ cũ trên sườn dốc nhìn xuống thành phố quê nhà.",
  "Lone silhouette of a man on a rocky ridge at dusk looking down at a river city with scattered lights, mist rising from the river")
# ---- HỒI 3
J(3, 0, "3.02#1"); J(3, 1, "3.02#2"); J(3, 2, "3.02#3"); J(3, 3, "3.02#4")
J(3, 16, "3.02#5", "3.02#6"); J(3, 4, "3.02#7")
J(3, 6, "3.03#1"); J(3, 7, "3.03#2"); J(3, 8, "3.03#3"); J(3, 12, "3.03#4"); J(3, 13, "3.03#5")
J(3, 14, "3.03#6"); J(3, 9, "3.03#7", "3.03#8")
J(3, 10, "3.03#9"); J(3, 11, "3.03#10"); J(3, 18, "3.03#11"); J(3, 19, "3.03#12", "3.03#13")
J(3, 25, "3.03#14", "3.03#16"); J(3, 15, "3.03#17", "3.03#18")
J(3, 17, "3.03#19", "3.03#21")
N(3, "a3_33_curfew_empty_street_shuttered_windows", "3.03#22", "3.03#23",
  "Phố vắng giờ giới nghiêm, cửa sổ đóng kín, cả khu dân cư nín thở chờ tin.",
  "Empty narrow residential street at night, all windows shuttered with a few thin lines of light, a distant silhouetted patrol figure, humid haze")
J(3, 20, "3.03#24", "3.03#25"); J(3, 21, "3.03#26", "3.03#27"); J(3, 22, "3.03#28", "3.03#29")
J(3, 28, "3.03#30"); J(3, 29, "3.03#31"); J(3, 24, "3.03#32", "3.03#33"); J(3, 26, "3.03#34", "3.03#35")
J(3, 27, "3.04#1", "3.04#2")
N(3, "a3_34_cornered_animal_reflex_dark_alley", "3.04#3", "3.04#5",
  "Bản năng sinh tồn của kẻ bị dồn vào đường cùng, chỉ còn phản xạ phòng vệ.",
  "Dead-end dark alley with high brick walls, a crouched silhouette pressed against the wall, narrowing beams of searchlights from the alley mouth")
J(3, 23, "3.04#6")
N(3, "a3_35_street_maze_daylight_buying_supplies", "3.04#7", "3.04#9",
  "Mê cung đường phố ban ngày, buộc phải lộ diện để mua nhu yếu phẩm.",
  "Busy narrow city market lane in harsh daylight forming a maze of stalls, one hooded silhouette moving cautiously through the crowd, plainclothes silhouettes scattered watching")
J(3, 30, "3.05#1"); J(3, 31, "3.05#2")
# ---- HỒI 4
J(4, 0, "4.02#1"); J(4, 1, "4.02#2")
J(4, 4, "4.03#1"); J(4, 2, "4.03#2"); J(4, 6, "4.03#3"); J(4, 7, "4.03#4"); J(4, 5, "4.03#5")
J(4, 3, "4.03#6"); J(4, 8, "4.03#7"); J(4, 12, "4.03#8"); J(4, 14, "4.03#9")
J(4, 10, "4.04#1"); J(4, 16, "4.04#2"); J(4, 18, "4.04#3"); J(4, 20, "4.04#4"); J(4, 24, "4.04#5")
J(4, 26, "4.04#6"); J(4, 13, "4.04#7"); J(4, 22, "4.04#8"); J(4, 23, "4.04#9", "4.04#11")
N(4, "a4_33_commendation_empty_podium_two_chairs", "4.04#12", "4.04#13",
  "Ngăn chặn thảm kịch, vinh danh chiến công: bục trống với hai chiếc ghế.",
  "Quiet ceremony hall with an empty podium and two empty chairs under warm light, rows of silhouetted attendees standing in respect, flags hanging softly")
J(4, 30, "4.04#14"); J(4, 31, "4.04#15", "4.04#17"); J(4, 17, "4.04#18", "4.04#19")
J(4, 25, "4.04#20"); J(4, 27, "4.04#21", "4.04#22")
J(4, 19, "4.05#1", "4.05#2"); J(4, 28, "4.05#3"); J(4, 29, "4.05#4", "4.05#5")
J(4, 9, "4.05#6", "4.05#7"); J(4, 11, "4.05#8", "4.05#9"); J(4, 21, "4.05#10")
N(4, "a4_34_closing_curtain_empty_alley_dawn", "4.06#1", "4.06#1",
  "Bức màn khép lại: con ngõ vắng lúc bình minh, tấm rèm đổ bóng.",
  "Empty narrow alley at first dawn light with a heavy dark shadow being pushed aside by pale sunlight, cobblestones glistening, calm and closure")
# ---- HỒI 5
J(5, 0, "5.02#1"); J(5, 2, "5.02#2"); J(5, 4, "5.02#3"); J(5, 10, "5.02#4"); J(5, 8, "5.02#5")
J(5, 18, "5.02#6"); J(5, 6, "5.02#7")
J(5, 5, "5.03#1", "5.03#2"); J(5, 11, "5.03#3", "5.03#4"); J(5, 12, "5.03#5"); J(5, 14, "5.03#6")
J(5, 16, "5.03#7"); J(5, 20, "5.03#8"); J(5, 21, "5.03#9"); J(5, 22, "5.03#10")
J(5, 24, "5.03#11", "5.03#12"); J(5, 25, "5.03#13"); J(5, 29, "5.03#14")
J(5, 26, "5.04#1"); J(5, 27, "5.04#2")
J(5, 28, "5.05#1"); J(5, 30, "5.05#2"); J(5, 31, "5.05#3")

out = []
used = set()
for a, i, x, y, new in P:
    if new:
        name, desc, prompt = new
        out.append({"name": "t64_" + name, "act": a, "sentences": rng(x, y), "desc": desc, "prompt": prompt})
    else:
        assert (a, i) not in used, (a, i)
        used.add((a, i))
        j = dict(byact[a][i])
        j["sentences"] = rng(x, y)
        j["act"] = a
        out.append(j)
out.sort(key=lambda z: pos[z["sentences"].split(",")[0]])
names = [z["name"] for z in out]
assert len(names) == len(set(names))
json.dump(out, open(".work/bg_jobs_tap64.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
tot_old = sum(len(v) for v in byact.values())
print("jobs", len(OLD), "->", len(out), "giu", len(used), "xoa", tot_old - len(used), "moi", len(out) - len(used))
