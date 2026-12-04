import json
import re
import shutil

for ep in (62, 64):
    p = f".work/bg_jobs_tap{ep}.json"
    shutil.copy(p, f".work/_cu/bg_jobs_old_20261204/bg_jobs_tap{ep}_truoc_v9.json")
    J = json.load(open(p, encoding="utf-8"))
    for x in J:
        pr = x["prompt"]
        pr = pr.replace(", no gore", "").replace("no gore, ", "").replace(" no gore.", ".")
        if ep == 64:
            n = x["name"]
            if "pistol_on_cobbles" in n:
                pr = pr.replace("a dark pistol lying on the ground under cold morning light",
                                "a single dark leather glove lying on the wet ground under cold morning light, nothing else on the pavement")
                x["name"] = n.replace("pistol_on_cobbles", "glove_on_cobbles")
                x["desc"] = x["desc"].replace("Khẩu súng rơi xuống mặt đường đá ẩm ướt", "Chiếc găng tay da đen bị bỏ lại trên mặt đường đá ẩm ướt, chấm dứt chuỗi ngày kinh hoàng")
            if "muzzle_flash" in n:
                pr = pr.replace("bright amber muzzle flashes illuminating narrow brick walls",
                                "sudden bursts of bright amber light flaring across narrow brick walls")
            if "wanted_poster" in n:
                pr = pr.replace("with a blank wanted poster silhouette",
                                "with a few blank pale paper sheets pasted on it, completely unmarked with no writing at all")
        x["prompt"] = pr
    json.dump(J, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ok")
