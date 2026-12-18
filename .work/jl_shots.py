# -*- coding: utf-8 -*-
"""Tin nóng Jacky Liang (AE_EP=JL): tách câu, ước thời lượng, chia shot.
Dùng: py -3 .work/jl_shots.py [--script]  -> in JSON danh sách shot ra stdout;
      --script ghi thêm .work/script_tJL.json (danh sách câu, mã câu <hồi>.<lượt 2 số>#<câu>).
Theo mẫu jh_shots.py (tập đặc biệt ngoài chuỗi số). Phần "## KẾT" = hồi 6.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "01_KICH_BAN/BayTamLyVaHanhVi/TinNong_JieCaiLiang/kichban_JieCaiLiang_NHAP.md"
RATE, GAP, MAXSHOT = 3.6, 0.45, 15.0
ROLE = {"HOST": "H", "ĐIỀU TRA VIÊN": "D", "CHUYÊN GIA TÂM LÝ": "C"}


def dur(text):
    return round(len(text.split()) / RATE + GAP, 2)


def split_sent(line):
    parts = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ỹ"“])', line.strip())
    return [p for p in parts if p]


def sentences():
    act, turn, role, n, out = 0, 0, None, 0, []
    for raw in SRC.read_text(encoding="utf-8").splitlines():
        m = re.match(r"## HỒI (\d+)", raw)
        if m or raw.startswith("## KẾT"):
            act, turn = (int(m.group(1)) if m else 6), 0
            continue
        m = re.match(r"\*\*(.+?)\*\*\s*\*\((.*?)\)\*:", raw)
        if m and act:
            turn += 1
            role = ROLE.get(m.group(1)) or ("N1" if "N1" in m.group(2) else "N2")
            n = 0
            continue
        if not act or not raw.strip() or raw.startswith(("[", "#", ">", "---")):
            continue
        for s in split_sent(raw):
            n += 1
            out.append({"id": f"{act}.{turn:02d}#{n}", "act": act, "turn": turn,
                        "role": role, "text": s, "dur": dur(s)})
    return out


def shots(sents, limit=MAXSHOT):
    res, cur = [], []
    for s in sents:
        k = (s["act"], s["turn"])
        if cur and (k != (cur[-1]["act"], cur[-1]["turn"]) or sum(x["dur"] for x in cur) + s["dur"] > limit):
            res.append(cur); cur = []
        cur.append(s)
    if cur:
        res.append(cur)
    return [{"shot": i + 1, "sentences": [x["id"] for x in g], "role": g[0]["role"],
             "dur": round(sum(x["dur"] for x in g), 2),
             "text": " ".join(x["text"] for x in g)} for i, g in enumerate(res)]


if __name__ == "__main__":
    ss = sentences()
    if "--script" in sys.argv:
        (ROOT / ".work/script_tJL.json").write_text(json.dumps(ss, ensure_ascii=False, indent=1), encoding="utf-8")
    out = shots(ss)
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps({"n_sent": len(ss), "total_s": round(sum(s["dur"] for s in ss), 1),
                      "by_role": {r: sum(1 for s in ss if s["role"] == r) for r in ("H", "D", "C", "N1", "N2")},
                      "n_shot": len(out), "shots": out}, ensure_ascii=False, indent=1))
