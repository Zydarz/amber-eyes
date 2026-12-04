# -*- coding: utf-8 -*-
"""Sinh SPEC_AUDIO_CLIP_TAP07.json (kịch bản v2) cho Tap07 VI/EN/JA từ bảng md.

Nguồn sự thật: KE_HOACH_CLIP_TAP07.md (VI/EN/JA) — bản 2 (04/12/2026), 5 clip × 10 câu = 50 câu.
Nguồn nền: assets/bg/tk07_*.png (25 nền dọc 9:16, đã QC 0/23 vi phạm).

Công thức thời lượng (giữ đúng công thức của _build_tk_tap07.py):
  VI: units = số từ (sau khi đổi số → chữ) ; EN: units = số từ ; JA: units = số ký tự bỏ khoảng trắng
  est_duration_s (câu) = units × rate[vai] + pause_after_s
  rate đo từ timeline_s_t07.json / timeline_s_EN_t07.json / timeline_s_JA_t07.json (master Tập 07)
  ⇒ est_duration_s của bản v2 là ƯỚC LƯỢNG (audio v2 chưa đọc giọng).

Schema: theo quy ước mới nhất (Tap05 v2 — 30/11) + giữ alias tương thích v1 Tap07:
  clip : title, theme, signs, est_duration_s, total_est_duration_s, bgm, bgm_desc, sfx, lines
  line : id, role, emotion, speed, pause_after, bg, motion, text, source
         + alias: clip_line_id, speed_offset, pause_after_s, src_script   (tương thích script cũ)
  KHÔNG có `overlays` (H26 — khung hình không chữ burn-in).

usage: py -3 .work/_build_tk_tap07_v2.py [--dry]
"""
import json
import pathlib
import re
import shutil
import sys
from collections import defaultdict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
TIK = ROOT / "02_SAN_XUAT" / "TIKTOK"
sys.path.insert(0, str(HERE))
try:
    from vi_cer import vi_numbers
except Exception:  # pragma: no cover
    def vi_numbers(x):
        return x

DRY = "--dry" in sys.argv

LANGS = {
    "VI": {
        "dir": "Tap07",
        "plan": "KE_HOACH_CLIP_TAP07.md",
        "timeline": "timeline_s_t07.json",
        "title": "BẢN ÁN GIẾT NGƯỜI BẰNG TIN NHẮN",
        "bgm_desc": "Bed nhạc clip: {bgm}",
        "sfx_noun": "(nền)",
    },
    "EN": {
        "dir": "Tap07_EN",
        "plan": "KE_HOACH_CLIP_TAP07_EN.md",
        "timeline": "timeline_s_EN_t07.json",
        "title": "THE TEXT-MESSAGE MURDER CASE",
        "bgm_desc": "Episode bed: {bgm}",
        "sfx_noun": "(bed)",
    },
    "JA": {
        "dir": "Tap07_JA",
        "plan": "KE_HOACH_CLIP_TAP07_JA.md",
        "timeline": "timeline_s_JA_t07.json",
        "title": "死を招いたテキストメッセージ",
        "bgm_desc": "本編BGM: {bgm}",
        "sfx_noun": "（環境音）",
    },
}

# SFX lấy lại từ spec v1 Tập 07 (đã sao lưu 04/12/2026 trong .work/_cu/)
def _load_sfx():
    out = {}
    for lg, d in (("VI", "Tap07"), ("EN", "Tap07_EN"), ("JA", "Tap07_JA")):
        p = HERE / "_cu" / ("SPEC_AUDIO_CLIP_TAP07_%s_v1_20261204.json" % d)
        sp = json.load(p.open(encoding="utf-8"))["clips"]
        out[lg] = {k: v["sfx"] for k, v in sp.items()}
    return out


SFX = _load_sfx()

ROW_RE = re.compile(r"^\|\s*`(TK\d)\.01#(\d+)`\s*\|")
HEAD_RE = re.compile(r"^###\s*(TK\d)\s*[—–-]\s*(.+?)\s*(?:\(Part\s*\d+\))?\s*$")
BGM_RE = re.compile(r"^\*BGM:\s*`([^`]+)`")
CLIP_SUMMARY_RE = re.compile(r"^\|\s*\*\*(TK\d)\*\*\s*\|")
BG_TOKEN_RE = re.compile(r"`(tk07_[a-z0-9_]+)`")
SIGNS_RE = re.compile(r"#(\d+)")


def read_lines(path):
    return path.read_text(encoding="utf-8-sig").splitlines()


def cells_of(row):
    """Chia 1 dòng bảng markdown thành ô (bỏ ô rỗng đầu/cuối)."""
    parts = [c.strip() for c in row.strip().strip("|").split("|")]
    return parts


def strip_md(s):
    s = s.strip()
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"^[*_]+|[*_]+$", "", s).strip()
    return s


def parse_plan(path):
    """Trả về: {clip: {title, bgm, theme, signs, lines:[dict]}} từ file kế hoạch md."""
    lines = read_lines(path)
    out = {}
    cur = None
    for ln in lines:
        m = HEAD_RE.match(ln)
        if m:
            cid = m.group(1)
            title = m.group(2).strip()
            title = title.strip('"“”')
            title = title.strip("「」")
            cur = cid
            # Mục 3 (Caption) lặp lại tiêu đề clip => KHÔNG ghi đè clip đã parse ở mục 2.
            if cid not in out:
                out[cid] = {"title": title, "bgm": None, "theme": None, "signs": [], "lines": []}
            continue
        if cur:
            mb = BGM_RE.match(ln.strip())
            if mb:
                out[cur]["bgm"] = mb.group(1)
                continue
        m = ROW_RE.match(ln)
        if not m or cur is None:
            continue
        cid = m.group(1)
        if cid != cur:
            raise SystemExit("Dòng %s nằm sai clip (đang trong %s)" % (ln[:40], cur))
        cs = cells_of(ln)
        if len(cs) != 9:
            raise SystemExit("Dòng %s có %d ô (cần 9): %s" % (m.group(0)[:30], len(cs), ln[:120]))
        _id = "%s.01#%s" % (cid, m.group(2))
        role = cs[1]
        emotion = cs[2]
        speed = float(cs[3])
        pause = float(cs[4])
        bgm_bg = BG_TOKEN_RE.search(cs[5])
        if not bgm_bg:
            raise SystemExit("Dòng %s: không đọc được mã nền: %s" % (_id, ln[:120]))
        bg = bgm_bg.group(1)
        motion = cs[6]
        text = cs[7]
        source = cs[8].strip().strip("`").strip()
        out[cur]["lines"].append({
            "id": _id, "role": role, "emotion": emotion, "speed": speed,
            "pause_after": pause, "bg": bg, "motion": motion,
            "text": text, "source": source,
        })

    # Bảng tổng quan clip (mục 1) — lấy chỉ dấu tâm lý + góc tiếp cận (theme)
    for ln in lines:
        ms = CLIP_SUMMARY_RE.match(ln)
        if not ms:
            continue
        cid = ms.group(1)
        if cid not in out:
            continue
        cs = cells_of(ln)
        if len(cs) < 3:
            continue
        signs = [int(x) for x in SIGNS_RE.findall(cs[1])]
        if signs:
            out[cid]["signs"] = signs
        angle = strip_md(cs[2])
        if angle and not out[cid]["theme"]:
            out[cid]["theme"] = angle
    return out


def get_rates(fn, is_ja=False):
    d = json.load((HERE / fn).open(encoding="utf-8"))
    dur = defaultdict(float)
    units = defaultdict(int)
    for it in d["items"]:
        txt = re.sub(r"<#[\d.]+#>", " ", it["text"])
        n = len(txt.replace(" ", "").strip()) if is_ja else len([w for w in txt.split() if w.strip()])
        dur[it["role"]] += it["end"] - it["start"]
        units[it["role"]] += n
    return {r: dur[r] / units[r] for r in dur}


def count_units(text, lang):
    t = re.sub(r"<#[\d.]+#>", " ", text)
    if lang == "JA":
        return len(t.replace(" ", "").strip())
    if lang == "VI":
        t = vi_numbers(t)
    return len([w for w in t.split() if w.strip()])


def build(lang):
    cfg = LANGS[lang]
    plan_path = TIK / cfg["dir"] / cfg["plan"]
    if not plan_path.exists():
        raise SystemExit("THIEU ke hoach: %s" % plan_path)
    parsed = parse_plan(plan_path)
    rates = get_rates(cfg["timeline"], lang == "JA")

    clips = {}
    summary = []
    for cid in sorted(parsed):
        p = parsed[cid]
        if not p["lines"]:
            raise SystemExit("%s: khong co duong nao" % cid)
        if p["bgm"] is None:
            raise SystemExit("%s: khong doc duoc BGM tu %s" % (cid, plan_path.name))
        out_lines = []
        tot = 0.0
        for ln in p["lines"]:
            units = count_units(ln["text"], lang)
            rate = rates[ln["role"]]
            dur = units * rate
            est = round(dur + ln["pause_after"], 2)
            tot += dur + ln["pause_after"]
            out_lines.append({
                "id": ln["id"],
                "role": ln["role"],
                "emotion": ln["emotion"],
                "speed": ln["speed"],
                "pause_after": ln["pause_after"],
                "bg": ln["bg"],
                "motion": ln["motion"],
                "text": ln["text"],
                "source": ln["source"],
                # --- alias tương thích script cũ (Tap07 v1) ---
                "clip_line_id": ln["id"],
                "speed_offset": ln["speed"],
                "pause_after_s": ln["pause_after"],
                "src_script": ln["source"],
                "est_duration_s": est,
            })
        tot = round(tot, 1)
        clips[cid] = {
            "title": p["title"],
            "theme": p["theme"],
            "signs": p["signs"],
            "est_duration_s": tot,
            "total_est_duration_s": tot,
            "bgm": p["bgm"],
            "bgm_desc": cfg["bgm_desc"].format(bgm=p["bgm"]),
            "sfx": SFX[lang][cid],
            "lines": out_lines,
        }
        summary.append({
            "clip": cid,
            "title": p["title"],
            "signs": p["signs"],
            "lines_count": len(out_lines),
            "est_duration_s": tot,
        })

    spec = {
        "_readme": ("Đặc tả audio và kịch bản dựng TikTok Tập 07 (%s) — BẢN 2 (50 câu, 25 nền dọc 9:16), "
                    "sinh tự động bởi .work/_build_tk_tap07_v2.py từ %s. "
                    "est_duration_s là ước lượng theo tỷ lệ đọc đo trên master Tập 07 "
                    "(audio bản 2 chưa đọc giọng). Không có `overlays` — H26: khung hình không chữ burn-in."
                    % (lang, cfg["plan"])),
        "_episode": "Tap07",
        "_language": lang,
        "_version": "v2",
        "_title": cfg["title"],
        "_source_plan": "02_SAN_XUAT/TIKTOK/%s/%s" % (cfg["dir"], cfg["plan"]),
        "_measured_rates": {r: round(rates[r], 4) for r in sorted(rates.keys())},
        "_clips_summary": summary,
        "clips": clips,
    }
    return spec


def main():
    stamp = "20261204_1500"
    backup_dir = HERE / "_cu" / ("spec_tk07_v2_%s" % stamp)
    for lang, cfg in LANGS.items():
        spec = build(lang)
        out = TIK / cfg["dir"] / "SPEC_AUDIO_CLIP_TAP07.json"
        if not DRY:
            backup_dir.mkdir(parents=True, exist_ok=True)
            if out.exists():
                shutil.copy2(out, backup_dir / ("%s_SPEC_AUDIO_CLIP_TAP07.json" % cfg["dir"]))
            out.write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
        n = sum(len(c["lines"]) for c in spec["clips"].values())
        bgs = sorted({l["bg"] for c in spec["clips"].values() for l in c["lines"]})
        print("[%s] %-6s clip=%d  cau=%d  nen=%d  thoi luong=%s s  -> %s%s"
              % (lang, cfg["dir"], len(spec["clips"]), n, len(bgs),
                 "/".join(str(c["est_duration_s"]) for c in spec["clips"].values()),
                 out if not DRY else "(DRY)",
                 "" if not DRY else ""))
    if not DRY:
        print("\nBackup: %s" % backup_dir)


if __name__ == "__main__":
    main()
