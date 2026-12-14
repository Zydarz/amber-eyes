# -*- coding: utf-8 -*-
"""In desc cua 11 job co ten giong danh sach tap (nhom cuoi bg_jobs_tap16.json)."""
import io
import json
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = r"D:/TEST/Gax/amber-eyes"
jobs = json.loads(io.open(ROOT + "/.work/bg_jobs_tap16.json", encoding="utf-8-sig").read())
NAMES = [
    "t16_westfield_residential_avenue_spring",
    "t16_breeze_knoll_grand_ballroom_empty",
    "t16_amber_eyes_closing_dossier_list",
    "t16_carved_family_album_empty_silhouettes",
    "t16_chevrolet_impala_airport_parking_snow",
    "t16_accountant_ledger_red_deficit_ink",
    "t16_lutheran_cross_austere_study_wall",
    "t16_frank_bender_sculpting_clay_tools",
    "t16_vintage_crt_television_broadcast_amw",
    "t16_colorado_neighbor_whispering_telephone",
    "t16_richmond_accounting_office_desk_arrest",
]
m = {j["name"]: j for j in jobs}
for n in NAMES:
    j = m.get(n)
    if not j:
        print("MISS", n)
        continue
    print("=" * 100)
    print(n, "| act", j.get("act"), "|", j.get("sentences"))
    print("-- desc VI:")
    print((j.get("desc") or "").strip()[:900])
    print("-- prompt EN 16:9:")
    print((j.get("prompt") or "").strip()[:700])
