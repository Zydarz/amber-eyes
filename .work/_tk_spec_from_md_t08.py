# -*- coding: utf-8 -*-
"""Parse KE_HOACH_CLIP_TAP08*.md (ban 2) -> danh sach dong (code, vai, emotion, speed, nghi, nen, motion, loi, nguon)
va SO SANH voi SPEC_AUDIO_CLIP_TAP08.json (ban cu).

Dung:  py -3 .work/_tk_spec_from_md_t08.py            # in bang so sanh
       py -3 .work/_tk_spec_from_md_t08.py --check    # chi bao loi
       py -3 .work/_tk_spec_from_md_t08.py --write    # viet lai SPEC 3 ngon ngu + payload Kaggle
"""
import argparse
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = pathlib.Path(__file__).resolve().parent.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
LANGS = [
    ("vi", "Tap08", "KE_HOACH_CLIP_TAP08.md", "SPEC_AUDIO_CLIP_TAP08.json"),
    ("en", "Tap08_EN", "KE_HOACH_CLIP_TAP08_EN.md", "SPEC_AUDIO_CLIP_TAP08.json"),
    ("ja", "Tap08_JA", "KE_HOACH_CLIP_TAP08_JA.md", "SPEC_AUDIO_CLIP_TAP08.json"),
]
ROW_RE = re.compile(r"^\|\s*`(TK\d\.\d+#\d+)`\s*\|(.*)$")


def parse_md(path):
    """-> {clip: [row dict]} theo thu tu xuat hien."""
    txt = path.read_text(encoding="utf-8")
    out = {}
    cur = None
    for line in txt.splitlines():
        h = re.match(r"^#{2,4}\s*(TK[1-5])\b", line)
        if h:
            cur = h.group(1)
            out.setdefault(cur, [])
            continue
        m = ROW_RE.match(line.strip())
        if not m or cur is None:
            continue
        code = m.group(1)
        cells = [c.strip() for c in m.group(2).split("|")]
        # cells: vai | emotion | speed | nghi | nen | motion | loi | nguon | (trailing empty)
        cells = [c for c in cells if c != ""]
        if len(cells) < 8:
            continue
        vai, emo, speed, nghi, nen, motion, loi, nguon = cells[:8]
        out[cur].append({
            "code": code,
            "role": vai,
            "emotion": emo,
            "speed": float(speed),
            "pause_after": float(nghi),
            "bg": nen.strip("` "),
            "motion": motion,
            "text": loi,
            "source": nguon.strip("` "),
        })
    return out


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


def load_spec(path):
    d = json.loads(path.read_text(encoding="utf-8"))
    clips = d.get("clips", d)
    out = {}
    for cid, c in clips.items():
        out[cid] = c.get("lines", [])
    return d, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()

    summary = {}
    for lang, folder, mdname, spname in LANGS:
        md = parse_md(TIK / folder / mdname)
        specd, spec = load_spec(TIK / folder / spname)
        print("=" * 78)
        print(f"{lang.upper()}  {folder}   MD: {sum(len(v) for v in md.values())} dong | "
              f"SPEC: {sum(len(v) for v in spec.values())} dong")
        lang_rows = {}
        for cid in ["TK1", "TK2", "TK3", "TK4", "TK5"]:
            mrows = md.get(cid, [])
            srows = spec.get(cid, [])
            mcodes = [r["code"] for r in mrows]
            scodes = [r.get("code") for r in srows]
            only_md = [c for c in mcodes if c not in scodes]
            only_sp = [c for c in scodes if c not in mcodes]
            s_by_code = {r.get("code"): r for r in srows}
            diffs = []
            for r in mrows:
                s = s_by_code.get(r["code"])
                if not s:
                    continue
                if norm(s["text"]) != norm(r["text"]):
                    diffs.append((r["code"], norm(s["text"]), norm(r["text"])))
                for k_md, k_sp in (("role", "role"), ("bg", "bg")):
                    if str(s.get(k_sp, "")).strip("` ") != str(r.get(k_md, "")).strip("` "):
                        diffs.append((r["code"], f"{k_sp}: {s.get(k_sp)}", f"MD {k_md}: {r.get(k_md)}"))
            print(f"  --- {cid}: MD {len(mrows)} dong | SPEC {len(srows)} dong")
            if only_md:
                print("     chi trong MD :", ", ".join(only_md))
            if only_sp:
                print("     chi trong SPEC:", ", ".join(only_sp))
            for c, s_txt, m_txt in diffs:
                print(f"     [TEXT/BG DIFF] {c}\n        SPEC: {s_txt[:110]}\n        MD  : {m_txt[:110]}")
            lang_rows[cid] = mrows
        summary[lang] = lang_rows

    if a.write:
        for lang, folder, mdname, spname in LANGS:
            rows = summary[lang]
            spec_path = TIK / folder / spname
            specd, _ = load_spec(spec_path)
            new_clips = {}
            for cid, mrows in rows.items():
                old = specd["clips"][cid]
                new_clips[cid] = {
                    "title": old.get("title", ""),
                    "estimated_duration": old.get("estimated_duration", 0),
                    "bgm": old.get("bgm", ""),
                    "sfx": old.get("sfx", []),
                    "lines": [
                        {"code": r["code"], "role": r["role"], "emotion": r["emotion"], "speed": r["speed"],
                         "pause_after": r["pause_after"], "text": r["text"], "bg": r["bg"],
                         "motion": r["motion"], "source": r["source"]}
                        for r in mrows
                    ],
                }
            specd["clips"] = new_clips
            specd["source"] = "KE_HOACH_CLIP_TAP08.md (ban 2, 01/12/2026)"
            specd["engine"] = specd.get("engine", "VoxCPM2")
            spec_path.write_text(json.dumps(specd, ensure_ascii=False, indent=1), encoding="utf-8")
            n = sum(len(v["lines"]) for v in new_clips.values())
            print(f"[written] {spec_path}  ({n} dong)")

    if a.check:
        ok = True
        for lang, rows in summary.items():
            for cid, mrows in rows.items():
                codes = [r["code"] for r in mrows]
                if len(codes) != len(set(codes)):
                    print(f"!! {lang} {cid}: trung ma")
                    ok = False
                for r in mrows:
                    if not r["text"].strip():
                        print(f"!! {lang} {cid} {r['code']}: loi rong")
                        ok = False
        print("CHECK:", "OK" if ok else "LOI")


if __name__ == "__main__":
    main()
