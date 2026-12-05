# -*- coding: utf-8 -*-
"""Tin nóng Jensen Huang: tách câu, ước thời lượng, chia shot.
Dùng: py -3 .work/jh_shots.py long|tk  -> in JSON danh sách shot ra stdout.
Mã câu TẠM: <hồi>.<lượt 2 chữ số>#<câu>; chạy lại parse_kichban khi dựng thật.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LONG = ROOT / "01_KICH_BAN/BayTamLyVaHanhVi/TinNong_JensenHuang/kichban_JensenHuang_NHAP.md"
TK = ROOT / "02_SAN_XUAT/TIKTOK/TinNong_JensenHuang/Kichban_Clip_JensenHuang.md"
RATE, GAP, MAXSHOT = 3.6, 0.45, 15.0
ROLE = {"HOST": "H", "ĐIỀU TRA VIÊN": "D", "CHUYÊN GIA TÂM LÝ": "C"}


def dur(text):
    return round(len(text.split()) / RATE + GAP, 2)


def split_sent(line):
    parts = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ỹ"“])', line.strip())
    return [p for p in parts if p]


def long_sentences():
    act, turn, role, out = 0, 0, None, []
    for raw in LONG.read_text(encoding="utf-8").splitlines():
        m = re.match(r"## HỒI (\d+)", raw)
        if m:
            act, turn = int(m.group(1)), 0
            continue
        m = re.match(r"\*\*(.+?)\*\*\s*\*\((.*?)\)\*:", raw)
        if m and act:
            turn += 1
            name = m.group(1)
            role = ROLE.get(name) or ("N1" if "N1" in m.group(2) else "N2")
            n = 0
            continue
        if not act or not raw.strip() or raw.startswith(("[", "#", ">", "---")):
            continue
        for s in split_sent(raw):
            n += 1
            out.append({"id": f"{act}.{turn:02d}#{n}", "act": act, "turn": turn,
                        "role": role, "text": s, "dur": dur(s)})
    return out


def tk_sentences():
    out = []
    for raw in TK.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| `(TK\d)\.(\d+#\d+)` \| (\w+) \| (.+?) \| [^|]+ \|$", raw)
        if m:
            out.append({"id": f"{m.group(1)}.{m.group(2)}", "clip": m.group(1),
                        "role": m.group(3), "text": m.group(4), "dur": dur(m.group(4))})
    return out


def shots(sents, key, limit):
    """Gom câu liền nhau cùng lượt/clip thành shot <= limit giây."""
    res, cur = [], []
    for s in sents:
        if cur and (s[key] != cur[-1][key] or sum(x["dur"] for x in cur) + s["dur"] > limit):
            res.append(cur); cur = []
        cur.append(s)
    if cur:
        res.append(cur)
    return [{"shot": i + 1, "sentences": [x["id"] for x in g], "role": g[0]["role"],
             "dur": round(sum(x["dur"] for x in g), 2),
             "text": " ".join(x["text"] for x in g)} for i, g in enumerate(res)]


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "long":
        ss = long_sentences()
        for s in ss:
            s["k"] = (s["act"], s["turn"])
        out = shots(ss, "k", MAXSHOT)
    else:
        ss = tk_sentences()
        for s in ss:
            s["k"] = s["clip"]
        out = shots(ss, "k", 8.5)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps({"n_sent": len(ss), "total_s": round(sum(s["dur"] for s in ss), 1),
                      "n_shot": len(out), "shots": out}, ensure_ascii=False, indent=1))
