# -*- coding: utf-8 -*-
"""Kiem tra ban giao TK17/TK18: master, QC, report, CanNghe, ho so, provenance (L7)."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CLIPS = [f"TK{i}" for i in range(1, 7)]
ok = True

print("=== 1. MASTER (36 file) ===")
for ep in ("17", "18"):
    for suf in ("", "_EN", "_JA"):
        d = TIK / f"Tap{ep}{suf}"
        wavs = sorted(d.glob("master_audio_TK*.wav"))
        mp3s = sorted(d.glob("master_audio_TK*.mp3"))
        miss = [c for c in CLIPS if not (d / f"master_audio_{c}.wav").exists()]
        sz = [round((d / f"master_audio_{c}.wav").stat().st_size / 1e6, 1) for c in CLIPS
              if (d / f"master_audio_{c}.wav").exists()]
        print(f"  Tap{ep}{suf}: wav={len(wavs)} mp3={len(mp3s)}" +
              (f"  THIEU {miss}" if miss else "") + f"  dung luong {min(sz)}-{max(sz)} MB")
        if miss or len(wavs) != 6 or len(mp3s) != 6:
            ok = False

print("=== 2. QC / BAO CAO / CANNGHE ===")
for ep in ("17", "18"):
    for f in (TIK / f"BaoCao_QC_TK{ep}_3NN.json", TIK / f"BAO_CAO_AUDIO_TK{ep}_3NN.md"):
        print(f"  {'OK ' if f.exists() else 'THIEU'} {f.name}")
        ok = ok and f.exists()
    for suf, lg in (("", "VI"), ("_EN", "EN"), ("_JA", "JA")):
        f = TIK / f"Tap{ep}{suf}" / f"CanNghe_TK{ep}_{lg}.md"
        st = "OK " if f.exists() else "THIEU"
        print(f"  {st} {f.name}")
        ok = ok and f.exists()
    for suf in ("", "_EN", "_JA"):
        f = TIK / f"Tap{ep}{suf}" / f"KE_HOACH_CLIP_TAP{ep}{suf}.md"
        st = "OK " if f.exists() else "THIEU"
        print(f"  {st} ho so {f.name}")
        ok = ok and f.exists()

print("=== 3. NOI DUNG QC ===")
for ep in ("17", "18"):
    q = json.loads((TIK / f"BaoCao_QC_TK{ep}_3NN.json").read_text(encoding="utf-8"))
    npass = nflag = nfail = nreal = nart = 0
    for lg, d in q["langs"].items():
        m_ok = sum(1 for m in d["masters"].values() if m.get("pass"))
        g14bad = [g for g in d["g14"] if not g["pass"]]
        g9bad = [g for g in d["g9"] if not g["pass"]]
        n = d["lines"]
        nflag += d["flag"]; nfail += d["fail"]; nreal += d["flag_real"]; nart += d["asr_artifact"]
        npass += n - d["flag"] - d["fail"]
        print(f"  TK{ep} {lg.upper()}: {n} cau | FLAG {d['flag']} (that {d['flag_real']}, art {d['asr_artifact']}) "
              f"FAIL {d['fail']} | master {m_ok}/6 | G14 truot {len(g14bad)} | G9 <4nc {[g['pair'] for g in g9bad]}")
        if m_ok != 6 or g14bad or d["fail"]:
            ok = False
    print(f"  TK{ep} TONG: PASS {npass} · FLAG {nflag} (that {nreal}) · artifact {nart} · FAIL {nfail}")

print("=== 4. PROVENANCE (L7) ===")
prov_p = ROOT / "provenance.json"
prov = json.loads(prov_p.read_text(encoding="utf-8"))
items = prov if isinstance(prov, list) else prov.get("taisan", prov.get("items", []))
print(f"  provenance.json: {prov_p.stat().st_size/1024:.0f} KB · {len(items)} muc")
names = set()
for it in items:
    if isinstance(it, dict):
        for k in ("path", "file", "ten", "name", "tai_san"):
            if k in it:
                names.add(str(it[k]))
                break
need = []
for ep in ("17", "18"):
    for suf in ("", "_EN", "_JA"):
        for c in CLIPS:
            need.append(f"Tap{ep}{suf}/master_audio_{c}.wav")
            need.append(f"Tap{ep}{suf}/master_audio_{c}.mp3")
miss = [n for n in need if not any(n.replace("\\", "/") in x.replace("\\", "/") for x in names)]
print(f"  master trong provenance: {len(need)-len(miss)}/{len(need)}" + (f"  THIEU {miss[:6]}" if miss else ""))
if miss:
    ok = False
print("  mau:", json.dumps(items[0], ensure_ascii=False)[:300])

print("\nKET LUA:", "DAT" if ok else "CO VAN DE")
sys.exit(0 if ok else 1)
