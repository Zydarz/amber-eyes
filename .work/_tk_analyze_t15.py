# -*- coding: utf-8 -*-
"""Phan tich Tap 15 TikTok: trich danh sach nen `t15_*` tu 3 ngon ngu (VI/EN/JA)
va doi chieu voi mo ta canh goc trong .work/bg_jobs_tap15.json.

Xuat: .work/_tk15_analysis.json  (bang theo clip + mapping ten nen doc 9:16)
"""
import io
import json
import os
import re

ROOT = r"D:/TEST/Gax/amber-eyes"
TIK = os.path.join(ROOT, "02_SAN_XUAT", "TIKTOK")

LANGS = {
    "VI": (os.path.join(TIK, "Tap15", "SPEC_AUDIO_CLIP_TAP15.json"),
           os.path.join(TIK, "Tap15", "KE_HOACH_CLIP_TAP15.md")),
    "EN": (os.path.join(TIK, "Tap15_EN", "SPEC_AUDIO_CLIP_TAP15.json"),
           os.path.join(TIK, "Tap15_EN", "KE_HOACH_CLIP_TAP15_EN.md")),
    "JA": (os.path.join(TIK, "Tap15_JA", "SPEC_AUDIO_CLIP_TAP15.json"),
           os.path.join(TIK, "Tap15_JA", "KE_HOACH_CLIP_TAP15_JA.md")),
}

BG_RE = re.compile(r"t15_[A-Za-z0-9_]+")


def load_spec(p):
    with io.open(p, encoding="utf-8") as f:
        return json.load(f)


def collect_spec(d):
    """-> {clip: [(bg, text)]}, ordered, unique bg per clip"""
    per_clip = {}
    for cid, c in d["clips"].items():
        seen = []
        for ln in c["lines"]:
            bg = ln.get("bg")
            if bg and bg not in [s[0] for s in seen]:
                seen.append((bg, ln.get("text", "")))
        per_clip[cid] = seen
    return per_clip


def collect_md(p):
    """-> {clip: [bg]} tu bang 'Nen & Chuyen dong' trong ke hoach clip"""
    with io.open(p, encoding="utf-8") as f:
        txt = f.read()
    # tach theo muc clip
    out = {}
    cur = None
    for line in txt.splitlines():
        m = re.match(r"^###\s+\d+\.\d+\s+CLIP\s+(TK\d+)", line)
        if m:
            cur = m.group(1)
            out.setdefault(cur, [])
            continue
        if cur and line.startswith("|") and "|" in line:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 6:
                for b in BG_RE.findall(cells[5]):
                    if b not in out[cur]:
                        out[cur].append(b)
    return out


def main():
    res = {"langs": {}}
    sets = {}
    for lang, (sp, md) in LANGS.items():
        d = load_spec(sp)
        per = collect_spec(d)
        sets[lang] = per
        md_per = collect_md(md)
        flat_spec = []
        for cid in sorted(per):
            for bg, t in per[cid]:
                if bg not in flat_spec:
                    flat_spec.append(bg)
        flat_md = []
        for cid in sorted(md_per):
            for bg in md_per[cid]:
                if bg not in flat_md:
                    flat_md.append(bg)
        res["langs"][lang] = {
            "spec_by_clip": {k: [b for b, _ in v] for k, v in per.items()},
            "spec_lines": sum(len(c["lines"]) for c in d["clips"].values()),
            "n_unique_bg_spec": len(flat_spec),
            "n_unique_bg_md": len(flat_md),
            "spec_only": sorted(set(flat_spec) - set(flat_md)),
            "md_only": sorted(set(flat_md) - set(flat_spec)),
        }
        res["langs"][lang]["_flat_spec"] = flat_spec

    # so sanh 3 ngon ngu
    vi = set(res["langs"]["VI"]["_flat_spec"])
    en = set(res["langs"]["EN"]["_flat_spec"])
    ja = set(res["langs"]["JA"]["_flat_spec"])
    res["compare"] = {
        "vi_n": len(vi), "en_n": len(en), "ja_n": len(ja),
        "vi_en_diff": sorted(vi ^ en),
        "vi_ja_diff": sorted(vi ^ ja),
        "en_ja_diff": sorted(en ^ ja),
        "identical": (vi == en == ja),
    }

    # mapping theo clip tu VI (can nhac giua 3 ngon ngu)
    clip_map = {}
    for cid in sorted(sets["VI"]):
        clip_map[cid] = [b for b, _ in sets["VI"][cid]]
    res["clip_map_VI"] = clip_map
    res["flat_VI"] = res["langs"]["VI"]["_flat_spec"]

    # mo ta canh goc tu bg_jobs_tap15.json
    bj = os.path.join(ROOT, ".work", "bg_jobs_tap15.json")
    desc = {}
    if os.path.exists(bj):
        with io.open(bj, encoding="utf-8") as f:
            raw = json.load(f)
        items = raw if isinstance(raw, list) else raw.get("jobs") or raw.get("items") or []
        for it in items:
            name = it.get("name") or it.get("id") or it.get("file") or ""
            d2 = it.get("desc") or it.get("description") or it.get("prompt") or ""
            if name:
                desc[name] = d2
    res["bg_jobs_count"] = len(desc)
    res["bg_jobs_keys_sample"] = list(desc.keys())[:5]
    res["desc_found"] = {b: (desc.get(b, "")[:400]) for b in res["flat_VI"]}
    res["desc_missing"] = [b for b in res["flat_VI"] if not desc.get(b)]

    with io.open(os.path.join(ROOT, ".work", "_tk15_analysis.json"), "w",
                 encoding="utf-8", newline="\n") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)

    print(json.dumps({k: v for k, v in res.items()
                      if k in ("compare", "clip_map_VI", "bg_jobs_count",
                               "desc_missing", "bg_jobs_keys_sample")},
                     ensure_ascii=False, indent=1))
    for lang in LANGS:
        L = res["langs"][lang]
        print("\n[%s] lines=%d  bg_spec=%d  bg_md=%d  spec_only=%s md_only=%s" % (
            lang, L["spec_lines"], L["n_unique_bg_spec"], L["n_unique_bg_md"],
            L["spec_only"], L["md_only"]))


if __name__ == "__main__":
    main()
