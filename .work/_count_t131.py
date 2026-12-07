import sys, json, importlib.util
spec = importlib.util.spec_from_file_location("pk", r".work/parse_kichban.py")
pk = importlib.util.module_from_spec(spec); spec.loader.exec_module(pk)
base = r"01_KICH_BAN/BayTamLyVaHanhVi/ChuyenDe13_KyNgheXaHoi_TamLyToiPhamKyNguyenSo"
FILLER = {"Xin chào!","Tạm biệt!","Cảm ơn!","Chúc bình an!","Hẹn gặp lại!","Chúc vui vẻ!","Chúc an lành!","Kính chúc an lành!","Trân trọng!","Cảm ơn quý vị!","Tạm biệt quý vị!","Chúc hạnh phúc!","Chúc sức khỏe!","Kính chúc an khang!","Hẹn gặp lại quý vị!","Cảm ơn rất nhiều!","Xin cảm ơn!","Chúc an khang!","Xin chào quý vị!","Trân trọng kính chào!","Chúc quý vị ngủ ngon!","Chúc quý vị bình an!","Xin chào tạm biệt!","Chúc bình an!","Xin chào!","Cảm ơn quý vị đã đồng hành!","Chúc quý vị vạn sự như ý!","Xin chào và tạm biệt!","Chúc vui vẻ!"}
for ep in range(131,141):
    f = f"{base}/Tap{ep}/kichban_tap{ep}.md"
    els = pk.parse_file(f)
    sents = [s for e in els if e["kind"]=="LOI" for s in e["sentences"]]
    fill = [s for s in sents if s["text"].strip() in FILLER]
    roles = {}
    for e in els:
        if e["kind"]=="LOI": roles[e["role"]] = roles.get(e["role"],0)+len(e["sentences"])
    print(ep, "total_sent=%d"%len(sents), "filler=%d"%len(fill), "real=%d"%(len(sents)-len(fill)))
    print("   roles:", roles)
