import importlib.util,json,glob,re
spec=importlib.util.spec_from_file_location("pk",".work/parse_kichban.py");pk=importlib.util.module_from_spec(spec);spec.loader.exec_module(pk)
f=sorted(g for g in glob.glob("01_KICH_BAN/Ho_So_Toi_Pham/Tap62/kichban_tap62_*.md") if not re.search(r"_cu|_EN|_JA|_KO|backup",g))[-1]
codes=[s["id"] for e in pk.parse_file(f) for s in (e.get("sentences") or [])]
pos={c:i for i,c in enumerate(codes)}
def rng(a,b=None):
    b=b or a; return ",".join(codes[pos[a]:pos[b]+1])
P=".work/bg_jobs_tap62.json"
J=json.load(open(P,encoding="utf-8")); by={x["name"]:x for x in J}
def N(s): return "t62_"+s
plan={ # tên job (sau t62_) -> (từ, đến)
 "a1_17_resident_witness_window_playing_toys":("1.07#7","1.07#9"),
 "a1_18_chanting_incense_seventh_floor":("1.07#10","1.07#11"),
 "a1_19_statues_curtains_police_cordon":("1.07#12","1.07#13"),
 "a1_20_psychology_inner_maze_pressure":("1.08#1","1.08#2"),
 "a1_21_wounded_ego_breaking_point":("1.08#3","1.08#4"),
 "a1_22_micro_cult_living_room":("1.08#5","1.08#6"),
 "a1_23_twisted_religion_key_door":("1.08#7",),
 "a1_27_halo_effect_polite_neighbor":("1.08#8",),
 "a1_25_travel_bag_lift_landing":("1.08#9","1.08#10"),
 "a1_28_folk_ritual_rationalization":("1.08#11",),
 "a1_29_converging_clues_map_pin":("1.08#12",),
 "a1_24_silence_before_arrest_block12":("1.09#1","1.09#3"),
 "a3_16_witness_window_floodlit_raid":("3.06#7","3.06#9"),
 "a3_17_door_forced_open_three_figures":("3.06#10","3.06#11"),
 "a3_18_tearful_witness_investigation_table":("3.06#12","3.06#13"),
 "a3_19_search_warrant_dawn_flat_114":("3.07#1",),
 "a3_20_evidence_seizure_notebooks_cleaners":("3.07#2",),
 "a3_21_bathroom_laundry_cracked_mask":("3.07#3",),
 "a3_22_handcuffed_escort_interrogation":("3.07#4","3.07#5"),
 "a3_23_feigned_insanity_court_dock":("3.07#6","3.07#7"),
 "a3_24_ritual_room_after_search":("3.08#1","3.08#2"),
 "a4_01_high_court_defence_counsel":("4.02#1",),
 "a4_17_forty_one_day_trial_courtroom":("4.02#2",),
 "a4_02_claim_spirits_death_penalty_scales":("4.02#3","4.02#5"),
 "a4_03_psychiatry_experts_debate_prayer":("4.02#6",),
 "a4_18_witness_stand_block12_truth":("4.02#7","4.02#8"),
 "a4_04_remorse_candle_cell":("4.02#9","4.02#10"),
 "a4_05_years_of_nightmare_kneeling":("4.02#11","4.02#12"),
 "a4_06_nuns_visit_moonlit_cell":("4.02#13","4.02#14"),
 "a4_07_plea_for_sentence_kneeling_court":("4.02#15",),
 "a4_08_prosecutor_psychiatrist_meeting":("4.03#1","4.03#2"),
 "a4_09_assessment_room_report":("4.03#3","4.03#4"),
 "a4_10_cunning_smile_scribbled_amulets":("4.03#5",),
 "a4_11_methodical_cleanup_night_bath":("4.03#6",),
 "a4_12_consistent_concealment_thread_eeg":("4.03#7",),
 "a4_13_fake_madness_mask_two_doors":("4.03#8","4.03#9"),
 "a4_14_no_remorse_narcissist_cell":("4.04#1","4.04#2"),
 "a4_15_persecution_delusion_dais":("4.04#3",),
 "a4_16_refuses_clemency_corridor":("4.04#4",),
 "a4_19_contemptuous_gaze_no_remorse":("4.04#5",),
 "a4_17_two_women_moral_transformation":("4.04#6",),
 "a4_18_prison_chapel_priest_guidance":("4.04#7",),
 "a4_19_tears_in_court_gallery":("4.04#8",),
 "a4_20_prison_bars_cut_toxic_bond":("4.04#9","4.04#10"),
 "a4_27_late_awakening_two_cells_contrast":("4.04#11","4.04#12"),
 "a4_20_death_sentence_verdict_1983":("4.05#1",),
 "a4_21_privy_council_london_appeal":("4.05#2",),
 "a4_22_changi_prison_dawn_bereaved_room":("4.05#3",),
 "a4_23_parents_photograph_estate_scars":("4.05#4","4.05#5"),
 "a4_24_ruined_shrine_modern_city":("4.05#6","4.05#8"),
 "a4_25_abandoned_flat_library_night":("4.05#9",),
 "a4_26_survival_principles_family_table":("4.05#10","4.05#11"),
}
delete=["a1_26_locked_windows_corridor_fear","a3_16_fake_kindness_street_approach","a3_17_self_deification_altar_shadow","a3_18_staged_spiritual_theater","a3_19_absolute_power_tiny_cult"]
descs={"a1_23_twisted_religion_key_door":None}
new={"a4_27_late_awakening_two_cells_contrast":{"name":N("a4_27_late_awakening_two_cells_contrast"),"act":4,
 "desc":"Hai phòng giam đối lập: một tối trống bóng quay mặt vào tường, một có tia sáng sớm và hai bóng ngồi cạnh nhau — thức tỉnh quá muộn.",
 "prompt":"Graphic novel noir, two adjoining prison cells seen from a long corridor, the left cell dark and bare with a lone silhouette turned toward the wall, the right cell lit by a thin shaft of morning light through bars with two silhouettes seated side by side, faces hidden in shadow, completely blank and unmarked walls and surfaces with no writing at all, deep shadows, moody amber light, wide cinematic composition."}}
for d in delete:
    assert N(d) in by,d; by.pop(N(d))
for k,v in new.items(): by[N(k)]=v
for k,r in plan.items():
    x=by[N(k)]; x["sentences"]=rng(*r); x.setdefault("act",int(k[1]))
for x in by.values():
    if "act" not in x: x["act"]=int(x["name"][5])
# sắp xếp theo vị trí câu đầu
out=sorted(by.values(),key=lambda x:pos[re.split(r"[,;\s]+",x["sentences"])[0]])
json.dump(out,open(P,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
print(len(J),"->",len(out))
